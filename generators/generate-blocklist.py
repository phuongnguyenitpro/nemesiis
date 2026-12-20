#!/usr/bin/env python3
"""Offline IPv4 firewall export generator. No network or firewall operations."""
import argparse
import csv
import hashlib
import ipaddress as ip
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
TARGETS = ("fortigate", "cisco-asa", "cisco-firepower", "sophos", "checkpoint",
           "watchguard", "paloalto", "pfsense", "opnsense", "mikrotik",
           "windows", "linux")
MAX_HOSTS = 100   # conservative export cap, not a vendor limit
APPROVAL_HEADER = ["ip", "priority", "expires_utc", "reviewer", "source"]

def ipv4(value):
    value = value.strip()
    a = ip.IPv4Address(value)
    if not a.is_global or a.is_multicast or a.is_reserved or a.is_loopback or a.is_link_local:
        raise ValueError(f"not a public unicast IPv4: {value}")
    return a

def read_candidates(path):
    out = set()
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        v = line.strip()
        if v and not v.startswith("#"):
            out.add(ipv4(v))
    if not out:
        raise ValueError("candidate list is empty")
    return out

def read_whitelist(path):
    nets = []
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        v = line.strip()
        if v and not v.startswith("#"):
            nets.append(ip.IPv4Network(v, strict=True))
    return nets

def source_index(path):
    result = set()
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = csv.DictReader(f)
        if not {"type", "value", "source"}.issubset(rows.fieldnames or []):
            raise ValueError("invalid master CSV header")
        for row in rows:
            if row["type"] == "ipv4":
                result.add((str(ipv4(row["value"])), row["source"]))
    return result

