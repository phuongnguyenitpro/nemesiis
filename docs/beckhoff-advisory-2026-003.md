# Beckhoff Security Advisory 2026-003 | OT exposure and remediation

**Vendor publication and version:** 2026-12-21, v1.0. **Review:** 2026-12-24 01:00 UTC.
[Primary vendor PDF](https://download.beckhoff.com/download/Document/product-security/Advisories/advisory-2026-003.pdf) · [Vendor product security](https://www.beckhoff.com/secinfo)

| CVE | CVSS 3.1 (Beckhoff) | Risk |
| --- | ---: | --- |
| CVE-2026-142748 | 9.8 | .NET Framework RCE; potential control application disruption |
| CVE-2026-145705 | 7.5 | HTTP.sys memory disclosure |
| CVE-2026-105519 | 8.1 | IIS restriction bypass and possible RCE |

## Product applicability

The advisory identifies Beckhoff CX and IPC images running Windows IoT Enterprise. Actual exposure depends on installed Windows/.NET updates and IIS configuration; image version alone does not reflect installed OS patches.

| Windows IoT Enterprise | CX image family | IPC image family | Affected as-shipped image versions | Fixed image versions |
| --- | --- | --- | --- | --- |
| LTSB 2016 | CX1800-05* | IN-0406-* | ≤ 2026-29-9999Z | None provided; ESU path |
| LTSC 2019 | CX1800-07* | IN-0409-* | ≤ 2026-29-9999Z | ≥ 2026-31-0063A |
| LTSC 2021 | CX1800-09* | IN-0410-* | ≤ 2026-29-9999Z | ≥ 2026-31-0063A |
| LTSC 2024 (Windows 11) | CX1800-11* | IN-1211-* | ≤ 2026-29-9999Z | ≥ 2026-31-0063A |

Vendor scope also identifies potential indirect exposure of the optional TF1810 PLC HMI Web component in TwinCAT 3.1 XAR builds 4024/4026 to CVE-2026-105519 through IIS; TF1810 itself is not affected by the other two CVEs. Beckhoff RT Linux and TwinCAT/BSD are not affected by these Windows-specific issues according to the advisory.

## OT mitigation and acceptance

- Review image family, actual OS build, installed .NET versions and IIS/HMI dependency. Refer to the [Windows IoT patch matrix](../patches/windows-update-matrix.md#beckhoff-windows-iot--ot-applicability-reviewed-2026-12-24).
- Limit access to OT web services to authorized clients; disable unused services only after confirming operational dependencies. Avoid unintended HMI/control interruption.
- Use the vendor-qualified images or applicable OS updates; LTSB 2016 requires an ESU entitlement. Beckhoff notes a Windows 11 image-specific BAPI compatibility precaution involving HVCI. This is not general Windows guidance; have OT/security owners review the vendor procedure and compensating protection before applying any security-control exception.
- Back up before maintenance. Verify reboot, patch applicability, HMI, control-loop timing and rollback readiness in a controlled test environment before deployment.

## Evidence assessment

High confidence in vendor-published product scope and CVSS; actual deployment exposure, number of compromised devices, ransomware and losses are unknown. No attack IOC is supplied by this advisory. Its downloadable mitigation archive checksum is a legitimate vendor integrity reference, not a malicious indicator. No changes to candidate IOC or firewall data.

See [review log](../impact/reports/2026/2026-12-24.md) and [source registry](../impact/sources/source-registry.md).
