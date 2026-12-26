# Global Impact Dashboard | PhuongIT
Reviewed 2026-12-26 01:20 UTC (scoped Barracuda advisory update); impact cutoffs unchanged.

| Huntress impacted servers | Huntress organizations | Sophos investigated servers | Sophos customers |
| :---: | :---: | :---: | :---: |
| **≥3,722** | **~3,354** | **>1,600** | **>1,200** |

Huntress observation cutoff: 2026-12-15 19:21 UTC (2026-12-16 02:21 ICT); 1,712 partners. Increase since Dec 12: 327 servers (+9.63%) and approximately 288 organizations. Sophos observation window: Dec 8–13. These are distinct, potentially overlapping vendor telemetry cohorts, not a worldwide victim count. Confirmed compromises worldwide and financial losses remain unknown.

## Industrial / OT product exposure — Beckhoff
On 2026-12-21 Beckhoff published [Security Advisory 2026-003 v1.0](https://download.beckhoff.com/download/Document/product-security/Advisories/advisory-2026-003.pdf) covering Windows-based IPC/CX products and three IIS-related CVEs. Product exposure is conditional on OS, image and configuration. The advisory does not report affected or compromised device counts, ransomware incidents or financial losses; these metrics remain unknown, and no victim totals were adjusted. See [advisory digest](../docs/beckhoff-advisory-2026-003.md) and [December 24 review](reports/2026/2026-12-24.md).

## Ransomware
Sophos reported Weaxor and Sorry incidents. Huntress observed ransomware on legacy Server 2012 R2 systems. Unit 42 observed Sorry on a research Exchange environment; research honeypots are excluded from business victim totals. Cross-report overlap is unknown.

## Confirmed non-ransomware incidents
[Trend Micro's official notice](https://www.trendmicro.com/ja_jp/about/announce/announces-20261215-01.html) dated Dec 15 confirms a data leak from one affected IIS server involving some partner portal users. The number of affected people is undisclosed. Over 50,000 group assets were identified as potentially affected, not compromised; do not add this figure to victim counts. No ransomware classification is supported. The vendor reports affected passwords reset and no impact on its products or services. See [incident registry](incidents/cases.csv).

## Threat intelligence
Huntress Dec 15: attempted ASP.NET machine key theft on Exchange, suspicious activity using shared Cloudflare Quick Tunnels, possible (unconfirmed) Pikabot linkage. Sophos Dec 16 20:48 UTC published product-specific mitigation guidance. [Daily report](reports/2026/2026-12-17.md).

[Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) · [Sophos ransomware analysis](https://www.sophos.com/en-us/blog/nemesiis-leads-to-multiple-strains-of-ransomware) · [Sophos protection guidance](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys) · [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/) · [CERT-In](https://www.cert-in.org.in/s2cMainServlet?CACODE=CICA-2026-3654&pageid=PUBADV01)

[Ransomware registry](ransomware/cases.csv) · [Other incidents](incidents/cases.csv) · [Historical trend](statistics/daily-trend.csv) · [Source registry](sources/source-registry.md)

## 2026-12-18 update
IIS2Bleed (CVE-2026-145705): NCSC-NL update Dec 17 16:00 confirms Microsoft reported active exploitation; MSRC page requires JavaScript in this review. [NCSC-NL](https://www.ncsc.nl/en/alerts/case-microsoft-net-framework-nemesiis). Exchange Team published a key rotation tool Dec 15, tested on SE RTM/CU1 only, not 2016/2019. Rotate per Mailbox server during maintenance after patching; Exchange default keys are per server, not shared across DAG. [Official tool](https://microsoft.github.io/CSS-Exchange/Security/Reset-ExchangeAspNetKeys/).
[ReversingLabs IOC source](https://www.reversinglabs.com/blog/threat-bulletin-additional-nemesiis-detection-signals).

## 2026-12-20 update
Added historical payload-delivery attribution from [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); no new unique IPv4 or P1 candidate. Impact statistics unchanged. [Daily review](reports/2026/2026-12-20.md).

## Barracuda product assessment
[Barracuda advisory](https://trust.barracuda.com/security/cve-2026-142748-NemesIIS), updated 2026-12-24 20:00 UTC, extends product assessment to CVE-2026-105519 and CVE-2026-145705. Assessment remains in progress. High confidence in vendor-reported scope only; no new malicious IOC, victim count or loss established. Its IIS2Bleed patch description conflicts with [CERT-EU](https://cert.europa.eu/publications/security-advisories/2026-024); retain existing Windows/.NET patch matrix and prior exploitation status.
