
# NemesIIS IOC datasets (2026-12-16)

[**Copy CLI · Full IPv4 review list**](../firewall/cli/) · [FortiGate](../firewall/cli/fortigate.txt) · [Check Point](../firewall/cli/checkpoint.sh) · [Cisco ASA](../firewall/cli/cisco-asa.txt) · [WatchGuard](../firewall/cli/watchguard.txt)

These commands write isolated UAT objects when run. Never bind the full candidate list to a production deny rule.

- [ip-blocklist-p1.txt](ip-blocklist-p1.txt) — 4 historical P1 **candidates**, requires re-verification before operational enforcement.
- [ip-blocklist-full-review.txt](ip-blocklist-full-review.txt) — **293 public IPv4 candidates**, deduplicated from public reports, for log searches and manual triage ONLY.
- [master-ioc.csv](master-ioc.csv) — **347 data rows**: 338 IPv4-source observations representing 293 distinct IPv4 candidates, plus 5 domains and 4 hashes.
- [FULL-IP-README.md](FULL-IP-README.md) — source and false-positive caveats.

Do not label the complete review file as a verified malicious IP list. It may contain scanner, cloud, or benign shared endpoints; some IPv4 addresses are URL hosts rather than standalone malicious infrastructure. Require independent source confirmation, date review, tenant/business allowlist, expiration and CAB approval before firewall blocking.
