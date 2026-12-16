<div align="center">

# NEMESIIS
### Microsoft IIS & ASP.NET · Threat Intelligence & Defense

**PhuongIT Security Knowledge Base**

![Version](https://img.shields.io/badge/version-1.0.0--RC-2563eb)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20IIS-0078d4)
![Updated](https://img.shields.io/badge/updated-2026--12--16-64748b)
![IOC](https://img.shields.io/badge/IOC-review%20required-d97706)

[English](README.md) · [Tiếng Việt](README.vi.md) · [Changelog](CHANGELOG.md)

</div>

---

A defensive knowledge base for infrastructure engineers, system administrators and SOC teams. Consolidates vulnerability guidance, patch references, candidate indicators and attributed detection tools.

## At a glance

| IPv4 | Master IOC | Microsoft KB | Detection toolkit |
| :---: | :---: | :---: | :---: |
| **293** | **347** | **16** | **5** |
| Unique candidates | Data rows | Catalog references | 3 scripts + 2 queries |

Master IOC: 338 IP-source observations, 5 domains and 4 hashes. Snapshot: 16 December 2026.

> [!WARNING]
> All candidate indicators require review. Do not connect the full IP list directly to a production firewall. Patch status does not establish absence of compromise.

## Global Impact Dashboard | PhuongIT

*Snapshot reviewed 16 December 2026 — not a live feed.*

| Impacted servers (Huntress) | Organizations (Huntress) | Investigated servers (Sophos) | Customers (Sophos) |
| :---: | :---: | :---: | :---: |
| **≥ 3,395** | **~3,066** | **> 1,600** | **> 1,200** |

Huntress: Dec 12, 13:33 UTC; Sophos: Dec 8–13. Do not sum cohorts. Global confirmed compromises and financial losses remain unknown.

| Ransomware / incident | Observation |
| --- | --- |
| Weaxor / Sorry | Sophos — reported incidents |
| Legacy Windows Server 2012 R2 | Huntress — ransomware observations |
| Sorry | Unit 42 — research honeypot, excluded from business victim totals |
| Trend Micro | Breach report pending primary-source review; not classified as ransomware |

[Full Dashboard](impact/DASHBOARD.md) · [Ransomware Cases](impact/ransomware/cases.csv) · [Historical Trend](impact/statistics/daily-trend.csv) · [Source Registry](impact/sources/source-registry.md)

## Microsoft Security Advisory · 15 December 2026

**[Microsoft guidance — operational digest](docs/microsoft-security-advisory.md)** — ARTEX, worm activity, investigation, patching, machine keys and Defender.

[Original Microsoft article](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/) · [KB downloads](patches/windows-update-matrix.md) · [Incident response](docs/incident-response.md)

## 01 · Vulnerability & impact

| CVE | Description |
| --- | --- |
| CVE-2026-142748 | NemesIIS — ASP.NET Framework RCE |
| CVE-2026-145705 | IIS2Bleed — Information disclosure |
| CVE-2026-105519 | IIS access restriction bypass |

See the linked advisories for applicability and current verification. The impact report distinguishes observed exploitation from confirmed compromise.

- [Technical overview](docs/technical-overview.md)
- [Affected systems](docs/vulnerabilities.md)
- [Symptoms and detection](docs/symptoms-and-detection.md)
- [Impact statistics and timeline](reports/2026-12-16-impact.md)

## 02 · Threat intelligence

| Dataset | Purpose | Access |
| --- | --- | --- |
| Full IPv4 | 293 — Review only | [TXT](ioc/ip-blocklist-full-review.txt) · [RAW](https://raw.githubusercontent.com/phuongnguyenitpro/nemesiis/main/ioc/ip-blocklist-full-review.txt) |
| P1 candidates | 4 — Review required | [TXT](ioc/ip-blocklist-p1.txt) |
| Master IOC | 347 rows | [CSV](ioc/master-ioc.csv) · [RAW](https://raw.githubusercontent.com/phuongnguyenitpro/nemesiis/main/ioc/master-ioc.csv) |

[Source attribution and false-positive guidance](ioc/FULL-IP-README.md) · [FortiGate integration](firewall/fortigate/external-threat-feed.md)

## 03 · Patch & recovery

**[Microsoft KB download matrix](patches/windows-update-matrix.md)**

| Patch track | Purpose |
| --- | --- |
| .NET Framework — 08/12 | NemesIIS |
| Windows CU / OOB — 10/12 | IIS-related fixes; verify applicability |

Inventory → Contain → Backup → DEV/UAT validation → PROD patch → Reboot → Verify → Threat hunt

[Patch runbook](docs/patch-runbook.md) · [Incident response](docs/incident-response.md)

## 04 · Detection toolkit

| Tool | Purpose |
| --- | --- |
| [Check-NemesIIS.ps1](third_party/offseq/Check-NemesIIS.ps1) | Local patch and assembly checks |
| [hunt_iis_logs.py](third_party/offseq/hunt_iis_logs.py) | IIS / HTTPERR log hunting |
| [nemesiis_exposure.py](third_party/offseq/nemesiis_exposure.py) | Authorized exposure assessment |
| [KQL](third_party/offseq/queries/nemesiis_high.kql) / [SPL](third_party/offseq/queries/nemesiis_high.spl) | Sentinel / Splunk |

[Usage guide](docs/offseq-toolkit.md) · [Original OffSeq MIT license](third_party/offseq/LICENSE)

Tools are authored by OffSeq, not PhuongIT. Local runtime testing remains pending. Only use on authorized systems.

## 05 · References

- [Microsoft Security guidance](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/)
- [Microsoft MSRC](https://msrc.microsoft.com/update-guide/)
- [Palo Alto Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/)
- [OffSeq advisory](https://nemesiis.org/) · [Upstream toolkit](https://github.com/offseq/nemesiis-check)
- [Sophos IOC source](https://github.com/sophoslabs/IoCs/blob/master/NemesIIS_IOCs_Dec2026.csv)

---

<div align="center">

**Maintained by PhuongIT** · Defensive security · Community knowledge sharing

[Security](SECURITY.md) · [Disclaimer](DISCLAIMER.md) · [Changelog](CHANGELOG.md)

</div>
