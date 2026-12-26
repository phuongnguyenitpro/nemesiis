# Source registry
Reviewed: [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet), [Sophos](https://www.sophos.com/en-us/blog/nemesiis-leads-to-multiple-strains-of-ransomware), [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/), [BleepingComputer](https://www.bleepingcomputer.com/news/security/trend-micro-discloses-data-breach-after-nemesiis-attacks/).
Monitoring targets: Microsoft MSRC, Trend Micro, ESET, CISA, CERT-EU, Acronis, FortiGuard, SecurityWeek, The Hacker News, Reuters, Shadowserver, OffSeq and other credible sources. Prefer primary evidence. Record publication and observation dates separately. No claim of exhaustive coverage.

## Verified 2026-12-17
- [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) — Dec 15 telemetry cutoff and investigation update.
- [Trend Micro Japan official disclosure](https://www.trendmicro.com/ja_jp/about/announce/announces-20261215-01.html) — confirmed data leakage, not ransomware.
- [Sophos protection guidance](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys) — Dec 16 20:48 UTC product-specific update.
- [Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/) — Dec 12 IOC table, Dec 13 research honeypot observations.
- [CERT-In](https://www.cert-in.org.in/s2cMainServlet?CACODE=CICA-2026-3654&pageid=PUBADV01) — Dec 15 exploitation and mitigation advisory.
- [Microsoft Security](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/) — Dec 15 worm and IIS guidance.

## Reviewed 2026-12-18
- [NCSC-NL](https://www.ncsc.nl/en/alerts/case-microsoft-net-framework-nemesiis) — Dec 17 update, corroborates Microsoft active exploitation status for IIS2Bleed.
- [Microsoft MSRC CVE-2026-145705](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145705) — primary reference; direct rendering unavailable during review.
- [Microsoft CSS-Exchange](https://microsoft.github.io/CSS-Exchange/Security/Reset-ExchangeAspNetKeys/) — Exchange key rotation guidance, Dec 15.
- [ReversingLabs](https://www.reversinglabs.com/blog/threat-bulletin-additional-nemesiis-detection-signals) — Dec 15 malware hashes and historical C2 evidence; current IP activity unknown.
- [BleepingComputer](https://www.bleepingcomputer.com/news/microsoft/microsoft-flags-windows-iis2bleed-flaw-as-actively-exploited/) — Dec 17 secondary exploitation/KEV reporting.

See [daily report](../reports/2026/2026-12-18.md). No new aggregate impact count verified.

## Verified 2026-12-20
- [Field Effect](https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748) — Dec 10 04:15 UTC first-party observation of attempted security-tool interference and persistence; historical payload delivery host and hostname. The Dec 16 update includes defensive hunting guidance. [Scoped review](../reports/2026/2026-12-20.md).

## Verified 2026-12-24 (01:00 UTC)
- [Beckhoff Security Advisory 2026-003 v1.0](https://download.beckhoff.com/download/Document/product-security/Advisories/advisory-2026-003.pdf) — published/updated 2026-12-21; first-party OT product exposure and remediation guidance for IPC/CX and Windows IoT. High confidence for vendor-described scope; compromise and loss counts unknown; no malicious IOC provided.
- [Microsoft Support KB5139806](https://support.microsoft.com/en-us/servicing/dotnetframework/windows-10/21h2/2026/12/december-8-2026-5139806) · [Microsoft Update Catalog](https://catalog.update.microsoft.com/Search.aspx?q=5139806) — Dec 8 .NET update for Windows 10 21H2, explicitly addresses CVE-2026-142748.
- [Microsoft Support KB5139772](https://support.microsoft.com/en-gb/servicing/dotnetframework/windows-10/1809/2026/12/december-8-2026-5139772) · [Microsoft Update Catalog](https://catalog.update.microsoft.com/Search.aspx?q=5139772) — Dec 8 .NET update covering Windows 10 1809 and Windows Server 2019, explicitly addresses CVE-2026-142748.

[Scoped daily report](../reports/2026/2026-12-24.md). No new IOC or incident count established by these sources.

## Reviewed 2026-12-26
- [Barracuda advisory](https://trust.barracuda.com/security/cve-2026-142748-NemesIIS), updated 2026-12-24 20:00 UTC, extends product assessment to CVE-2026-105519 and CVE-2026-145705. Assessment remains in progress. High confidence in vendor-reported scope only; no new malicious IOC, victim count or loss established. Its IIS2Bleed patch description conflicts with [CERT-EU](https://cert.europa.eu/publications/security-advisories/2026-024); retain existing Windows/.NET patch matrix and prior exploitation status.
