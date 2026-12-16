# OffSeq NemesIIS defensive toolkit — integration

The tools in `third_party/offseq/` are **upstream software by OffSeq Cybersecurity**, sourced from [offseq/nemesiis-check](https://github.com/offseq/nemesiis-check) and licensed under **MIT** (see [original license](../third_party/offseq/LICENSE)). They are NOT authored by PhuongIT. This copy is stored without code modifications at initial import on 16 Dec 2026. Re-check upstream before use, and retain attribution on any redistribution.

| Tool | Purpose | Use case |
|---|---|---|
| [Check-NemesIIS.ps1](../third_party/offseq/Check-NemesIIS.ps1) | Compare `System.Web.dll` versions, inspect IIS/ASP.NET presence, loaded assemblies, pending reboot and Windows patch info | Local server inventory; read-only; elevated Windows PowerShell |
| [nemesiis_exposure.py](../third_party/offseq/nemesiis_exposure.py) | Identify potential exposure via benign web requests | Authorized external host scan only; does NOT prove patch status |
| [hunt_iis_logs.py](../third_party/offseq/hunt_iis_logs.py) | Hunt IIS W3C and HTTPERR logs for suspicious requests | Offline log triage, including compressed archives |
| [KQL](../third_party/offseq/queries/nemesiis_high.kql) / [SPL](../third_party/offseq/queries/nemesiis_high.spl) | High-priority log detection | Microsoft Sentinel / Splunk; adapt schemas |

## Windows PowerShell example (elevated)

```powershell
.\third_party\offseq\Check-NemesIIS.ps1 | Tee-Object ".\nemesiis-$env:COMPUTERNAME.json"
$LASTEXITCODE
```

Interpret verdicts: PATCHED, NOT_AFFECTED_PLATFORM, VULNERABLE_UNPATCHED, NO_FIX_AVAILABLE_REVIEW, PATCHED_PENDING_RESTART, UNKNOWN. The standalone host check does not prove an uncompromised host. Review Windows OOB status separately.

## Offline log review

```powershell
python .\third_party\offseq\hunt_iis_logs.py 'C:\inetpub\logs\LogFiles' 'C:\Windows\System32\LogFiles\HTTPERR' --summary clients.json
```

## External exposure (authorized systems ONLY)

```bash
python third_party/offseq/nemesiis_exposure.py https://example.org/
```

All scripts are third-party, not independently runtime-tested by PhuongIT in this repository. Test in DEV/UAT with approved change controls before PROD. No active exploit code is included. Document upstream revision and checksums in your deployment change record.

Primary references: [OffSeq toolkit](https://github.com/offseq/nemesiis-check), [OffSeq NemesIIS advisory](https://nemesiis.org/).
