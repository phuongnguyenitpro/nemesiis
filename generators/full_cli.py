"""Regenerate isolated, unbound objects from the full review snapshot. Offline."""
from pathlib import Path
from hashlib import sha256
from ipaddress import IPv4Address

root = Path(__file__).resolve().parents[1]
source = root / "ioc/ip-blocklist-full-review.txt"
out = root / "firewall/cli"
raw = source.read_bytes().replace(b"\r\n", b"\n")
ips = [IPv4Address(line.strip()) for line in raw.decode("ascii").splitlines() if line.strip()]
if not ips or len(set(ips)) != len(ips) or any(not i.is_global or i.is_multicast or i.is_reserved for i in ips):
    raise ValueError("Expected unique public unicast IPv4 addresses")
digest = sha256(raw).hexdigest()
group = "NEM_" + digest[:10]
hosts = [(f"{group}_{n:04}", str(i)) for n, i in enumerate(ips, 1)]
addresses = [i for h, i in hosts]
out.mkdir(parents=True, exist_ok=True)


def write(name, lines):
    (out / name).write_text("\n".join(lines) + "\n", encoding="utf8", newline="\n")


fg_group = "OBJ-G-NEM"
fg = ["config firewall address"]
pan = ["configure"]
for h, i in hosts:
    fg.extend([f"edit OBJ-NEM-{i}", f"set subnet {i} 255.255.255.255", "next"])
    pan.append(f"set address {h} ip-netmask {i}/32")
fg.extend(["end", "config firewall addrgrp", f"edit {fg_group}"])
for n, (h, i) in enumerate(hosts):
    fg.append(("append" if n else "set") + f" member OBJ-NEM-{i}")
    pan.append(f"set address-group {group} static {h}")
write("fortigate.txt", fg + ["next", "end", f"show firewall addrgrp {fg_group}"])
write("paloalto.txt", pan + [f"show address-group {group}"])
write("cisco-asa.txt", ["configure terminal", f"object-group network {group}"] +
      ["network-object host " + i for i in addresses] + ["end", f"show running-config object-group id {group}"])
write("watchguard.txt", [f"alias {group} host-ip {i}" for i in addresses])
write("mikrotik.rsc", [f"/ip firewall address-list add list={group} address={i}" for i in addresses] +
      [f"/ip firewall address-list print count-only where list={group}"])
write("windows.ps1", [f"New-NetFirewallRule -Name '{group}' -DisplayName '{group}' -Direction Inbound -Action Block -Enabled False -RemoteAddress @(" +
                      ",".join("'" + i + "'" for i in addresses) + ") -ErrorAction Stop"])
write("linux.sh", ["nft -f - <<'NEM_NFT'", f"create table inet {group}",
                   f"add set inet {group} hosts {{ type ipv4_addr; }}",
                   f"add element inet {group} hosts {{ " + ", ".join(addresses) + " }", "NEM_NFT"])
write("pf.sh", [f"pfctl -t {group} -T add -f - <<'NEM_PF'", *addresses, "NEM_PF"])
write("checkpoint.sh", ['(',
    'set -eu', 'umask 077', 'sid=$(mktemp)', 'cleanup() {',
    '  if [ -s "$sid" ]; then',
    '    mgmt_cli discard -s "$sid" >/dev/null || true',
    '    mgmt_cli logout -s "$sid" >/dev/null || true',
    '  fi', '  rm -f "$sid"', '}', 'trap cleanup EXIT',
    'mgmt_cli login -r true > "$sid"',
    f'mgmt_cli add group name {group} -s "$sid"',
    "while read -r host ip; do",
    f'  mgmt_cli add host name "$host" ip-address "$ip" groups.1 {group} -s "$sid" </dev/null',
    "done <<'NEM_CP'", *[h + " " + i for h, i in hosts], "NEM_CP",
    f'mgmt_cli show group name {group} -s "$sid"',
    'mgmt_cli publish -s "$sid"', 'mgmt_cli logout -s "$sid"', 'trap - EXIT', 'rm -f "$sid"', ')'])
api = """python3 - <<'NEM_API'
import base64, getpass, json, re, uuid
from urllib.request import Request, build_opener, HTTPRedirectHandler, ProxyHandler
from urllib.parse import urlencode
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None

def ask(label):
    with open('/dev/tty', 'w') as t:
        t.write(label + ': ')
        t.flush()
    with open('/dev/tty') as src:
        return src.readline().strip()

opener = build_opener(ProxyHandler({}), NoRedirect())
host = ask('Management DNS name or IPv4 including optional port')
if not re.fullmatch(r'[A-Za-z0-9.-]+(:[0-9]{1,5})?', host):
    raise SystemExit('Invalid host')
base = 'https://' + host
user = ask('Username')
password = getpass.getpass()
"""
common = [api, f"name = {group!r}", "ips = '''", *addresses, "'''.split()"]
write("sophos.sh", common + ["""
login = f'<Login><Username>{escape(user)}</Username><Password>{escape(password)}</Password></Login>'
for k in range(0, len(ips), 50):
    obj = name + '_' + str(1 + k//50)
    data = ','.join(ips[k:k+50])
    xml = (f'<Request>{login}<Set operation="add"><IPHost><Name>{obj}</Name>'
           f'<IPFamily>IPv4</IPFamily><HostType>IPList</HostType><ListOfIPAddresses>{data}</ListOfIPAddresses>'
           '</IPHost></Set></Request>')
    response = opener.open(base + '/webconsole/APIController', urlencode({'reqxml':xml}).encode(), timeout=45)
    status = ET.fromstring(response.read()).find('.//IPHost/Status')
    if status is None or status.get('code') != '200':
        raise SystemExit('Check API status for ' + obj + ' before retrying')
    print(obj, status.text)
NEM_API"""])
write("cisco-fmc.sh", common + ["""
auth = base64.b64encode((user + ':' + password).encode()).decode()
headers = opener.open(Request(base+'/api/fmc_platform/v1/auth/generatetoken', b'', {'Authorization':'Basic '+auth}), timeout=30).headers
domain = str(uuid.UUID(headers['DOMAIN_UUID']))
print('Default domain', domain)
if ask('Type the displayed domain UUID to create the group') != domain:
    raise SystemExit('Cancelled')
body = {'name':name, 'type':'NetworkGroup', 'literals':[{'type':'Host','value':i} for i in ips]}
url = base + '/api/fmc_config/v1/domain/' + domain + '/object/networkgroups'
r = opener.open(Request(url, json.dumps(body).encode(), {'X-auth-access-token':headers['X-auth-access-token'], 'Content-Type':'application/json'}), timeout=60)
print(r.status, name, json.load(r).get('id'))
NEM_API"""])
write("snapshot.txt", [group, str(len(ips)), digest])
