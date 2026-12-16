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
