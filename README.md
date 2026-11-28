<div align="center">
  <img src="report_assets/ptit_logo.png" alt="Logo PTIT" width="110" />
  <h1>Website Quản lý Hồ sơ Nhân sự &amp; Ứng viên (CV Management)</h1>
  <p><strong>Học viện Công nghệ Bưu chính Viễn thông (PTIT) &bull; Bài tập thực hành Lập trình Web (INT1434)</strong></p>
  <p><strong>Nhóm thực hiện: N10-N9 (Lớp D25TXCN09-B) &bull; GVHD: ThS. Phạm Quang Hiếu</strong></p>
</div>

---

## 1. Thành viên Nhóm N10-N9 & Phân công nhiệm vụ

| STT | Họ và tên | Mã sinh viên | Lớp | Vai trò | Nhiệm vụ chi tiết |
| :-: | :--- | :---: | :---: | :---: | :--- |
| 1 | **Trịnh Quốc Trung** | `B25DTCN263` | `D25TXCN09-B` | Nhóm trưởng | Thiết kế CSDL `cv_management_db` (ERD, `database.sql`), xây dựng Back-end PHP (`config/db.php`, JSON API, Dashboard), tổng hợp báo cáo. |
| 2 | **Tăng Thanh Tú** | `B25DTCN281` | `D25TXCN09-B` | Thành viên | Thiết kế giao diện Front-end chuẩn Responsive (`style.css`, `index.php`, `detail.php`), tìm kiếm tức thời theo kỹ năng bằng `Fetch API` (`main.js`). |
| 3 | **Nguyễn Đức Anh** | `B25DTCN220` | `D25TXCN09-B` | Thành viên | Xây dựng Đăng nhập/Đăng xuất (`Session/Cookie`, `Bcrypt`, `CSRF`), Form Thêm/Sửa & Upload ảnh (`form.php`), Validation phía Client (`validate.js`). |
| 4 | **Phạm Quốc Anh** | `B25DTCN222` | `D25TXCN09-B` | Thành viên | Xây dựng trang Quản lý bảng dữ liệu & Xóa hồ sơ (`manage.php`), chuẩn bị dữ liệu mẫu CV, kiểm thử toàn diện hệ thống & quay video demo. |

---

## 2. Chức năng nổi bật & Công nghệ sử dụng

- **Front-end:** HTML5, CSS3 (Flexbox, CSS Grid, Responsive Mobile/Tablet/Desktop), JavaScript ES6 (`Fetch API`, DOM Manipulation, `FileReader` Live Preview, Form Validation).
- **Back-end & CSDL:** PHP thuần + MySQL (`cv_management_db`, bảng mã `utf8mb4_unicode_ci`, quan hệ `1-N` giữa `users` và `candidates`).
- **Bảo mật:** `PreparedStatement` (chống SQL Injection), mật khẩu băm `Bcrypt` (`password_verify`), `Session` kết hợp `Cookie` ký số `HMAC-SHA256`, chống XSS (`htmlspecialchars`), `CSRF Token` và kiểm tra MIME thực tế (`getimagesize`) khi Upload ảnh đại diện (`<= 2MB`).

### Phân hệ Người dùng (User)
- Xem danh sách hồ sơ ứng viên dạng lưới 4 cột kèm ảnh đại diện, số năm kinh nghiệm, vị trí chuyên môn và thẻ kỹ năng.
- **Tìm kiếm tức thời theo kỹ năng** (`PHP`, `ReactJS`, `Python`, `SQL`, `Docker`...) bằng `Fetch API` không cần tải lại trang, lọc theo Vị trí / Khối phòng ban, sắp xếp theo kinh nghiệm và **Phân trang**.
- Xem **Trang Chi tiết CV 2 cột Flexbox** kèm gợi ý ứng viên cùng phòng ban.

### Phân hệ Quản trị HR (Admin)
- Đăng nhập bảo mật (`Session` & `Cookie`), **Dashboard thống kê** 4 chỉ số KPI và biểu đồ tỷ trọng hồ sơ theo phòng ban.
- Quản lý CRUD đầy đủ (**Thêm, Xem, Sửa, Xóa** có xác nhận JS + CSRF) và **Upload ảnh đại diện** có xem trước ảnh trực tiếp.

---

## 3. Hình ảnh Giao diện Thực tế & Sơ đồ CSDL

### Trang chủ Danh sách Ứng viên & Tìm kiếm theo Kỹ năng (`index.php`)
![Trang chủ CV Management](report_assets/screen_home.png)

### Trang Chi tiết Hồ sơ Ứng viên (`detail.php`)
![Chi tiết CV](report_assets/screen_detail.png)

### Bảng điều khiển Quản trị Nhân sự (`admin/dashboard.php`)
![Dashboard HR Admin](report_assets/screen_dashboard.png)

### Sơ đồ Thực thể Liên kết (`cv_management_db`)
![Sơ đồ ERD](report_assets/erd_diagram.png)

---

## 4. Hướng dẫn Cài đặt & Chạy chương trình

### Cách 1: Chạy chuẩn PHP + MySQL trên XAMPP / Laragon
1. Sao chép thư mục `student-profile-app/` vào `C:\xampp\htdocs\student-profile-app` (hoặc `C:\laragon\www\student-profile-app`).
2. Khởi động **Apache** và **MySQL**, mở `http://localhost/phpmyadmin` và **Import** tệp `student-profile-app/database.sql`.
3. Truy cập trình duyệt:
   - **Trang Người dùng:** `http://localhost/student-profile-app/`
   - **Trang Quản trị HR:** `http://localhost/student-profile-app/admin/login.php`

### Cách 2: Chạy xem thử nhanh bằng Python (không cần cài XAMPP)
```powershell
python chay_demo_nhanh.py
```
Sau đó mở `http://localhost:8080/` (Trang Admin: `http://localhost:8080/admin/login.php`).

### Tài khoản Quản trị mặc định
| Vai trò | Tên đăng nhập (`username`) | Mật khẩu (`password`) |
| :--- | :---: | :---: |
| Quản trị viên HR chính | `admin` | `admin123` |
| Chuyên viên Tuyển dụng | `hr_ptit` | `123456` |

---

## 5. Tài liệu Báo cáo
- **Báo cáo PDF (nộp LMS):** `Nhóm N10-9-LTW.pdf`
- **Báo cáo Word gốc:** `Nhóm N10-9-LTW.docx`
- **Báo cáo Markdown:** `Bao_Cao_Nhom_LTW.md`
