# NemesIIS technical and operational overview — 16/12/2026

[FACT] NemesIIS (CVE-2026-142748, CVSS 9.8) is pre-authentication code injection in the dynamic compilation stage of classic ASP.NET on .NET Framework hosted by IIS. A crafted request may execute code under the web application identity; no login is required. This is distinct from ASP.NET Core or .NET 5+, though a Windows/IIS host may run multiple application types.

### Exposure and symptoms
- Enumerate IIS servers, application pools, installed .NET Framework versions and `System.Web.dll` copies; a default IIS web site can be exposed where ASP.NET Framework is enabled.
- Hunt IIS W3C **and HTTPERR** logs: HTTP.sys may reject abnormal requests before W3C logging.
- Investigate unexpected `w3wp.exe` children (`cmd.exe`, `powershell.exe`, `vbc.exe`, `certutil.exe`), unusual runtime compilation artifacts, modified ASP.NET files and unexpected outbound connections.
- A suspicious request or a signature hit does not establish successful exploitation. A patch check does not establish the host is clean.

### Complete remediation
1. Patch the applicable December 8 2026 **.NET Framework** update (NemesIIS).
2. Patch the applicable December 10 2026 Windows **out-of-band** cumulative update (CVE-2026-105519), which also contains the December Windows security fixes for IIS2Bleed (CVE-2026-145705).
3. **Reboot Windows**. Recycling IIS alone is insufficient to ensure no worker has an old DLL loaded.
4. Verify fixed `System.Web.dll` files, running processes, the OS build and patch status via [OffSeq host check](offseq-toolkit.md) plus Windows servicing inventory.
5. If past compromise is suspected, investigate persistence, webshells and stolen machine keys; preserve evidence and rotate exposed secrets after containment and planned compatibility testing.
6. For Windows Server 2012/2012 R2 there is no Microsoft fix listed. Restrict exposure and migrate. Third-party micropatches are separate from official Microsoft servicing.

OffSeq is an independent project, not Microsoft. This document paraphrases its public advisory for operational use and adds source attribution; it is not an official Microsoft statement.

Sources: [nemesiis.org](https://nemesiis.org/), [Microsoft Security](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/), [MSRC](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748).
