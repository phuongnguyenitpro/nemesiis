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

Dự án chia sẻ tri thức phòng thủ công khai do PhuongIT duy trì, dành cho quản trị hệ thống, kỹ sư hạ tầng, mạng, bảo mật và SOC. Tổng hợp thông tin lỗ hổng IIS/ASP.NET, IOC ứng viên, script cho nhiều nền tảng Firewall, công cụ phát hiện có ghi nhận nguồn, bản vá Microsoft, thống kê ảnh hưởng ransomware và hướng dẫn ứng cứu sự cố.

**Phát hiện sớm – Phòng thủ chủ động – Ứng phó hiệu quả.**

## Global Impact Dashboard | PhuongIT

*Rà soát 26/12/2026, 01:20 UTC (bổ sung Barracuda; giữ nguyên mốc thống kê ảnh hưởng) — không phải dữ liệu thời gian thực.*

| Máy chủ ảnh hưởng (Huntress) | Tổ chức (Huntress) | Máy chủ điều tra (Sophos) | Khách hàng (Sophos) |
| :---: | :---: | :---: | :---: |
| **≥ 3,722** | **~3,354** | **> 1,600** | **> 1,200** |

Huntress: 15/12, 19:21 UTC; 1.712 đối tác; tăng 327 máy chủ (+9,63%) so với 12/12. Sophos: 08–13/12. Không cộng dồn hai tập dữ liệu. Tổng số xâm nhập xác nhận và thiệt hại tài chính toàn cầu chưa xác định.

