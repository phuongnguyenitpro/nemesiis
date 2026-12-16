# Changelog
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
