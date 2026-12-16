# NemesIIS – PhuongIT

Dự án phòng thủ IIS/ASP.NET. IOC cần xác minh nguồn, kiểm tra whitelist và phê duyệt trước PROD. Không tự động thay đổi firewall. Xem nguồn trong README.md.

## Tài liệu cập nhật 16/12/2026
- [Mô tả lỗ hổng](docs/vulnerabilities.md)
- [Triệu chứng và phát hiện](docs/symptoms-and-detection.md)
- [Danh sách KB](patches/windows-update-matrix.md)
- [Quy trình vá lỗi](docs/patch-runbook.md)
- [Thống kê ảnh hưởng](reports/2026-12-16-impact.md)

## Cập nhật đầy đủ ngày 16/12/2026
- **[293 địa chỉ IP ứng viên phục vụ Threat Hunting](ioc/ip-blocklist-full-review.txt)** — KHÔNG tự động chặn trên FortiGate PROD.
- [Master IOC CSV (347 bản ghi (338 lượt ghi nhận IP, 5 domain, 4 hash)](ioc/master-ioc.csv) và [lưu ý kiểm chứng IOC](ioc/FULL-IP-README.md).
- [Tổng quan kỹ thuật, dấu hiệu, cách xử lý](docs/technical-overview.md) tham khảo [nemesiis.org](https://nemesiis.org/).
- [Bộ công cụ OffSeq (MIT) có ghi nhận tác giả, hướng dẫn chạy](docs/offseq-toolkit.md): PowerShell, Python, KQL/SPL.
- [Danh sách KB và link tải từ Microsoft Update Catalog](patches/windows-update-matrix.md): .NET Framework (08/12), Windows OOB (10/12), Hotpatch.

**An toàn vận hành:** IP ghi nhận không đồng nghĩa IP độc hại vĩnh viễn. Trước khi đưa vào FortiGate 200F / Viettel vFirewall phải xác minh, đối chiếu whitelist, lấy phê duyệt thay đổi, thử UAT và có rollback. Kịch bản bị xâm nhập phải xử lý forensic và persistence, không chỉ vá lỗi.