| Ransomware / sự cố | Ghi nhận |
| --- | --- |
| Weaxor / Sorry | Sophos — sự cố được báo cáo |
| Legacy Windows Server 2012 R2 | Huntress — ghi nhận ransomware |
| Sorry | Unit 42 — honeypot nghiên cứu, không tính là nạn nhân doanh nghiệp |
| Trend Micro | [Hãng xác nhận rò rỉ dữ liệu từ 1 máy chủ IIS](https://www.trendmicro.com/ja_jp/about/announce/announces-20261215-01.html); chưa rõ số người ảnh hưởng; không phân loại ransomware |

[Full Dashboard](impact/DASHBOARD.md) · [Ransomware Cases](impact/ransomware/cases.csv) · [Other Incidents](impact/incidents/cases.csv) · [Historical Trend](impact/statistics/daily-trend.csv) · [Source Registry](impact/sources/source-registry.md)

> **Cảnh báo 18/12: IIS2Bleed đã được xác nhận khai thác thực tế.** [NCSC-NL](https://www.ncsc.nl/en/alerts/case-microsoft-net-framework-nemesiis) · [Exchange key rotation](https://microsoft.github.io/CSS-Exchange/Security/Reset-ExchangeAspNetKeys/)

> **Cảnh báo OT 21/12: Beckhoff Security Advisory 2026-003 v1.0.** IPC/CX chạy Windows IoT có thể bị ảnh hưởng; đây là phạm vi sản phẩm dễ tổn thương, không phải số ca xâm nhập. [Thông tin hãng và hướng dẫn](docs/beckhoff-advisory-2026-003.md) · [Bản gốc PDF](https://download.beckhoff.com/download/Document/product-security/Advisories/advisory-2026-003.pdf)

> **Cảnh báo Barracuda 24/12:** Mở rộng đánh giá sản phẩm sang cả ba CVE; chưa có IOC hoặc ca xâm nhập mới được xác nhận. [Nguồn hãng](https://trust.barracuda.com/security/cve-2026-142748-NemesIIS) · [Báo cáo](impact/reports/2026/2026-12-26.md)

## Tổng quan dữ liệu

| IPv4 | Master IOC | Microsoft KB | Detection toolkit |
| :---: | :---: | :---: | :---: |
| **293** | **355** | **18** | **5** |
| IP ứng viên duy nhất | Dòng dữ liệu | Mục tham chiếu tải | 3 scripts + 2 queries |

Master IOC: 340 lượt ghi nhận IP, 6 domain, 8 hash và 1 URL. IOC giữ nguyên dữ liệu 20/12/2026, đối chiếu lại 24/12/2026. 18 mã KB tham chiếu, gồm hai KB đã phát hành 08/12 được bổ sung trong lượt rà soát Beckhoff.

> [!WARNING]
> Toàn bộ IOC ứng viên cần được kiểm chứng. Không kết nối danh sách IP đầy đủ trực tiếp vào Firewall PROD. Đã vá lỗi không đồng nghĩa máy chủ chưa bị xâm nhập.

## Microsoft Security Advisory · 15/12/2026

**[Hướng dẫn ứng cứu theo Microsoft](docs/microsoft-security-advisory.md)** — ARTEX, worm tự lây lan, điều tra, bản vá, machine key và Defender.

[Đọc bài gốc Microsoft](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/) · [Danh sách KB](patches/windows-update-matrix.md) · [Quy trình ứng cứu](docs/incident-response.md)

## 01 · Lỗ hổng và ảnh hưởng

| CVE | Mô tả |
| --- | --- |
| CVE-2026-142748 | NemesIIS — ASP.NET Framework RCE |
| CVE-2026-145705 | IIS2Bleed — Information disclosure |
| CVE-2026-105519 | IIS access restriction bypass |

Đối chiếu advisory để xác định phạm vi áp dụng. Báo cáo ảnh hưởng phân biệt hoạt động khai thác quan sát được với xâm nhập đã xác nhận.

- [Tổng quan kỹ thuật](docs/technical-overview.md)
- [Hệ thống ảnh hưởng](docs/vulnerabilities.md)
- [Triệu chứng và phát hiện](docs/symptoms-and-detection.md)
- [Báo cáo ảnh hưởng và Threat Intelligence mới nhất](impact/reports/2026/2026-12-24.md)

## 02 · Threat Intelligence

| Dữ liệu | Mục đích | Truy cập |
| --- | --- | --- |
| Full IPv4 | 293 — Review only | [TXT](ioc/ip-blocklist-full-review.txt) · [RAW](https://raw.githubusercontent.com/phuongnguyenitpro/nemesiis/main/ioc/ip-blocklist-full-review.txt) |
| P1 candidates | 4 — Review required | [TXT](ioc/ip-blocklist-p1.txt) |
| Master IOC | 355 rows | [CSV](ioc/master-ioc.csv) · [RAW](https://raw.githubusercontent.com/phuongnguyenitpro/nemesiis/main/ioc/master-ioc.csv) |

[Nguồn dữ liệu và kiểm soát False Positive](ioc/FULL-IP-README.md) · [FortiGate integration](firewall/fortigate/external-threat-feed.md)

## Multi-Vendor Firewall Toolkit · v1.2.0

[**Copy CLI · Full IPv4 review list**](firewall/cli/) · [FortiGate](firewall/cli/fortigate.txt) · [Check Point](firewall/cli/checkpoint.sh) · [Cisco ASA](firewall/cli/cisco-asa.txt) · [WatchGuard](firewall/cli/watchguard.txt)

Các lệnh ghi cấu hình UAT khi chạy. Không gắn cả danh sách vào chính sách chặn.

[Hướng dẫn 12 nền tảng và bản xem trước](firewall/README.md) · [Generator offline](generators/generate-blocklist.py) · [Manifest rà soát](firewall/review-manifest.json)

FortiGate · Cisco ASA / FMC · Sophos · Check Point · WatchGuard · Palo Alto · pfSense · OPNsense · MikroTik · Windows · Linux.

Bản xem trước công khai không phải file nhập firewall. Chỉ xuất file cấu hình riêng khi có phê duyệt IOC, thời hạn và whitelist. Không tự triển khai. Đã kiểm thử Python cục bộ; chưa UAT trên thiết bị/firmware thực tế.

## 03 · Bản vá và khôi phục

**[Danh sách KB và link tải Microsoft](patches/windows-update-matrix.md)**

| Nhóm bản vá | Mục đích |
| --- | --- |
| .NET Framework — 08/12 | NemesIIS |
| Windows CU / OOB — 10/12 | IIS-related fixes; verify applicability |

Kiểm kê → Cô lập → Sao lưu → Kiểm thử DEV/UAT → Vá PROD → Reboot → Xác minh → Threat Hunting

[Quy trình vá lỗi](docs/patch-runbook.md) · [Incident response](docs/incident-response.md)

## 04 · Công cụ phát hiện

| Tool | Chức năng |
| --- | --- |
| [Check-NemesIIS.ps1](third_party/offseq/Check-NemesIIS.ps1) | Kiểm tra bản vá và assembly |
| [hunt_iis_logs.py](third_party/offseq/hunt_iis_logs.py) | IIS / HTTPERR log hunting |
| [nemesiis_exposure.py](third_party/offseq/nemesiis_exposure.py) | Kiểm tra phơi lộ trong phạm vi được phép |
| [KQL](third_party/offseq/queries/nemesiis_high.kql) / [SPL](third_party/offseq/queries/nemesiis_high.spl) | Sentinel / Splunk |

[Hướng dẫn sử dụng](docs/offseq-toolkit.md) · [Original OffSeq MIT license](third_party/offseq/LICENSE)

Công cụ do OffSeq phát triển, không phải mã nguồn của PhuongIT. Chưa kiểm thử thực thi tại môi trường nội bộ. Chỉ sử dụng trên hệ thống được cấp quyền.

## 05 · Nguồn tham khảo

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
