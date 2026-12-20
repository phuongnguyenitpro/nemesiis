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
group = "OBJ-G-NEM"
hosts = [(f"OBJ-NEM-{i}", str(i)) for i in ips]
addresses = [i for h, i in hosts]
out.mkdir(parents=True, exist_ok=True)


def write(name, lines):
    (out / name).write_text("\n".join(lines) + "\n", encoding="utf8", newline="\n")


fg = ["config firewall address"]
pan = ["configure"]
for h, i in hosts:
    fg.extend([f"edit {h}", f"set subnet {i} 255.255.255.255", "next"])
    pan.append(f"set address {h} ip-netmask {i}/32")
fg.extend(["end", "config firewall addrgrp", f"edit {group}"])
for n, (h, i) in enumerate(hosts):
    fg.append(("append" if n else "set") + f" member {h}")
    pan.append(f"set address-group {group} static {h}")
write("fortigate.txt", fg + ["next", "end", f"show firewall addrgrp {group}"])
write("paloalto.txt", pan + [f"show address-group {group}"])
asa = ["configure terminal"]
for h, i in hosts:
    asa.extend([f"object network {h}", f"host {i}", "exit"])
write("cisco-asa.txt", asa + [f"object-group network {group}"] +
      [f"network-object object {h}" for h, i in hosts] +
      ["end", f"show running-config object-group id {group}"])
write("watchguard.txt", [f"alias {h} host-ip {i}" for h, i in hosts] +
      [f"alias {group} alias {h}" for h, i in hosts])
write("mikrotik.rsc", [f'/ip firewall address-list add list={group} address={i} comment="{h}"'
                       for h, i in hosts] + [f"/ip firewall address-list print count-only where list={group}"])
write("windows.ps1", ["& {", "  $ErrorActionPreference = 'Stop'", f"  $group = '{group}'",
                      "  $ips = @(", *[f"    '{i}'" for i in addresses], "  )",
                      "  foreach ($ip in $ips) {",
                      '    $name = "OBJ-NEM-$ip"',
                      "    New-NetFirewallRule -Name $name -DisplayName $name -Group $group -Direction Inbound -Action Block -Enabled False -RemoteAddress $ip | Out-Null",
                      "  }", "  Get-NetFirewallRule -Group $group | Measure-Object", "}"])
write("linux.sh", ["nft -f - <<'NEM_NFT'", "create table inet nemesiis",
                   f"add set inet nemesiis {group} {{ type ipv4_addr; }}",
                   f"add element inet nemesiis {group} {{ " +
                   ", ".join(f'{i} comment "{h}"' for h, i in hosts) + " }", "NEM_NFT"])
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
def add(kind, obj, fields):
    xml = (f'<Request>{login}<Set operation="add"><{kind}><Name>{obj}</Name>'
           f'<IPFamily>IPv4</IPFamily>{fields}</{kind}></Set></Request>')
    with opener.open(base + '/webconsole/APIController', urlencode({'reqxml':xml}).encode(), timeout=45) as response:
        status = ET.fromstring(response.read()).find(f'.//{kind}/Status')
    if status is None or status.get('code') != '200':
        raise SystemExit('Check API status for ' + obj + ' before retrying')
    print(obj, status.text)

members = []
for ip in ips:
    obj = 'OBJ-NEM-' + ip
    add('IPHost', obj, f'<HostType>IP</HostType><IPAddress>{ip}</IPAddress>')
    members.append(f'<Host>{obj}</Host>')
add('IPHostGroup', name, '<HostList>' + ''.join(members) + '</HostList>')
NEM_API"""])
write("cisco-fmc.sh", common + ["""
auth = base64.b64encode((user + ':' + password).encode()).decode()
headers = opener.open(Request(base+'/api/fmc_platform/v1/auth/generatetoken', b'', {'Authorization':'Basic '+auth}), timeout=30).headers
domain = str(uuid.UUID(headers['DOMAIN_UUID']))
print('Default domain', domain)
if ask('Type the displayed domain UUID to create the group') != domain:
    raise SystemExit('Cancelled')
import time
def create(resource, body):
    url = base + '/api/fmc_config/v1/domain/' + domain + '/object/' + resource
    request = Request(url, json.dumps(body).encode(), {'X-auth-access-token':headers['X-auth-access-token'], 'Content-Type':'application/json'})
    with opener.open(request, timeout=60) as response:
        result = json.load(response)
    if not result.get('id') or result.get('name') != body['name']:
        raise SystemExit('Check FMC object ' + body['name'])
    print(result['name'], result['id'])
    return {'type':body['type'], 'id':result['id']}

members = []
for ip in ips:
    members.append(create('hosts', {'name':'OBJ-NEM-' + ip, 'type':'Host', 'value':ip}))
    time.sleep(1)
create('networkgroups', {'name':name, 'type':'NetworkGroup', 'objects':members})
NEM_API"""])
write("snapshot.txt", [group, str(len(ips)), digest])
