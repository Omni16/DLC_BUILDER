# Credit:

### Project Founders & Core Contributors:
- **Zyomi16 / Zyimoka (Omni16)**: System Architecture, Military-Grade Cryptography & Security Vault, UI & Native Core Development.
- **Kanade1102**: Lead Collaborator & Core Contributor.

---

## DLC BUILDER

Automated Cloud Builder Pipelines for DLC (Download Core) Android Application.

### Tính năng
- **Chế độ Build**:
  - `release`: Tối ưu hóa toàn diện, làm rối code và rút gọn tài nguyên bằng **R8 ProGuard**, tự động ký số cấp quân sự **ECDSA P-521 + SHA-512** (APK Signature Scheme v2/v3).
  - `debug`: Biên dịch nhanh phục vụ kiểm thử và debug.
- **Dọn đĩa tự động**: Giải phóng từ 50 – 80GB ổ cứng ảo trên GitHub Actions runner trước khi biên dịch.
- **Bảo mật tuyệt đối**: Khóa bí mật và chứng chỉ ký được nạp tạm thời vào RAM từ GitHub Secrets và tự hủy ngay sau khi build xong.
- **Phát hành**: Xuất APK hoàn chỉnh qua Artifacts hoặc tự động tạo GitHub Release.

### Nhận log build trực tiếp qua Telegram

Trong **Settings → Secrets and variables → Actions** của `Omni16/DLC_BUILDER`, đặt `TELEGRAM_BOT_TOKEN` bằng token của bot Telegram dùng để chạy `/build`, và `TELEGRAM_CHAT_ID` bằng ID chat nhận log. Bot phải có quyền gửi file vào chat đó. Dùng chat tin cậy vì log có thể chứa thông tin về mã nguồn riêng tư.

`BUILD.yml` gửi file `.log` tích lũy mỗi 60 giây khi có dòng mới, rồi gửi file hoàn chỉnh khi Gradle kết thúc, kể cả khi build lỗi. File gồm stdout/stderr của Gradle cho cả `debug` và `release`; log setup và upload vẫn nằm trên GitHub Actions. Nếu thiếu secret hoặc Telegram từ chối file, build vẫn chạy và log vẫn xuất trên Actions.

Sau khi build và upload thành công, bot gửi link **Tải APK (ZIP)** của đúng lượt build. Cần đăng nhập GitHub để tải; link hết hạn khi artifact bị xóa hoặc hết thời hạn lưu.
