# Vulnerability overview / Tổng quan
Updated 2026-12-16.

| CVE | Impact | Fix |
|---|---|---|
| CVE-2026-142748 | Classic ASP.NET runtime compilation RCE, unauthenticated, CVSS 9.8 | Dec 8 .NET Framework update |
| CVE-2026-145705 | HTTP.sys memory disclosure, potential secret exposure | Dec 8 Windows cumulative update |
| CVE-2026-105519 | IIS access restriction bypass, possible RCE depending on configuration | Dec 10 out-of-band update |

Classic ASP.NET enabled on IIS is the primary NemesIIS exposure; ASP.NET Core alone is not affected by that CVE, but underlying IIS/HTTP.sys still requires assessment. Exchange, SharePoint, WSUS and RD Web require inventory. Unsupported systems without applicable fixes should be isolated and migrated. Microsoft confirmed worm propagation on Dec 15.

Sources: https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/
https://cert.europa.eu/publications/security-advisories/2026-024
