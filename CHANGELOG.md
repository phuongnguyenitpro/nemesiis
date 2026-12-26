# Changelog

## 2026-12-26 — Barracuda advisory update (v1.2.0 unchanged)
- Added vendor product assessment and documented conflicting IIS2Bleed patch description; no patch matrix, IOC, impact or firewall changes. [Scoped review](impact/reports/2026/2026-12-26.md).

## 2026-12-24 — Beckhoff OT advisory and KB reference update (toolkit v1.2.0 unchanged)
- Added first-party Beckhoff Advisory 2026-003 v1.0 (published Dec 21), Windows IoT IPC/CX product exposure, TwinCAT HMI scope and two-track OT patch guidance including ESU/compatibility precautions.
- Added two Microsoft-confirmed Dec 8 .NET KB references (KB5139806 and KB5139772); unique KB reference count 16 → 18. This is a reference expansion, not new patch release.
- Synchronized English/Vietnamese README, impact dashboard, sources, timeline, vulnerability documentation and [scoped review](impact/reports/2026/2026-12-24.md).
- No new malicious IOC or confirmed incident count; 355 master rows, 293 IPv4 and 4 P1 candidates remain unchanged. Existing impact cutoffs, CSVs, generator, firewall review previews and release tags preserved.

## v1.2.0 — 2026-12-20 · Multi-Vendor Firewall Toolkit
- Added offline generator for 12 platforms, vendor-specific preview files and configuration guidance with official references; review-only previews do not import directly.
- Approved exports require private CSV with exact master IOC source, P1/P2, reviewer, expiry, and whitelist. No network/device operations; staged objects or disabled Windows rules only.
- Eight local Python unit tests passed; review output reproducible; device-specific UAT remains pending.
- No IOC data or P1 list changed by this release. [Toolkit](firewall/README.md).

### 2026-12-20 — Historical IOC source attribution
- Added direct Field Effect attribution to an existing IPv4 and one historical payload-delivery hostname (Dec 10 report); master IOC 355 observations, unique IPv4 remains 293.
- Updated both README files, dashboard, source registry and scoped daily report. No new impact count, P1 candidate or firewall change. [Daily report](impact/reports/2026/2026-12-20.md).

### 2026-12-18 — Exploitation status and IOC delta
- Recorded reported active exploitation of IIS2Bleed (CVE-2026-145705), corroborated by NCSC-NL; direct MSRC rendering was unavailable during review.
- Linked Microsoft Exchange ASP.NET key rotation guidance; tested on SE RTM/CU1, not 2016/2019.
- Added three malware SHA256 observations and one historical Cobalt Strike C2 source observation from ReversingLabs. Master IOC: 353 rows; unique IPv4: 293. P1 list unchanged.
- Retained Huntress impact cutoff Dec 15 19:21 UTC (3,722 servers); no verified superseding KB or aggregate count in reviewed sources.
- No firewall changes or release/tag changes. [Daily report](impact/reports/2026/2026-12-18.md).

### 2026-12-17 — Verified impact and IOC delta
- Refreshed both README dashboards and data files: Huntress ≥3,722 impacted servers, ~3,354 organizations and 1,712 partners as of Dec 15 19:21 UTC.
- Added vendor-confirmed Trend Micro data disclosure to separate non-ransomware registry; customer count unknown.
- Added 2 previously published missing Unit 42 indicators (URL and SHA256 ransom note); clarified roles of 2 previously listed IP-source observations. Master IOC now 349 rows; unique IPv4 remains 293 and P1 list remains unchanged (4 review-only candidates).
- Added daily report, source citations and timeline; retained historical observations. Daily scheduled review updates repository only when verified changes exist; no firewall modification, no change to prior release/tag.

## v1.0.0 — 2026-12-16 (release candidate)
Initial public project documentation. IOC publication and Windows runtime validation pending.

### 2026-12-16 — documentation expansion
Added vulnerability overview, detection, KB matrix, patch runbook and impact timeline. Exact OS OOB KBs and production IOC approval remain pending.

### 2026-12-16 — Full IP review / OffSeq / Microsoft KB
- Aggregated and de-duplicated 293 public IPv4 candidates; separated review-only dataset from approved blocking.
- Expanded master IOC to 347 attributed source rows plus prior domain/hash indicators (all review-required).
- Imported 3 unmodified OffSeq MIT detection tools, 2 analytics queries and their LICENSE into third_party/offseq/.
- Added technical overview derived from nemesiis.org and safe usage documentation.
- Added 16 official Microsoft Update Catalog download-search links for Windows/.NET and emergency OOB patch paths.
- No production blocking action or local Windows execution performed.
