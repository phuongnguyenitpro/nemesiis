# Windows patch matrix — 2026-12-16
Secondary-source KB mapping; confirm OS build, installed Framework, architecture, supersedence and prerequisites against MSRC before deployment.

| Windows Server | .NET Framework fix (Dec 8) | Windows OS update |
|---|---|---|
| 2025 | KB5137282 (3.5/4.8.1) | Dec 8 CU + applicable Dec 10 OOB or superseding update |
| 2022 | KB5137284 (4.8.1), KB5137287 (4.8) | Same applicability check |
| 2019 | KB5137289 (4.8), KB5137290 (4.7.2) | Same applicability check |
| 2016 | KB5137295 (4.8), KB5134786 (4.6.2–4.7.2; OS CU) | Verify applicable OOB and CVE coverage |
| 2012/R2 | No fix listed in cited advisory | Isolate and migrate; check support/ESU |

Exact OS CU/OOB KBs for 2019–2025 are pending primary-source verification; do not infer them from numbering.

MSRC: https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748
https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145705
https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519
KB mapping: https://security.utoronto.ca/advisories/critical-rce-in-microsoft-iis-and-asp-net-nemesiis/
https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/
