# Microsoft security update download matrix (checked 2026-12-16)

**Direct official download selection:** Each [Microsoft Update Catalog] link opens Microsoft's catalog filtered to the actual KB. Click **Download**, choose the entry matching Windows Server build, x64/ARM64 and .NET version, then obtain the Microsoft-hosted MSU/CAB package. We intentionally do not invent or hardcode package-specific download URLs (which differ by OS/architecture). Confirm MSRC supersedence prior to deployment.

Two **different** patch tracks are required: **NemesIIS CVE-2026-142748** needs the December 8 .NET Framework update; **CVE-2026-105519** needs the December 10 Windows OOB update. That cumulative OOB Windows update also includes the December Windows fixes for IIS2Bleed (CVE-2026-145705), but does **not** replace the NemesIIS .NET Framework update. Reboot and verify the loaded `System.Web.dll` build. Windows Server 2016 .NET 3.5/4.6.2–4.7.2 fixes are carried in its Windows CU (KB5134786).

| OS | Applicable stack | KB | Official Microsoft download / catalog | Purpose |
|---|---|---|---|---|
| Windows Server 2025 | 3.5 + 4.8.1 | KB5137282 | [Microsoft Download — KB5137282](https://www.catalog.update.microsoft.com/Search.aspx?q=KB5137282) | Dec 8 .NET / NemesIIS |
| Windows Server 2022 | 3.5 + 4.8.1 | KB5137284 | [Microsoft Download — KB5137284](https://www.catalog.update.microsoft.com/Search.aspx?q=KB5137284) | Dec 8 .NET / NemesIIS |
| Windows Server 2022 | 3.5 + 4.8 | KB5137287 | [Microsoft Download — KB5137287](https://www.catalog.update.microsoft.com/Search.aspx?q=KB5137287) | Dec 8 .NET / NemesIIS |
| Windows Server 2019 | 3.5 + 4.8 | KB5137289 | [Microsoft Download — KB5137289](https://www.catalog.update.microsoft.com/Search.aspx?q=KB5137289) | Dec 8 .NET / NemesIIS |
| Windows Server 2019 | 3.5 + 4.7.2 | KB5137290 | [Microsoft Download — KB5137290](https://www.catalog.update.microsoft.com/Search.aspx?q=KB5137290) | Dec 8 .NET / NemesIIS |
| Windows Server 2016 | 4.8 | KB5137295 | [Microsoft Download — KB5137295](https://www.catalog.update.microsoft.com/Search.aspx?q=KB5137295) | Dec 8 .NET / NemesIIS |
| Windows Server 2016 | 3.5 + 4.6.2–4.7.2 | KB5134786 | [Microsoft Download — KB5134786](https://www.catalog.update.microsoft.com/Search.aspx?q=KB5134786) | Dec 8 Windows CU carrying NemesIIS fix |
| Windows Server 2025 | Windows CU | KB5143580 | [Microsoft Download — KB5143580](https://www.catalog.update.microsoft.com/Search.aspx?q=KB5143580) | Dec 10 OOB / CVE-2026-105519 |
| Windows Server 2025 (Hotpatch) | Hotpatch eligible | KB5143588 | [Microsoft Download — KB5143588](https://www.catalog.update.microsoft.com/Search.aspx?q=KB5143588) | Dec 10 OOB / Hotpatch; check enrollment |
| Windows Server 2022 | Windows CU | KB5143584 | [Microsoft Download — KB5143584](https://www.catalog.update.microsoft.com/Search.aspx?q=KB5143584) | Dec 10 OOB / CVE-2026-105519 |
| Windows Server 2019 | Windows CU | KB5143582 | [Microsoft Download — KB5143582](https://www.catalog.update.microsoft.com/Search.aspx?q=KB5143582) | Dec 10 OOB / CVE-2026-105519 |
| Windows Server 2016 | Windows CU | KB5143581 | [Microsoft Download — KB5143581](https://www.catalog.update.microsoft.com/Search.aspx?q=KB5143581) | Dec 10 OOB / CVE-2026-105519 |
| Windows 11 24H2/25H2/26H2 | Windows CU | KB5143579 | [Microsoft Download — KB5143579](https://www.catalog.update.microsoft.com/Search.aspx?q=KB5143579) | Dec 10 OOB |
| Windows 11 (Hotpatch eligible) | Hotpatch | KB5143587 | [Microsoft Download — KB5143587](https://www.catalog.update.microsoft.com/Search.aspx?q=KB5143587) | Dec 10 OOB |
| Windows 11 26H1 | Windows CU | KB5143578 | [Microsoft Download — KB5143578](https://www.catalog.update.microsoft.com/Search.aspx?q=KB5143578) | Dec 10 OOB |
| Windows 10 21H2/22H2 | Windows CU | KB5143583 | [Microsoft Download — KB5143583](https://www.catalog.update.microsoft.com/Search.aspx?q=KB5143583) | Dec 10 OOB |

Windows Server 2012/R2: Microsoft does not list a patch for this CVE; restrict access, assess supported compensating measures and plan migration. Windows 11 23H2: the advisory update row was withdrawn; migrate to supported builds. A KB search result is not proof of applicability or successful installation.

Verification references:
- [MSRC NemesIIS CVE-2026-142748](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748)
- [MSRC IIS2Bleed CVE-2026-145705](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145705)
- [MSRC IIS CVE-2026-105519](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519)
- [OffSeq fixed-build reference](https://nemesiis.org/)
- [University of Toronto security advisory](https://security.utoronto.ca/advisories/critical-rce-in-microsoft-iis-and-asp-net-nemesiis/)
- [Microsoft OOB customer guidance](https://www.microsoft.com/en-us/msrc/blog/2026/12/customer-guidance-for-the-out-of-band-iis-security-update-cve-2026-105519)

**Release gate:** DEV/UAT verification, rollback, backup and application acceptance precede PROD. Never install a KB based on OS name alone: verify actual build, installed Framework version, superseding CU, architecture, prerequisites and hotpatch enrollment.
