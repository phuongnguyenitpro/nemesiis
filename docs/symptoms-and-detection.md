# Dấu hiệu và phát hiện / Detection
Review IIS W3C, HTTPERR, EDR, DNS, firewall and Windows event logs from Dec 8 or earlier if available. Preserve originals and UTC timestamps.

- Unexpected cmd.exe or powershell.exe children of w3wp.exe; correlate with unusual ASP.NET compilation.
- New or modified web application files, unknown services, accounts, scheduled tasks and Defender exclusions.
- Worm-associated task names WinDefUpd and WinDefUpdBoot; unexpected loader names iis.exe or iisadmin.exe (names alone are not proof).
- Unusual outbound traffic, repeated scanning, unexpected application errors or crashes.
- Files renamed with .sorry extension may indicate ransomware; isolate and preserve evidence immediately.
- HTTP errors alone do not prove success or failure; absence of IOC hits does not prove safety.

Sources: https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/
https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/
