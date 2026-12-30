# Danh mục tệp tải phần mềm HHM_Quantrac

* **Thư mục lưu trữ:** `Drive của tôi > HHM_Quantrac`
* **Đường dẫn thư mục:** https://drive.google.com/drive/u/0/folders/1rCZGpPder3NtbwXGqBpl3NckaBQfJJMh
* **Cập nhật lần cuối:** 30/12/2026 (07:03)

## Bảng tổng hợp tệp tải xuống

| Tên tệp | Định dạng | Dung lượng | Ngày cập nhật | Mô tả & Đối tượng sử dụng | Link xem trước (Google Drive) | Link tải trực tiếp |
| --- | --- | --- | --- | --- | --- | --- |
| `HN_ABC_NUOBN.rar` | RAR | 6.1 MB | 30/12/2026 04:38 | Dữ liệu mẫu các trạm quan trắc nước (tình huống Bình thường, Hiệu chuẩn, Sự cố) dùng để test phần mềm. | https://drive.google.com/file/d/1J-d_s0xorFim2RL_AcZ4-q5wBcGilpAZ/view?usp=drive_link | https://drive.google.com/uc?export=download&id=1J-d_s0xorFim2RL_AcZ4-q5wBcGilpAZ |
| `Release_KhachHang_QuanTrac_HHM_V3_5_78.zip` | ZIP | 89.1 MB | 30/12/2026 03:42 | Bộ cài khách hàng QuanTrac_HHM phiên bản V3.5.78 (bản ổn định cũ hơn, dùng cho trạm cần tương thích). | https://drive.google.com/file/d/1RXQre54Y9kYekaRsSQpS3AJjUne0Njyc/view?usp=drive_link | https://drive.google.com/uc?export=download&id=1RXQre54Y9kYekaRsSQpS3AJjUne0Njyc |
| `Release_KhachHang_QuanTrac_HHM_V3_5_79.zip` | ZIP | 89.2 MB | 30/12/2026 03:46 | Bộ cài khách hàng QuanTrac_HHM V3.5.79 (tích hợp HHM_FTP_Puller v5 tải 1 chiều 2 luồng, chặn tệp rỗng). | https://drive.google.com/file/d/10xTfNToCH2ptHt3vxUfRqJHn00PH2ODG/view?usp=drive_link | https://drive.google.com/uc?export=download&id=10xTfNToCH2ptHt3vxUfRqJHn00PH2ODG |
| `Release_KhachHang_QuanTrac_HHM_V4_0_0.zip` | ZIP | 92.8 MB | 30/12/2026 03:53 | Bộ cài khách hàng QuanTrac_HHM V4.0.0 (V4_AI - khuyên dùng): phát hiện bất thường bằng AI, cảnh báo đa kênh, PWA đa thiết bị. | https://drive.google.com/file/d/1PZQNzjUYBTxPGdRZZ4T0OCTpFigbV0PV/view?usp=drive_link | https://drive.google.com/uc?export=download&id=1PZQNzjUYBTxPGdRZZ4T0OCTpFigbV0PV |
| `Release_TramTuXa_HHM_Station_Agent_V4_0_0.zip` | ZIP | 57.3 MB | 30/12/2026 03:54 | Bộ cài Agent cho trạm từ xa phiên bản V4.0.0 (dùng để thu thập và đẩy dữ liệu từ trạm về máy chủ trung tâm). | https://drive.google.com/file/d/1zcSjugTDzasfOmOM1Mh_1smIB7ahRrXU/view?usp=drive_link | https://drive.google.com/uc?export=download&id=1zcSjugTDzasfOmOM1Mh_1smIB7ahRrXU |

## Hướng dẫn chọn tệp nhanh cho khách hàng

* **Khách hàng cài mới / dùng thử:** Tải `Release_KhachHang_QuanTrac_HHM_V4_0_0.zip` (kèm `HN_ABC_NUOBN.rar` nếu chưa có dữ liệu datalogger thật để chạy thử).
* **Khách hàng đang dùng nhánh V3.5:** Tải `Release_KhachHang_QuanTrac_HHM_V3_5_79.zip` để cập nhật tính năng FTP mới nhất.
* **Trạm quan trắc đặt từ xa:** Cài thêm `Release_TramTuXa_HHM_Station_Agent_V4_0_0.zip` tại máy trạm.


