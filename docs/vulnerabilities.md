# Vulnerability overview / Tổng quan
Updated 2026-12-24 (Beckhoff OT scope).

| CVE | Impact | Fix |
|---|---|---|
| CVE-2026-142748 | Classic ASP.NET runtime compilation RCE, unauthenticated, CVSS 9.8 | Dec 8 .NET Framework update |
| CVE-2026-145705 | HTTP.sys memory disclosure, potential secret exposure | Dec 8 Windows cumulative update |
| CVE-2026-105519 | IIS access restriction bypass, possible RCE depending on configuration | Dec 10 out-of-band update |

Classic ASP.NET enabled on IIS is the primary NemesIIS exposure; ASP.NET Core alone is not affected by that CVE, but underlying IIS/HTTP.sys still requires assessment. Exchange, SharePoint, WSUS and RD Web require inventory. Unsupported systems without applicable fixes should be isolated and migrated. Microsoft confirmed worm propagation on Dec 15.

Sources: https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/
https://cert.europa.eu/publications/security-advisories/2026-024

## Exploitation status — 2026-12-18

| CVE | Reported status |
|---|---|
| CVE-2026-142748 | Active exploitation reported |
| CVE-2026-145705 | Active exploitation newly reported by Microsoft, per NCSC-NL |
| CVE-2026-105519 | Active exploitation reported |

No superseding KB verified in the Dec 18 review. Apply applicable current Windows cumulative/OOB and .NET updates per Microsoft; verify reboot and investigate prior exposure. [MSRC IIS2Bleed](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145705) (direct rendering unavailable during review).

## 2026-12-18 update
IIS2Bleed (CVE-2026-145705): NCSC-NL update Dec 17 16:00 confirms Microsoft reported active exploitation; MSRC page requires JavaScript in this review. [NCSC-NL](https://www.ncsc.nl/en/alerts/case-microsoft-net-framework-nemesiis). Exchange Team published a key rotation tool Dec 15, tested on SE RTM/CU1 only, not 2016/2019. Rotate per Mailbox server during maintenance after patching; Exchange default keys are per server, not shared across DAG. [Official tool](https://microsoft.github.io/CSS-Exchange/Security/Reset-ExchangeAspNetKeys/).
[ReversingLabs IOC source](https://www.reversinglabs.com/blog/threat-bulletin-additional-nemesiis-detection-signals).

## Industrial systems — Beckhoff advisory (Dec 21)
Windows IoT-based IPC/CX with vulnerable Windows versions and IIS exposure require an applicability assessment. TwinCAT PLC HMI Web TF1810 is not itself affected by the first two CVEs, but may be indirectly affected by CVE-2026-105519 through IIS if installed. Beckhoff RT Linux and TwinCAT/BSD installations are outside the advisory's scope. [Vendor advisory](https://download.beckhoff.com/download/Document/product-security/Advisories/advisory-2026-003.pdf) · [Product scope and mitigations](beckhoff-advisory-2026-003.md).
