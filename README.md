# DLC BUILDER

Cloud builder cho `Omni16/DLC`.

Mọi build `debug` và `release` dùng cùng policy bảo vệ:

- checkout detached revision và ghi full commit SHA;
- build native core cho `arm64-v8a` và `armeabi-v7a`;
- stack protector, FORTIFY, hidden visibility, LTO, RELRO, immediate binding, non-executable stack và symbol stripping;
- R8 optimize/obfuscate cùng resource shrinking;
- ký ECDSA P-521 bằng signing identity trong GitHub Actions Secrets;
- xác minh APK và certificate bằng `apksigner`;
- xuất `SHA256SUMS`, `signature.txt`, `provenance.json`.

`debug` ở đây là tên Android variant để tương thích công cụ; APK cloud không debuggable và không dùng debug key. Local unit-test/compile tasks không cần private signing key, nhưng mọi task đóng gói APK/AAB đều bắt buộc signing configuration.

## Secrets bắt buộc

- `PRIVATE_REPO_KEY`: deploy key read-only của repository DLC.
- `DLC_KEYS_REPO_KEY`: deploy key read-only riêng của repository DLC_Keys.
- `DLC_KEYSTORE_BASE64`: keystore release dạng base64.
- `DLC_STORE_PASSWORD`
- `DLC_KEY_ALIAS`
- `DLC_KEY_PASSWORD`
- `DLC_CERT_SHA256`: fingerprint certificate mong đợi.

`TELEGRAM_BOT_TOKEN` và `TELEGRAM_CHAT_ID` là tùy chọn. Khi được cấu hình, workflow gửi liên kết artifact và lượt chạy sau khi build thành công.

R8/strip/hardening làm tăng chi phí phân tích nhưng không thể làm code phía client bí mật tuyệt đối. Pipeline không tuyên bố mã hóa DEX/APK khi không có encrypted runtime loader.
