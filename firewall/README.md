# Multi-Vendor Firewall Threat Intelligence Toolkit | PhuongIT v1.2.0

[**Copy CLI · Full IPv4 review list**](cli/) · [FortiGate](cli/fortigate.txt) · [Check Point](cli/checkpoint.sh) · [Cisco ASA](cli/cisco-asa.txt) · [WatchGuard](cli/watchguard.txt)

These commands write isolated UAT objects when run. Never bind the full candidate list to a production deny rule.

**REVIEW FIRST / OFFLINE ONLY.** This toolkit generates object definitions and import data; it never connects to or modifies a firewall. Existing P1 list is a candidate list, NOT an approved blocklist. All public preview lines are deliberately prefixed with REVIEW and cannot be used as a feed. Do not strip these prefixes to bypass approval. Do not publish an approved export to this public repository.

## Quick start (Python 3.10+; standard library only)

Run from repository root. Output directories must not exist.

```bash
python3 generators/generate-blocklist.py --out review-local
python3 -m unittest discover -s tests -v
```

For local authorized export: copy [approval.example.csv](../generators/approval.example.csv) and [whitelist.example.txt](../generators/whitelist.example.txt) privately. Add a row per independently verified candidate: IPv4, P1/P2, expiry (UTC format YYYY-MM-DDTHH:MM:SSZ), reviewer, EXACT source URL from master IOC. Do not copy an unreviewed candidate into approval; confirm current activity, ownership, shared cloud/CDN status, business impact and change ticket. Populate whitelist including management, DNS, critical partner and public service IP/CIDRs. Never store private review or whitelist details in GitHub.

```bash
python3 generators/generate-blocklist.py --mode approved --priority P1 \
  --approval /private/approval.csv --whitelist /private/whitelist.txt \
  --target fortigate --out /private/export-new
```

For an explicitly reviewed P2 batch, set --priority P2 and --candidates ioc/ip-blocklist-full-review.txt (or a smaller private subset), not the entire review list. The generator requires an exact IP/source pair in [master IOC](../ioc/master-ioc.csv). It rejects non-public IPv4, CIDRs in candidate lists, invalid or duplicate approval records, empty selected outputs and existing output directories. It deduplicates input, excludes expired and whitelisted addresses, caps each export at 100 hosts (tool guardrail, not vendor limit), and creates a manifest with a content digest, excluded entries and earliest expiry. Approval mode is not automated; use one private batch per priority. Review mode is deterministic, uses the four current P1 candidates unless otherwise specified, and produces text previews only. No domain, URL or hash is silently converted into IP addresses.

## Platform matrix & deployment notes

All version references are documentation baselines, not device certification. Only local Python tests executed. Use lab/UAT matching the exact firmware, context/VDOM, management mode and licensing. Never use an existing active group name: generated namespaces are content-derived, not guaranteed unused. Inspect every object before importing; do not install rules by copying examples. If named objects already exist, stop, compare and use a fresh isolated scope.

| Platform | Preview | Approved local output / import |
| --- | --- | --- |
| FortiGate / FortiOS 7.4 | [Preview](fortigate/review-preview.txt) | objects.cli, ip-feed.txt |
| Cisco ASA 9.x | [Preview](cisco-asa/review-preview.txt) | objects.cli |
| Cisco Secure Firewall FMC 7.4/7.7 | [Preview](cisco-firepower/review-preview.txt) | hosts.json + networkgroup.template.json |
| Sophos SFOS 22 | [Preview](sophos/review-preview.txt) | iphost.entity.xml |
| Check Point R80+ | [Preview](checkpoint/review-preview.txt) | management.cli |
| WatchGuard Fireware | [Preview](watchguard/review-preview.txt) | blocked-sites.txt |
| Palo Alto PAN-OS 11.1 / managed | [Preview](paloalto/review-preview.txt) | edl.txt |
| pfSense | [Preview](pfsense/review-preview.txt) | alias-ip-table.txt |
| OPNsense | [Preview](opnsense/review-preview.txt) | alias-ip-table.txt |
| MikroTik RouterOS | [Preview](mikrotik/review-preview.txt) | address-list.rsc |
| Windows Defender Firewall | [Preview](windows/review-preview.txt) | stage-disabled.ps1 |
| Linux | [Preview](linux/review-preview.txt) | nftables.nft, ipset.restore |

