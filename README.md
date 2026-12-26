<div align="center">

# NEMESIIS
### Microsoft IIS & ASP.NET · Threat Intelligence & Defense

**PhuongIT Security Knowledge Base**

![Version](https://img.shields.io/badge/version-1.2.0-2563eb)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20IIS-0078d4)
![Updated](https://img.shields.io/badge/updated-2026--12--26-64748b)
![IOC](https://img.shields.io/badge/IOC-review%20required-d97706)

[English](README.md) · [Tiếng Việt](README.vi.md) · [Changelog](CHANGELOG.md)

</div>

---

**NemesIIS – Threat Intelligence & Cyber Defense Toolkit**

A public defensive security resource maintained by PhuongIT for system administrators, infrastructure and network engineers, security engineers and SOC teams. It brings together IIS/ASP.NET vulnerability tracking, candidate IOC datasets, multi-vendor firewall scripts, attributed detection tools, Microsoft patch references, ransomware impact monitoring and incident response guidance.

**Detect Early. Defend Proactively. Respond Effectively.**

## Global Impact Dashboard | PhuongIT

*Reviewed 26 December 2026, 01:20 UTC (scoped Barracuda advisory update; impact cutoffs unchanged). Not a real-time feed.*

| Impacted servers (Huntress) | Organizations (Huntress) | Investigated servers (Sophos) | Customers (Sophos) |
| :---: | :---: | :---: | :---: |
| **≥ 3,722** | **~3,354** | **> 1,600** | **> 1,200** |

Huntress: Dec 15, 19:21 UTC; 1,712 partners; +327 servers (+9.63%) since Dec 12. Sophos: Dec 8–13. Do not sum cohorts. Global confirmed compromises and financial losses remain unknown.

| Ransomware / incident | Observation |
| --- | --- |
| Weaxor / Sorry | Sophos — reported incidents |
| Legacy Windows Server 2012 R2 | Huntress — ransomware observations |
| Sorry | Unit 42 — research honeypot, excluded from business victim totals |
| Trend Micro | [Vendor-confirmed information leak from 1 IIS server](https://www.trendmicro.com/ja_jp/about/announce/announces-20261215-01.html); impacted people unknown; not ransomware |

[Full Dashboard](impact/DASHBOARD.md) · [Ransomware Cases](impact/ransomware/cases.csv) · [Other Incidents](impact/incidents/cases.csv) · [Historical Trend](impact/statistics/daily-trend.csv) · [Source Registry](impact/sources/source-registry.md)

> **Dec 18 alert: IIS2Bleed active exploitation confirmed.** [NCSC-NL](https://www.ncsc.nl/en/alerts/case-microsoft-net-framework-nemesiis) · [Exchange key rotation](https://microsoft.github.io/CSS-Exchange/Security/Reset-ExchangeAspNetKeys/)

> **Dec 21 OT alert: Beckhoff Security Advisory 2026-003 v1.0.** Windows IoT-based IPC/CX devices may be affected; this is product exposure scope, not confirmed compromises. [Advisory digest](docs/beckhoff-advisory-2026-003.md) · [Original PDF](https://download.beckhoff.com/download/Document/product-security/Advisories/advisory-2026-003.pdf)

> **Dec 24 Barracuda alert:** Product assessment expanded to all three CVEs; no new confirmed incident or IOC. [Vendor advisory](https://trust.barracuda.com/security/cve-2026-142748-NemesIIS) · [Review](impact/reports/2026/2026-12-26.md)

## At a glance

| IPv4 | Master IOC | Microsoft KB | Detection toolkit |
| :---: | :---: | :---: | :---: |
| **293** | **355** | **18** | **5** |
| Unique candidates | Data rows | Catalog references | 3 scripts + 2 queries |

Master IOC: 340 IP-source observations, 6 domains, 8 hashes and 1 URL. IOC data snapshot: 20 December 2026, count rechecked 24 December. The 18 KB references include two previously released Dec 8 KBs added during the Beckhoff review.

> [!WARNING]
> All candidate indicators require review. Do not connect the full IP list directly to a production firewall. Patch status does not establish absence of compromise.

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
- [Latest impact and threat intelligence report](impact/reports/2026/2026-12-24.md)

## 02 · Threat intelligence

| Dataset | Purpose | Access |
| --- | --- | --- |
| Full IPv4 | 293 — Review only | [TXT](ioc/ip-blocklist-full-review.txt) · [RAW](https://raw.githubusercontent.com/phuongnguyenitpro/nemesiis/main/ioc/ip-blocklist-full-review.txt) |
| P1 candidates | 4 — Review required | [TXT](ioc/ip-blocklist-p1.txt) |
| Master IOC | 355 rows | [CSV](ioc/master-ioc.csv) · [RAW](https://raw.githubusercontent.com/phuongnguyenitpro/nemesiis/main/ioc/master-ioc.csv) |

[Source attribution and false-positive guidance](ioc/FULL-IP-README.md) · [FortiGate integration](firewall/fortigate/external-threat-feed.md)

## Multi-Vendor Firewall Toolkit · v1.2.0

[**Copy CLI · Full IPv4 review list**](firewall/cli/) · [FortiGate](firewall/cli/fortigate.txt) · [Check Point](firewall/cli/checkpoint.sh) · [Cisco ASA](firewall/cli/cisco-asa.txt) · [WatchGuard](firewall/cli/watchguard.txt)

These commands write isolated UAT objects when run. Never bind the full candidate list to a production deny rule.

[12-platform firewall guide and review previews](firewall/README.md) · [Offline generator](generators/generate-blocklist.py) · [Review manifest](firewall/review-manifest.json)

FortiGate · Cisco ASA / FMC · Sophos · Check Point · WatchGuard · Palo Alto · pfSense · OPNsense · MikroTik · Windows · Linux.

Public previews are non-importable, unapproved candidates. Actual exports require private approval, expiry and whitelist; no firewall deployment. Local Python tests passed; appliance/firmware UAT pending.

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
- [Beckhoff Security Advisory 2026-003](https://download.beckhoff.com/download/Document/product-security/Advisories/advisory-2026-003.pdf)
- [Microsoft MSRC](https://msrc.microsoft.com/update-guide/)
- [Palo Alto Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/)
- [OffSeq advisory](https://nemesiis.org/) · [Upstream toolkit](https://github.com/offseq/nemesiis-check)
- [Sophos IOC source](https://github.com/sophoslabs/IoCs/blob/master/NemesIIS_IOCs_Dec2026.csv)

---

<div align="center">

**Maintained by PhuongIT** · Defensive security · Community knowledge sharing

[Security](SECURITY.md) · [Disclaimer](DISCLAIMER.md) · [Changelog](CHANGELOG.md)

</div>
