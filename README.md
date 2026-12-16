# NemesIIS | PhuongIT

Defensive threat intelligence project for Microsoft IIS and ASP.NET. Version 1.0.0 release candidate.

## Scope
- IOC review and threat hunting
- Security patch tracking
- Firewall blocklist approval
- Incident response

## References
- [Microsoft Security guidance](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/)
- [Unit 42 analysis](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/)

Review source attribution, redistribution terms and current IOC validity before enforcement. No automatic production firewall changes. Scripts require lab testing.

## Defensive knowledge base (2026-12-16)
- [Vulnerabilities and affected systems](docs/vulnerabilities.md)
- [Symptoms and detection](docs/symptoms-and-detection.md)
- [Windows KB matrix](patches/windows-update-matrix.md)
- [Patch deployment runbook](docs/patch-runbook.md)
- [Impact statistics and timeline](reports/2026-12-16-impact.md)
- [Candidate IP feed](ioc/ip-blocklist-p1.txt) and [Master IOC](ioc/master-ioc.csv)

Microsoft confirmed worm activity on Dec 15. Patch, reboot, investigate and rotate exposed secrets. Candidate IOC data is not an approved production feed.

## December 16 full IOC and patch update
- **[Full observed IPv4 candidate list — 293 IPs (review only)](ioc/ip-blocklist-full-review.txt)** — **NOT** a production blocking feed.
- **[Master IOC with provenance (347 source records)](ioc/master-ioc.csv)** — includes IP, domains, hashes; all newly expanded IPs are unassessed/review-required.
- [IOC risk and source notes](ioc/FULL-IP-README.md). Preserve false-positive controls and manually approve indicators.
- [Technical overview based on independent OffSeq research](docs/technical-overview.md).
- [Original MIT-licensed OffSeq tool integration, with attribution](docs/offseq-toolkit.md): read-only PowerShell host check, two Python detection utilities and Sentinel/Splunk queries.
- [Microsoft Update Catalog KB downloads — 16 matched selections](patches/windows-update-matrix.md), including separate .NET and Windows OOB updates.

**Important:** Do not connect the 293-IP review dataset directly to a production FortiGate feed. Validate each address and its current purpose before deny-listing. The included source code is by OffSeq Cybersecurity and distributed under their MIT license, not a PhuongIT original tool.
