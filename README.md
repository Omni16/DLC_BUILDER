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
