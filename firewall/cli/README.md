# NemesIIS · Copy CLI theo hãng

Mở file bên dưới → Copy raw file → dán đúng console ở cột giữa. Mỗi file chứa trọn [danh sách full review](../../ioc/ip-blocklist-full-review.txt), không cần tải IP riêng. [Snapshot](snapshot.txt) ghi tên nhóm, số IP và SHA-256 nguồn chuẩn hóa LF.

**Chỉ dùng trong UAT hoặc phạm vi cách ly.** Các lệnh thực sự ghi cấu hình khi chạy. Danh sách chưa được duyệt, có thể chứa IP cloud dùng chung, IP đổi chủ hoặc hết hiệu lực. Không có whitelist hay tự hết hạn ở chế độ này. Không gắn cả nhóm vào rule chặn PROD. Dùng [quy trình duyệt riêng](../README.md) cho enforcement.

**Riêng FortiGate** dùng `OBJ-NEM-<IPv4>` và nhóm cố định `OBJ-G-NEM` thay cho tên trong snapshot. Kiểm tra các tên này trong VDOM đích trước khi chạy. `set member` thay thế danh sách hiện tại rồi `append member` thêm từng IP còn lại. Nếu nhóm đang được policy sử dụng, thay đổi có thể tác động ngay đến lưu lượng. File không xóa các object cũ hoặc nhóm `NEM_3580ee522f`.

Trước khi dán, sao lưu, kiểm tra đúng ngữ cảnh và xác nhận toàn bộ tên bắt đầu bằng mã trong snapshot còn trống. Nếu trùng, dừng. Không dán lần hai. Bật delay khi gửi nhiều dòng qua SSH, kiểm tra từng lỗi và đếm thành viên trước khi lưu. Chưa UAT trên thiết bị thật.

| File | Dán ở đâu | Tác động |
|---|---|---|
| [FortiGate](fortigate.txt) | FortiOS CLI trong VDOM đích, ngoài config | Ghi ngay các host /32 và address group. Cuối file có lệnh show. Không tạo policy. |
| [Check Point](checkpoint.sh) | Bash Expert trên Security Management Server single-domain, có quyền đăng nhập local root | Tạo session riêng, nhóm và host, publish khi thành công. Lỗi trước publish sẽ thử discard. Không Install Policy. |
| [Cisco ASA](cisco-asa.txt) | Privileged EXEC, đúng context | Ghi object-group vào running config, không tạo ACL hoặc write memory. |
| [WatchGuard](watchguard.txt) | Fireware CLI, Policy mode | Thêm host-ip vào alias. Kiểm tra đủ thành viên trước khi Apply. |
| [Palo Alto](paloalto.txt) | PAN-OS operational CLI, đúng vsys, bật `set cli scripting-mode on` trước khi dán | Tạo address và static group trong candidate config, không commit. Thoát config rồi tắt scripting-mode. |
| [MikroTik](mikrotik.rsc) | RouterOS terminal | Thêm address-list ngay, in số lượng, không thêm filter. |
| [Sophos](sophos.sh) | Bash trên máy quản trị có Python 3 và TTY | Nhập tên máy kèm cổng quản trị, user và mật khẩu khi được hỏi. XML API tạo các IPList tối đa 50 IP mỗi nhóm. Lỗi giữa chừng có thể đã tạo một số nhóm. |
| [Cisco FMC](cisco-fmc.sh) | Bash trên máy quản trị có Python 3 và TTY | REST API tạo NetworkGroup trong domain mặc định sau khi xác nhận UUID. Không deploy. |
| [Windows](windows.ps1) | PowerShell Administrator | Tạo rule inbound Block **disabled**. |
| [Linux](linux.sh) | Shell root có nftables | Tạo table riêng và set hosts, không hook. |
| [pfSense / OPNsense](pf.sh) | Shell root có pfctl | Bảng PF runtime tạm thời, có thể mất sau reload. Không tạo alias GUI. |

Hai script API cần bật API, cho phép máy quản trị và chứng thư HTTPS được máy đó tin cậy. Không lưu mật khẩu trong file. Với Check Point, kiểm tra session và trạng thái publish nếu mất kết nối. Hạn mức object, độ dài dòng và cú pháp khác nhau theo firmware.

**Rollback** — kiểm tra tham chiếu trước. Hoàn tác riêng phần candidate còn pending hoặc xóa đúng nhóm vừa tạo rồi mới xóa các host do lần chạy này tạo. Trên Check Point publish phần hoàn tác. Với Windows xóa rule theo Name, Linux xóa table riêng, PF xóa bảng tạm, Sophos xóa từng IPList đã tạo. Không xóa đối tượng dùng chung.

**Tạo lại từ thư mục gốc** — chạy `python3 generators/full_cli.py` sau khi cập nhật nguồn. Kiểm tra diff và snapshot trước khi commit. Script chỉ ghi file cục bộ. Ngoại trừ FortiGate, mỗi bộ IP mới có tên riêng, không tự đồng bộ hoặc xóa nhóm cũ.
