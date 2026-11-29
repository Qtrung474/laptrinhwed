# Website Quản lý Hồ sơ Nhân sự & Ứng viên (CV Management) - Nhóm N10-N9

Ứng dụng Web động quản lý và tra cứu hồ sơ năng lực ứng viên CNTT (CV Management), phát triển phục vụ Bài tập thực hành môn **Lập trình Web (INT1434)** — Học viện Công nghệ Bưu chính Viễn thông (PTIT).

## Thành viên Nhóm N10-N9 (Lớp D25TXCN09-B)
1. **Trịnh Quốc Trung** — Mã SV: `B25DTCN263` *(Nhóm trưởng)*
2. **Tăng Thanh Tú** — Mã SV: `B25DTCN281` *(Thành viên)*
3. **Nguyễn Đức Anh** — Mã SV: `B25DTCN220` *(Thành viên)*
4. **Phạm Quốc Anh** — Mã SV: `B25DTCN222` *(Thành viên)*

- **Giảng viên hướng dẫn:** ThS. Phạm Quang Hiếu

---

## Hướng dẫn cài đặt trên XAMPP / Laragon

1. Sao chép thư mục `student-profile-app` vào `C:\xampp\htdocs\student-profile-app` (hoặc `C:\laragon\www\`).
2. Khởi động **Apache** và **MySQL**, mở `http://localhost/phpmyadmin` và **Import** tệp `database.sql` (tự động tạo CSDL `cv_management_db`, bảng `users`, bảng `candidates` và 100 hồ sơ ứng viên mẫu).
3. Truy cập:
   - **Trang người dùng (Tra cứu CV & Tìm kiếm theo kỹ năng):** `http://localhost/student-profile-app/`
   - **Trang quản trị HR Admin:** `http://localhost/student-profile-app/admin/login.php`
   - **Tài khoản Admin mặc định:** `admin` / `admin123` (hoặc `hr_ptit` / `123456`).