# HHM — HƯỚNG DẪN CÀI ĐẶT, VẬN HÀNH & XUẤT BẢN PHẦN MỀM QUẢN LÝ DỮ LIỆU QUAN TRẮC MÔI TRƯỜNG
**Chuẩn kỹ thuật:** Thông tư 10/2021/TT-BTNMT • **Thương hiệu:** HHM  
**Nền tảng hỗ trợ:** PC (Windows / Linux / macOS), Web / PWA, Cloud / NAS Synology, Google Drive, OneDrive, FTP & Mobile (Android / iOS)  
**Email đăng ký & quản trị mặc định:** `duyhungbn.xyz@gmail.com`

---

## 1. Tổng quan Hệ thống & Toàn bộ Tính năng Vận hành

Phần mềm quản lý dữ liệu quan trắc môi trường tự động **HHM** tiếp nhận tệp văn bản (`.txt`) xuất từ Datalogger (định kỳ 5 phút/lần), tự động bóc tách tên trạm, thời gian nhận dữ liệu, thông số đo, giá trị đo, đơn vị, trạng thái thiết bị (`00` Tốt, `01` Hiệu chuẩn, `02` Lỗi thiết bị) và tự động mở rộng khi khách hàng thêm thông số mới.

### Các nhóm chức năng cốt lõi
* **Đa nguồn dữ liệu & tự động mở rộng thông số:** Đọc từ thư mục PC/NAS, thư mục đồng bộ Google Drive/OneDrive, tải tệp trực tiếp hoặc đồng bộ FTP; tự động nhận diện thông số mới mà không cần sửa mã nguồn.
* **Ngưỡng xả thải riêng từng trạm & tỷ lệ truyền nhận TT 10/2021:** Cấu hình giới hạn dưới/trên, ngưỡng cảnh báo sớm, ngưỡng đột biến lưu lượng xả; tính tổng lưu lượng lũy kế ($Q_i \times \frac{5}{60}$ giờ) và tỷ lệ truyền nhận đủ tệp (chuẩn 288 tệp/ngày).
* **Nút Dừng (Bảo trì) & Nút Play (Administrator):** Bấm **Dừng** khi bảo trì phần mềm hoặc máy chủ lưu trữ (tạm ngưng thu thập dữ liệu và cảnh báo); nhập mã PIN Administrator và bấm **Play** để hệ thống tiếp tục thu thập dữ liệu còn lại và dữ liệu mới.
* **Lịch hiệu chuẩn / kiểm định / dung dịch chuẩn / bảo trì / lỗi phát sinh:** Quản lý lịch hiệu chuẩn, kiểm định, kiểm tra định kỳ với dung dịch chuẩn, thay thế bảo trì thiết bị, lỗi phát sinh trong SQLite (`quantrac_history.db`) và tích hợp trực tiếp vào báo cáo tổng hợp.
* **Cảnh báo tức thời & báo cáo tổng hợp 07:00 sáng qua Telegram / Zalo:** Gửi cảnh báo khi vượt ngưỡng, tiệm cận ngưỡng, đột biến lưu lượng hoặc đứng số cảm biến (chống gửi lặp qua khóa sự kiện trong SQLite); tự động gửi báo cáo tổng hợp 24h lúc 07:00 sáng hàng ngày.
* **Đa ngôn ngữ (8 ngôn ngữ):** Tiếng Việt, English, 中文, 日本語, 한국어, Русский, Deutsch, Français.
* **Nhận diện thương hiệu HHM & icon riêng từng trạm:** Bảng màu `#003E8A` (Navy), `#00A3FF` (Blue), `#2EAD1C` (Green), `#7ED321` (Lime), `#E6F7FF` (Pale blue), font `Segoe UI` / `Inter` / `Roboto`, hỗ trợ chọn icon HHM hoặc tải lên icon riêng của từng trạm.
* **Bản quyền 5 dãy số, xác thực Google Drive, Gmail SMTP & Phiếu Chứng Nhận:** Tự động sinh Mã thiết bị (5 dãy Device ID + mã bưu điện quốc gia theo ngôn ngữ/thời gian thực + `686899`), cấp Key 5 dãy số (`Demo (1 ngày)`, `1 Tháng`, `1 Năm`, `2 Năm`, `3 Năm`, `Vĩnh viễn`), xác thực qua Google Drive, gửi thông tin đăng ký/cấp Key qua Gmail SMTP về `duyhungbn.xyz@gmail.com` và xuất Phiếu Chứng Nhận Bản Quyền.

