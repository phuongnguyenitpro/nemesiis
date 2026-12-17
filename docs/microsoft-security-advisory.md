# Microsoft Security Advisory — Operational digest

> Independent PhuongIT summary of [Microsoft Security Research, 11 December 2026 (updated 15 December)](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/). Not an official Microsoft publication.

## 01 · Threat overview

NemesIIS affects classic ASP.NET compilation; the separate IIS vulnerability can bypass access controls. Microsoft observed ARTEX-assisted intrusions and, on December 15, autonomous worm propagation.

## 02 · Investigation priorities

| Area | Evidence to correlate |
| --- | --- |
| Host | IIS worker/compiler activity, unexpected child processes, webshells |
| Network | Abnormal requests, outbound scanning |
| Persistence | Unexpected SYSTEM tasks, antivirus exclusions |
| Secrets | ASP.NET machine keys, application credentials |

## 03 · Required remediation

1. Apply the December 8 .NET update and December 10 Windows OOB update; the latter supersedes the December 8 Windows CU.
2. Complete one full server reboot after both installations.
3. Verify deployment; investigate previously exposed hosts.
4. Isolate compromised systems and recover trusted state. Replace exposed machine keys using supported procedures; synchronize keys across farm nodes.

## 04 · Temporary mitigation

Restrict access, apply vulnerability-specific WAF controls, and test applicable ASP.NET configuration hardening. These measures are not substitutes for patching.

## 05 · Defender and application protection

Review cloud protection, EDR blocking, compilation-directory exclusions and Exchange/SharePoint AMSI integration. Use the original advisory's detection and hunting sections for current Microsoft signatures and queries.

## 06 · Operational resources (PhuongIT)

| Task | Repository resource |
| --- | --- |
| Patch selection | [Microsoft Catalog matrix](../patches/windows-update-matrix.md) |
| Deployment | [Patch runbook](patch-runbook.md) |
| Host and log checks | [OffSeq toolkit](offseq-toolkit.md) |
| IOC triage | [Master IOC](../ioc/master-ioc.csv) |
| Recovery | [Incident response](incident-response.md) |
| Impact | [Live repository dashboard (daily verified snapshots)](../impact/DASHBOARD.md) |

For exact configuration settings, key-generation procedures, Defender detections and hunting queries, consult the [original Microsoft guidance](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/). No exploit examples or vendor code are reproduced here.

## 07 · 17 December cross-source update

See the [daily threat intelligence report](../impact/reports/2026/2026-12-17.md) for Exchange application pool hunting, shared-cloud false-positive controls, and Sophos product-specific protection guidance. No new Microsoft KB was verified during this review.
