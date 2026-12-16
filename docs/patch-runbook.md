# Quy trình cập nhật / Patch runbook
1. Inventory OS build, Framework, IIS roles, exposure, dependencies and owner. Prioritize public-facing hosts.
2. Preserve evidence if compromise suspected; isolate and invoke IR. Verify recoverable backup, application configuration and recovery media. Approve emergency change and rollback plan.
3. Test applicable Dec 8 .NET and Windows updates plus Dec 10 OOB (or verified superseding updates) in DEV/UAT. Follow vendor prerequisites and installation order.
4. PROD: drain HA nodes individually, install applicable packages, reboot host (iisreset alone is insufficient), check service health before returning node to pool.
5. Verify installed packages via DISM/Windows servicing inventory and .NET update records; check pending reboot and MSRC applicability. Get-HotFix alone may miss .NET packages.
6. Test authentication, application transactions, API, database and mail flow as applicable; record evidence and sign-off.
7. Hunt for compromise; rotate exposed secrets and ASP.NET machine keys after patching and containment, coordinating web farm nodes. Rebuild compromised hosts from trusted media if integrity cannot be assured.
8. WAF/IPS and approved IOC deny rules are temporary or supplementary controls, not patch substitutes. Remove unused ASP.NET features only after dependency checks.

Source: https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/
https://cert.europa.eu/publications/security-advisories/2026-024