---

## 2. Cấu trúc Thư mục Gói Xuất bản (`HHM_EnvMonitor_Release_Pack`)

| Thư mục | Tên tệp chính | Chức năng & Môi trường chạy |
| :--- | :--- | :--- |
| `01_Core_Application/` | `env_monitor_enterprise.py`, `alert_service.py`, `launcher.py`, `requirements.txt` | Giao diện chính, dịch vụ quét ngầm 24/7, cảnh báo Telegram/Zalo & báo cáo 07:00 (PC, Web/PWA, Cloud/NAS) |
| `02_License_And_Certificate/` | `hhm_license_generator.py`, `hhm_cert_mailer.py`, `hhm_licenses_drive_sync.json` | Sinh Key 5 dãy số, đồng bộ Google Drive, gửi email Gmail SMTP & tạo Phiếu Chứng Nhận (PC / Web) |
| `03_Brand_Identity_HHM/` | `HHM_Windows.ico`, `HHM_App_Icon_1024.png`, `HHM_PWA_512.png`, `HHM_PWA_192.png`, `HHM_Apple_Touch_180.png`, `HHM_Favicon_*.png`, `HHM_Logo_Vector.svg`, `HHM_Titlebar.*` | Bộ nhận diện thương hiệu HHM cho Windows, Web/PWA, iOS/Android và thanh tiêu đề |
| `04_Deploy_Scripts_And_Docker/` | `Build_Release_HHM.bat`, `Package_HHM_Release.bat`, `Start_QuanTrac.bat`, `Install_AutoStart_Windows.bat`, `run_monitor.sh`, `Dockerfile`, `docker-compose.yml` | Đóng gói `.exe` (`--onedir`), đóng gói bộ xuất bản `.zip`, chạy 1-click, tự khởi động Windows/NAS & Docker 24/7 |
| `05_Data_Storage_And_Samples/` | `quantrac_history.db`, `station_configs.json`, `station_icons/`, `ftp_data/`, `samples/` | Cơ sở dữ liệu SQLite dài hạn, cấu hình trạm/PIN/SMTP/Telegram/Zalo, icon riêng từng trạm, thư mục FTP/Drive & dữ liệu mẫu |
| `06_Mobile_Android_iOS/` | `mobile_api_bridge.py`, `flutter_monitoring_client.dart` | Truy vấn dữ liệu mới nhất, dữ liệu lỗi, dữ liệu vượt, TB giờ/ngày & theo khoảng thời gian cho Android/iOS |
| `07_Documentation/` | `README.md`, `generate_readme_pdf.py`, `HHM_Huong_Dan_Cai_Dat_Xuat_Ban.html`, `HHM_Huong_Dan_Cai_Dat_Xuat_Ban.pdf` | Tài liệu hướng dẫn cài đặt, vận hành, bảo mật và xuất bản đầy đủ (Markdown, HTML & PDF) |

---

## 3. Hướng dẫn Cài đặt & Cấu hình Chi tiết khi Xuất bản Bàn giao

### Bước 1: Đặt thư mục & cài đặt thư viện
1. Giải nén gói xuất bản ra thư mục **ngoài thư mục đồng bộ OneDrive/Google Drive** khi build hoặc cài đặt trên PC (ví dụ `C:\HHM_QuanTrac`) để tránh lỗi khóa tệp.
2. Cài đặt thư viện cần thiết:
   ```bash
   pip install -r 01_Core_Application/requirements.txt