def approve(path, candidates, index, whitelist, priority, now):
    approved, excluded, seen, expiries = set(), [], set(), {}
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = csv.DictReader(f)
        if rows.fieldnames != APPROVAL_HEADER:
            raise ValueError("approval CSV must use exact header: " + ",".join(APPROVAL_HEADER))
        for row in rows:
            if None in row or any(v is None for v in row.values()):
                raise ValueError("malformed approval CSV row")
            a = ipv4(row["ip"])
            p = row["priority"]
            if p not in ("P1","P2") or not row["reviewer"].strip():
                raise ValueError("explicit P1/P2 and reviewer required")
            if not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", row["expires_utc"]):
                raise ValueError("expiry must use YYYY-MM-DDTHH:MM:SSZ")
            expiry = datetime.strptime(row["expires_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
            if a in seen:
                raise ValueError(f"duplicate approval: {a}")
            seen.add(a)
            if a not in candidates or (str(a), row["source"]) not in index:
                raise ValueError(f"approval not in candidate list/current master with exact source: {a}")
            if p != priority:
                excluded.append({"ip":str(a),"reason":"other_priority"})
            elif expiry <= now:
                excluded.append({"ip":str(a),"reason":"expired"})
            elif any(a in n for n in whitelist):
                excluded.append({"ip":str(a),"reason":"whitelist"})
            else:
                approved.add(a)
                expiries[str(a)] = row["expires_utc"]
    return approved, excluded, expiries

def render(target, addresses, group):
    """Pure renderers. Object-only except disabled Windows firewall rules."""
    names = [f"{group}_{str(a).replace('.','_')}" for a in addresses]
    a = [str(x) for x in addresses]
    plain = "\n".join(a) + "\n"
    if target == "fortigate":
        lines = ["config firewall address"]
        for n, v in zip(names,a):
            lines += [f'    edit "{n}"', "        set type ipmask", f"        set subnet {v} 255.255.255.255", "    next"]
        lines += ["end", "config firewall addrgrp", f'    edit "{group}"',
                  "        set member " + " ".join(f'"{n}"' for n in names), "    next", "end"]
        return {"objects.cli":"\n".join(lines)+"\n", "ip-feed.txt":plain}
    if target == "cisco-asa":
        return {"objects.cli":f"object-group network {group}\n"+"".join(f" network-object host {v}\n" for v in a)+" exit\n"}
    if target == "cisco-firepower":
        hosts = [{"type":"Host","name":n,"value":v} for n,v in zip(names,a)]
        group_template = {"type":"NetworkGroup","name":group,
                          "objects":[{"type":"Host","name":n,"id":f"REPLACE_WITH_HOST_UUID_{i+1}"} for i,n in enumerate(names)]}
        return {"hosts.json":json.dumps(hosts,indent=2)+"\n",
                "networkgroup.template.json":json.dumps(group_template,indent=2)+"\n"}
    if target == "sophos":
        # Entity payloads only. Operator wraps in authenticated Request/Set per matching API version.
        host = ET.Element("IPHost")
        for k,v in (("Name",group),("IPFamily","IPv4"),("HostType","IPList"),("ListOfIPAddresses",",".join(a))):
            ET.SubElement(host,k).text=v
        ET.indent(host)
        return {"iphost.entity.xml":ET.tostring(host,encoding="unicode")+"\n"}
    if target == "checkpoint":
        lines = [f"mgmt_cli -s SESSION_FILE add host name {n} ip-address {v}" for n,v in zip(names,a)]
        lines += [f"mgmt_cli -s SESSION_FILE add group name {group}",
                  f"mgmt_cli -s SESSION_FILE set group name {group} "+" ".join(f"members.add.{i+1} {n}" for i,n in enumerate(names))]
        return {"management.cli":"\n".join(lines)+"\n"}
    if target == "watchguard":
        return {"blocked-sites.txt":plain}
    if target == "paloalto":
        return {"edl.txt":plain}
    if target in ("pfsense","opnsense"):
        return {"alias-ip-table.txt":plain}
    if target == "mikrotik":
        return {"address-list.rsc":"/ip firewall address-list\n"+"".join(f'add list={group} address={v} comment="PhuongIT reviewed IOC"\n' for v in a)}
    if target == "windows":
        lines = ["param([switch]$Stage)", "$ErrorActionPreference = 'Stop'", "$addresses = @("+
                 ",".join("'"+v+"'" for v in a)+")"]
        lines += [f"if (Get-NetFirewallRule -Name '{group}_in','{group}_out' -ErrorAction SilentlyContinue) {{ throw 'Rule name already exists; inspect before retry.' }}"]
        for direction, suffix in (("Inbound","in"),("Outbound","out")):
            lines += [f"New-NetFirewallRule -Name '{group}_{suffix}' -DisplayName '{group}_{suffix}' -Direction {direction} -Action Block -RemoteAddress $addresses -Enabled False -WhatIf:(-not $Stage)"]
        return {"stage-disabled.ps1":"\n".join(lines)+"\n"}
    if target == "linux":
        return {"nftables.nft":f"add table inet {group}\nadd set inet {group} blocked {{ type ipv4_addr; }}\nadd element inet {group} blocked {{ "+", ".join(a)+" }\n",
                "ipset.restore":f"create {group} hash:ip family inet\n"+"".join(f"add {group} {v}\n" for v in a)}
    raise ValueError("unknown target")

def generate(args, now=None):
    now = now or datetime.now(timezone.utc)
    candidates = read_candidates(args.candidates)
    whitelist = read_whitelist(args.whitelist) if args.whitelist else []
    excluded = []
    if args.mode == "approved":
        if not args.approval or not args.whitelist:
            raise ValueError("approved mode needs --approval and --whitelist (even if explicitly empty)")
        selected, excluded, expiries = approve(args.approval,candidates,source_index(args.master),
                                     whitelist,args.priority,now)
    else:
        if args.approval:
            raise ValueError("approval file is only used in approved mode")
        selected = {a for a in candidates if not any(a in n for n in whitelist)}
        excluded = [{"ip":str(a),"reason":"whitelist"} for a in candidates-selected]
    if not selected:
        raise ValueError("no eligible addresses: refusing empty output")
    if len(selected)>MAX_HOSTS:
        raise ValueError(f"export cap {MAX_HOSTS}: select a smaller reviewed batch")
    addresses = sorted(selected)
    digest = hashlib.sha256(("\n".join(map(str,addresses))+"\n").encode()).hexdigest()
    group = "nmi_"+digest[:8]+"_"+args.priority.lower() # <= 16 chars for compatibility
    if args.mode == "review":
        group = "nmi_"+digest[:8]+"_rv"  # never reuse an approved group name
    targets = TARGETS if args.target=="all" else (args.target,)
    outputs = {}
    for target in targets:
        items = render(target,addresses,group)
        if args.mode == "review":
            preview = "REVIEW ONLY - NOT AN IMPORT FILE - UNAPPROVED CANDIDATES\n"
            for name, body in items.items():
                preview += f"REVIEW | --- {name} ---\n"
                preview += "".join("REVIEW | "+line+"\n" for line in body.splitlines())
            outputs[f"{target}/review-preview.txt"] = preview
        else:
            outputs.update({f"{target}/{name}":body for name,body in items.items()})
    manifest = {"version":"1.2.0","mode":args.mode,"priority":args.priority if args.mode=="approved" else "unassessed",
                "candidate_count":len(candidates),"selected_count":len(addresses),
                "addresses_sha256":digest,"object_namespace":group,
                "excluded":sorted(excluded,key=lambda r:(r["ip"],r["reason"])),
                "files":sorted(outputs),"firewall_changes":False}
    if args.mode=="approved":
        manifest["generated_utc"]=now.strftime("%Y-%m-%dT%H:%M:%SZ")
        manifest["expires_utc_by_ip"]=expiries
        manifest["valid_until_utc"]=min(expiries.values())
    outputs["manifest.json"]=json.dumps(manifest,indent=2,sort_keys=True)+"\n"
    args.out.mkdir(parents=True,exist_ok=False)
    for name,body in outputs.items():
        p=args.out/name
        p.parent.mkdir(parents=True,exist_ok=True)
        p.write_text(body,encoding="utf-8",newline="\n")
    return manifest

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--mode",choices=("review","approved"),default="review")
    p.add_argument("--candidates",type=Path,default=ROOT/"ioc/ip-blocklist-p1.txt")
    p.add_argument("--master",type=Path,default=ROOT/"ioc/master-ioc.csv")
    p.add_argument("--approval",type=Path)
    p.add_argument("--whitelist",type=Path)
    p.add_argument("--priority",choices=("P1","P2"),default="P1")
    p.add_argument("--target",choices=("all",)+TARGETS,default="all")
    p.add_argument("--out",type=Path,required=True,help="new directory; never overwrite existing files")
    args=p.parse_args()
    try:
        print(json.dumps(generate(args),indent=2))
    except (ValueError,OSError,csv.Error) as exc:
        print(f"FAILED: {exc}",file=sys.stderr)
        return 2
    return 0

if __name__=="__main__":
    raise SystemExit(main())