### FortiGate
Stage IPv4 objects and a new address group in the correct VDOM. Alternatively host the approved text feed on an authenticated/internal HTTPS service, create the IP external connector, verify imported entries in UAT. Never use GitHub raw candidate feeds. Apply separate logged inbound source / outbound destination policies only after policy-order and NAT/VIP review. Rollback: detach policy references, restore prior group/feed version, remove only new unused objects. [FortiOS 7.4 address CLI](https://docs.fortinet.com/document/fortigate/7.4.11/cli-reference/306021697/config-firewall-address) · [Group CLI](https://docs.fortinet.com/document/fortigate/7.2.11/cli-reference/301511994/config-firewall-addrgrp) · [Threat feed](https://docs.fortinet.com/document/fortigate/7.4.10/administration-guide/891236/ip-address-threat-feed).

### Cisco ASA
Stage the network object group in the correct context in config mode. For an ACL, match the approved group as source for inbound or destination for outbound, in the existing interface ACL; choose sequence, interface, service and NAT semantics explicitly. No ACL or access-group assignment is generated because incorrect order can interrupt production. Verify show object-group/access-list and hit counters. Remove new ACE/reference first, then unused group. [ASA object-group syntax](https://www.cisco.com/c/en/us/td/docs/security/asa/asa-cli-reference/I-R/asa-command-ref-I-R/o-commands.html) · [network-object syntax](https://www.cisco.com/c/en/us/td/docs/security/asa/asa-cli-reference/I-R/asa-command-ref-I-R/n-commands.html).

### Cisco Secure Firewall (FMC-managed FTD)
Use FMC API Explorer with target domain UUID and correct firmware. hosts.json is a bulk Host payload; validate against POST /api/fmc_config/v1/domain/{domainUUID}/object/hosts?bulk=true. Resolve each created host UUID through FMC; replace every REPLACE_WITH_HOST_UUID marker in networkgroup.template.json before validating POST /api/fmc_config/v1/domain/{domainUUID}/object/networkgroups. No credentials or HTTP client are included. Do not deploy ACP automatically; stage a new group, verify, then have the admin deploy a separately approved rule. Rollback remove rule references, deploy restored policy, remove unused group/hosts. [Cisco FMC REST API 7.7](https://www.cisco.com/c/en/us/td/docs/security/firepower/770/API/REST/secure_firewall_management_center_rest_api_quick_start_guide_770.pdf) · [Cisco bulk host objects](https://www.cisco.com/c/en/us/support/docs/security/firepower-management-center/215972-push-objects-in-bulk-to-fmc-using-rest-a.pdf).

### Sophos Firewall
The XML is an IPHost entity of type IPList, not an authenticated request. Verify the SFOS API schema, wrap in the version's authenticated Request/Set envelope using your authorized API client, keep TLS verification enabled, and create the object before referencing it in a new rule. The list can be used as a source or destination in a separately reviewed rule; a group can be created in the GUI if required. Rollback detach rule, restore previous policy, delete unused list. [SFOS 22 IPHost entity](https://docs.sophos.com/nsg/sophos-firewall/22.0/api/system/host%20and%20services/iphost/operations/AddIPHost%26EditIPHost.html) · [IP host groups](https://docs.sophos.com/nsg/sophos-Firewall/22.0/help/en-us/webhelp/onlinehelp/AdministratorHelp/HostsAndServices/IPHostGroup/index.html).

### Check Point
Replace SESSION_FILE with the secure session file created by a separately authenticated management login. Run individual commands within an unpublished session after validating syntax for your management API release. Verify each host and group; no publish or install-policy command is generated. Discard session on error; after approved publication/install, revert policy refs first then delete unused objects in a new reviewed transaction. [Management API](https://sc3.checkpoint.com/documents/latest/APIs/) · [group member syntax](https://community.checkpoint.com/fyrhh23835/attachments/fyrhh23835/codehub/9242/1/Management%20API%20Best%20Practices%20v4.2%202025.pdf).

### WatchGuard Firebox
Use Policy Manager > Setup > Default Threat Protection > Blocked Sites > Import in a test configuration. Import may immediately affect blocked-site behavior once configuration is applied; review Blocked Site Exceptions and export existing list before any import. Do not replace existing blocks; compare added entries. Rollback remove exactly the new entries or restore previous configuration. [Fireware import format](https://www.watchguard.com/help/docs/help-center/en-US/content/en-US/Fireware/intrusionprevention/blocked%20_sites_external_list_c.html).

### Palo Alto Networks
Host the approved edl.txt privately. Create a new IP External Dynamic List and verify membership, refresh and capacity; choose source/destination security policy separately, validate, then commit only under change approval. Rollback point EDL to prior approved version or remove its rule references; verify commit/push. [PAN-OS 11.1 IP EDL](https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-admin/policy/use-an-external-dynamic-list-in-policy/formatting-guidelines-for-an-external-dynamic-list/ip-address-list).

### pfSense
Use Firewall > Aliases > URLs with URL Table (IPs) and a private approved feed. Check Diagnostics > Tables, then stage a separate logged firewall rule in UAT, with correct interface/direction. Rollback restore earlier URL content or disable new rule; verify table reload. [Netgate alias types](https://docs.netgate.com/pfsense/en/latest/firewall/aliases-types.html).

### OPNsense
Use Firewall > Aliases > URL Table (IPs) with private approved file. Check Firewall > Diagnostics > Aliases. Review floating/interface rule order and direction; rollback detach new rules and restore earlier alias content. [OPNsense aliases](https://docs.opnsense.org/manual/aliases.html).

### MikroTik RouterOS
Review/add addresses to a new isolated list; no filter, RAW or NAT rules are included. Only after UAT and authorization reference the list in separate inbound/outbound rules, accounting for fasttrack, input vs forward chains and rule order. Rollback first detach rules then remove the exact new list entries; do not flush other lists. [RouterOS address lists](https://manual.mikrotik.com/docs/firewall-and-quality-of-service/firewall/address-lists/).

### Windows Defender Firewall
PowerShell defaults to WhatIf; explicit -Stage creates disabled inbound/outbound rules only. Verify exact names and remote addresses using Get-NetFirewallRule and Get-NetFirewallAddressFilter, including GPO precedence and management exceptions, before any separate enable. Rollback disable and remove only newly created names after checking references. [New-NetFirewallRule](https://learn.microsoft.com/en-us/powershell/module/netsecurity/new-netfirewallrule?view=windowsserver2025-ps).

### Linux
nftables output creates an isolated inet table and set, without hook/chain/drop rules; validate in lab with nft -c -f before any application. ipset.restore creates a new hash:ip set without iptables rule changes. Choose one backend, not both; check name collisions and policy/service persistence. Rollback remove references first, then only the new set/table; never flush system rules. [nftables sets](https://wiki.nftables.org/wiki-nftables/index.php/Sets) · [ipset manpage](https://ipset.netfilter.org/ipset.man.html).

## Change gate: DEV → UAT → PROD
1. Verify vendor/firmware, source/current ownership, evidence, approval and expiry. Reject cloud/CDN/partner conflicts.
2. Backup config; record old objects, policy order, interfaces/VDOM/domain, NAT, dependencies and out-of-band access.
3. Generate privately and verify manifest digest and counts. Inspect expiry; regenerate before applying if expired. Static firewall rules do not automatically expire; owner must remove expired blocks or restore earlier approved feed. No publication of approved data here.
4. Stage only in UAT; verify positive/negative traffic controls, logging, management access and ordinary service flows. Confirm IPv4 objects only.
5. Change owner authorizes PROD rules individually; monitor deny hits, application health and false positives. Roll back by detaching new policy references then restoring prior configuration/feed and removing new unused objects.
6. No automatic firewall configuration, policy submission, API request, publish or device deployment is included.

## Daily refresh
Rebuild review previews only when P1 candidate membership or generator changes. From the repository root use a fresh directory: `python3 generators/generate-blocklist.py --out review-new`. Compare manifest and preview text; commit changed review files into firewall/<platform>/review-preview.txt and firewall/review-manifest.json. Never generate, commit or host an approved feed as part of scheduled public refresh.
