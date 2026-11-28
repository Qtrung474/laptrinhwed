-- =====================================================================
-- BÀI TẬP THỰC HÀNH LẬP TRÌNH WEB (INT1434) - HỌC VIỆN CÔNG NGHỆ BƯU CHÍNH VIỄN THÔNG
-- Nhóm thực hiện: N10-N9 (Lớp D25TXCN09-B)
-- Đề tài: Website Hồ sơ Nhân sự (CV Management)
-- Hệ quản trị CSDL: MySQL / MariaDB
-- =====================================================================

CREATE DATABASE IF NOT EXISTS `cv_management_db`
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE `cv_management_db`;

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

DROP TABLE IF EXISTS `candidates`;
DROP TABLE IF EXISTS `users`;

-- ---------------------------------------------------------------------
-- Bảng 1: users (Quản trị viên Nhân sự / HR Admin)
-- Tài khoản mặc định (Mật khẩu đã mã hóa Bcrypt bằng password_hash):
--   1. Tài khoản: admin    | Mật khẩu: admin123
--   2. Tài khoản: hr_ptit  | Mật khẩu: 123456
-- ---------------------------------------------------------------------
CREATE TABLE `users` (
    `id` INT AUTO_INCREMENT PRIMARY KEY COMMENT 'ID tự tăng',
    `username` VARCHAR(50) NOT NULL UNIQUE COMMENT 'Tên đăng nhập',
    `password` VARCHAR(255) NOT NULL COMMENT 'Mật khẩu đã băm (Bcrypt)',
    `fullname` VARCHAR(100) NOT NULL DEFAULT 'Quản trị viên HR' COMMENT 'Họ tên người quản trị',
    `role` VARCHAR(20) NOT NULL DEFAULT 'admin' COMMENT 'Quyền hạn (admin)',
    `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT 'Ngày tạo tài khoản'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ---------------------------------------------------------------------
-- Bảng 2: candidates (Hồ sơ Nhân sự / Ứng viên - CV Profile)
-- Quan hệ 1 - N: Một Quản trị viên HR (users.id) quản lý nhiều Hồ sơ Ứng viên
-- ---------------------------------------------------------------------
CREATE TABLE `candidates` (
    `id` INT AUTO_INCREMENT PRIMARY KEY COMMENT 'ID tự tăng',
    `candidate_code` VARCHAR(20) NOT NULL UNIQUE COMMENT 'Mã hồ sơ ứng viên (VD: CV2026-001)',
    `fullname` VARCHAR(100) NOT NULL COMMENT 'Họ và tên ứng viên',
    `gender` ENUM('Nam', 'Nữ', 'Khác') NOT NULL DEFAULT 'Nam' COMMENT 'Giới tính',
    `dob` DATE DEFAULT NULL COMMENT 'Ngày sinh',
    `position` VARCHAR(100) NOT NULL COMMENT 'Vị trí chuyên môn / Chức danh',
    `department` VARCHAR(100) NOT NULL DEFAULT 'Phát triển Phần mềm' COMMENT 'Khối / Phòng ban chuyên môn',
    `exp_years` DECIMAL(3,1) NOT NULL DEFAULT 2.0 COMMENT 'Số năm kinh nghiệm làm việc',
    `level_name` VARCHAR(50) NOT NULL DEFAULT 'Junior' COMMENT 'Cấp độ (Fresher, Junior, Mid-level, Senior)',
    `education` VARCHAR(150) DEFAULT 'Kỹ sư CNTT - Học viện Công nghệ Bưu chính Viễn thông (PTIT)' COMMENT 'Trình độ học vấn',
    `email` VARCHAR(100) NOT NULL COMMENT 'Địa chỉ Email liên hệ',
    `phone` VARCHAR(15) DEFAULT NULL COMMENT 'Số điện thoại',
    `address` VARCHAR(255) DEFAULT NULL COMMENT 'Địa chỉ làm việc',
    `avatar` VARCHAR(255) NOT NULL DEFAULT 'default-avatar.png' COMMENT 'Đường dẫn ảnh đại diện',
    `skills` VARCHAR(255) NOT NULL COMMENT 'Danh sách kỹ năng chuyên môn (phân tách bởi dấu phẩy)',
    `experience_detail` TEXT DEFAULT NULL COMMENT 'Kinh nghiệm làm việc & Dự án tiêu biểu',
    `bio` TEXT DEFAULT NULL COMMENT 'Tóm tắt hồ sơ năng lực & Mục tiêu nghề nghiệp',
    `facebook_url` VARCHAR(255) DEFAULT NULL COMMENT 'Liên kết LinkedIn / Facebook',
    `github_url` VARCHAR(255) DEFAULT NULL COMMENT 'Liên kết GitHub Portfolio',
    `created_by` INT DEFAULT NULL COMMENT 'Khóa ngoại trỏ tới HR Admin tạo hồ sơ',
    `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT 'Thời điểm tạo hồ sơ',
    `updated_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT 'Thời điểm cập nhật',
    INDEX `idx_position` (`position`),
    INDEX `idx_skills` (`skills`),
    INDEX `idx_fullname` (`fullname`),
    CONSTRAINT `fk_candidates_users`
        FOREIGN KEY (`created_by`) REFERENCES `users`(`id`)
        ON DELETE SET NULL ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

SET FOREIGN_KEY_CHECKS = 1;

-- ---------------------------------------------------------------------
-- Dữ liệu mẫu bảng users
-- ---------------------------------------------------------------------
INSERT INTO `users` (`id`, `username`, `password`, `fullname`, `role`) VALUES
(1, 'admin', '$2y$10$NveQJX1mFep9W6t4ZZjKweh6JH5JyMYoQSLXv4SOrt9mCux3hqo8G', 'Trịnh Quốc Trung (HR Admin)', 'admin'),
(2, 'hr_ptit', '$2y$10$dhFomKOa2gKbyyEPskQbTuKF34OdYaIiosXXI26gsEEm1BuOXGXHW', 'Chuyên viên Tuyển dụng PTIT', 'admin');

-- ---------------------------------------------------------------------
-- Dữ liệu mẫu bảng candidates (10 hồ sơ nhân sự / ứng viên CNTT tiêu biểu)
-- ---------------------------------------------------------------------
INSERT INTO `candidates` (
    `candidate_code`, `fullname`, `gender`, `dob`, `position`, `department`,
    `exp_years`, `level_name`, `education`, `email`, `phone`, `address`,
    `avatar`, `skills`, `experience_detail`, `bio`, `facebook_url`, `github_url`, `created_by`
) VALUES
(
    'CV2026-001', 'Trịnh Quốc Trung', 'Nam', '2006-04-20', 'Full-stack Web Developer', 'Phát triển Phần mềm',
    3.5, 'Mid-level', 'Kỹ sư CNTT - Học viện Công nghệ Bưu chính Viễn thông (PTIT)',
    'trungtq.b25dtcn263@stu.ptit.edu.vn', '0912345263', 'Cầu Giấy, Hà Nội', 'sv1.png',
    'PHP, MySQL, Laravel, JavaScript, ReactJS, Docker',
    'Chủ trì phát triển hệ thống Quản lý Hồ sơ Nhân sự trực tuyến; Tối ưu truy vấn MySQL giảm 45% thời gian phản hồi API.',
    'Lập trình viên Full-stack có tư duy kiến trúc hệ thống vững chắc, thành thạo thiết kế CSDL quan hệ và phát triển RESTful API bảo mật cao.',
    'https://facebook.com/trinhquoctrung.ptit', 'https://github.com/quoctrung-ptit', 1
),
(
    'CV2026-002', 'Tăng Thanh Tú', 'Nam', '2007-10-18', 'Front-end & UI/UX Engineer', 'Phát triển Phần mềm',
    2.5, 'Junior', 'Kỹ sư CNTT - Học viện Công nghệ Bưu chính Viễn thông (PTIT)',
    'tutt.b25dtcn281@stu.ptit.edu.vn', '0987654281', 'Đống Đa, Hà Nội', 'sv3.png',
    'HTML5, CSS3, JavaScript ES6, ReactJS, TailwindCSS, Figma',
    'Thiết kế Design System và xây dựng giao diện Responsive cho hơn 15 dự án Web doanh nghiệp và cổng thông tin nhân sự.',
    'Kỹ sư Front-end đam mê tối ưu trải nghiệm người dùng (UI/UX), chuyên sâu về CSS Grid/Flexbox và tương tác bất đồng bộ Fetch API.',
    'https://facebook.com/tangthanhtu.ptit', 'https://github.com/thanhtu-ui', 1
),
(
    'CV2026-003', 'Nguyễn Đức Anh', 'Nam', '2007-04-17', 'Back-end & Security Engineer', 'An toàn Thông tin',
    2.5, 'Junior', 'Kỹ sư CNTT - Học viện Công nghệ Bưu chính Viễn thông (PTIT)',
    'anhnd.b25dtcn220@stu.ptit.edu.vn', '0903456220', 'Hà Đông, Hà Nội', 'sv5.png',
    'PHP, Node.js, MySQL, OWASP Security, Linux, Git',
    'Xây dựng module xác thực người dùng (Session/Cookie, Bcrypt, CSRF) và kiểm thử bảo mật chống SQL Injection/XSS.',
    'Kỹ sư Back-end chú trọng hiệu năng và an toàn dữ liệu, có kinh nghiệm bảo vệ hệ thống Web và kiểm thử tự động.',
    'https://facebook.com/nguyenducanh.ptit', 'https://github.com/ducanh-sec', 1
),
(
    'CV2026-004', 'Phạm Quốc Anh', 'Nam', '2007-07-15', 'QA & DevOps Engineer', 'Đảm bảo Chất lượng',
    2.0, 'Junior', 'Kỹ sư CNTT - Học viện Công nghệ Bưu chính Viễn thông (PTIT)',
    'anhpq.b25dtcn222@stu.ptit.edu.vn', '0915678222', 'Cầu Giấy, Hà Nội', 'sv11.png',
    'PHP, MySQL, Selenium, Postman, Docker, Git',
    'Xây dựng kịch bản kiểm thử toàn diện CRUD/Search/Upload ảnh cho cổng hồ sơ nhân sự và triển khai môi trường chạy ổn định.',
    'Kỹ sư kiểm thử & vận hành hệ thống tỉ mỉ, có thế mạnh về kiểm thử tự động, tối ưu quy trình quản lý dữ liệu và trải nghiệm người dùng.',
    'https://facebook.com/phamquocanh.ptit', 'https://github.com/quocanh-ptit', 1
),
(
    'CV2026-005', 'Phạm Thu Hà', 'Nữ', '2004-01-19', 'AI & Data Engineer', 'Trí tuệ Nhân tạo & Dữ liệu',
    4.0, 'Senior', 'Thạc sĩ Khoa học Máy tính - PTIT',
    'hapt.data@ptit-tech.vn', '0978123404', 'Thanh Xuân, Hà Nội', 'sv4.png',
    'Python, Machine Learning, SQL, TensorFlow, PowerBI',
    'Xây dựng mô hình gợi ý ứng viên tự động dựa trên phân tích hồ sơ CV và từ khóa kỹ năng chuyên môn.',
    'Chuyên gia Kỹ thuật Dữ liệu & AI với 4 năm kinh nghiệm triển khai các bài toán xử lý ngôn ngữ tự nhiên và phân tích dữ liệu nhân sự.',
    'https://facebook.com/thuha.ai', 'https://github.com/hapt-ai', 1
),
(
    'CV2026-006', 'Trần Khánh Linh', 'Nữ', '2005-07-22', 'Product Designer (UI/UX)', 'Thiết kế Sản phẩm',
    2.0, 'Junior', 'Cử nhân Công nghệ Đa phương tiện - PTIT',
    'linhtk.design@ptit-tech.vn', '0934567805', 'Ba Đình, Hà Nội', 'sv2.png',
    'Figma, UI/UX Research, Prototyping, HTML5, CSS3',
    'Thiết kế giao diện cổng tuyển dụng và hệ thống đánh giá năng lực nhân sự đạt giải thưởng sáng tạo trẻ.',
    'Nhà thiết kế sản phẩm số có khả năng kết hợp nghiên cứu hành vi người dùng với kỹ năng hiện thực hóa giao diện HTML/CSS.',
    'https://facebook.com/khanhlinh.ux', 'https://github.com/linhtk-ux', 1
),
(
    'CV2026-007', 'Đỗ Ngọc Mai', 'Nữ', '2004-09-12', 'IT Business Analyst (BA)', 'Phân tích Nghiệp vụ',
    3.0, 'Mid-level', 'Kỹ sư Hệ thống Thông tin - PTIT',
    'maidn.ba@ptit-tech.vn', '0965432106', 'Cầu Giấy, Hà Nội', 'sv6.png',
    'Business Analysis, SQL, UML, BPMN, Jira, Agile/Scrum',
    'Phân tích yêu cầu nghiệp vụ và thiết kế CSDL cho 8 hệ thống ERP và Quản trị Nguồn nhân lực (HRM).',
    'Business Analyst có thế mạnh chuẩn hóa quy trình nghiệp vụ, viết tài liệu SRS/PRD chi tiết và kết nối hiệu quả giữa khách hàng với đội ngũ kỹ thuật.',
    'https://facebook.com/ngocmai.ba', 'https://github.com/maidn-ba', 1
),
(
    'CV2026-008', 'Hoàng Gia Bảo', 'Nam', '2003-04-04', 'DevOps & Cloud Architect', 'Hạ tầng & Đám mây',
    4.5, 'Senior', 'Kỹ sư Công nghệ Thông tin - PTIT',
    'baohg.devops@ptit-tech.vn', '0945678907', 'Nam Từ Liêm, Hà Nội', 'sv7.png',
    'Docker, Kubernetes, AWS, CI/CD, Linux, Nginx, MySQL',
    'Vận hành hạ tầng Cloud phục vụ hơn 500.000 người dùng; Tự động hóa quy trình CI/CD rút ngắn 70% thời gian triển khai.',
    'Kỹ sư DevOps dày dạn kinh nghiệm về kiến trúc Microservices, tự động hóa hạ tầng và đảm bảo độ sẵn sàng cao (99.9%).',
    'https://facebook.com/giabao.cloud', 'https://github.com/baohg-devops', 2
),
(
    'CV2026-009', 'Bùi Phương Thảo', 'Nữ', '2005-12-25', 'QA / Automation Tester', 'Đảm bảo Chất lượng',
    2.0, 'Junior', 'Kỹ sư Phần mềm - PTIT',
    'thaobp.qa@ptit-tech.vn', '0923456708', 'Hà Đông, Hà Nội', 'sv8.png',
    'Selenium, Playwright, Postman, SQL, Python, Test Plan',
    'Xây dựng bộ kịch bản kiểm thử tự động cho các hệ thống Web thương mại điện tử và cổng quản trị nhân sự.',
    'Chuyên viên Kiểm thử Phần mềm tỉ mỉ, nắm vững quy trình kiểm thử hộp đen/hộp trắng và tự động hóa kiểm thử giao diện Web.',
    'https://facebook.com/phuongthao.qa', 'https://github.com/thaobp-qa', 2
),
(
    'CV2026-010', 'Đặng Quốc Huy', 'Nam', '2004-08-17', 'Java Backend Developer', 'Phát triển Phần mềm',
    3.0, 'Mid-level', 'Kỹ sư Công nghệ Thông tin - PTIT',
    'huydq.java@ptit-tech.vn', '0918765409', 'Hoàng Mai, Hà Nội', 'sv9.png',
    'Java, Spring Boot, MySQL, Redis, Microservices, Git',
    'Phát triển hệ thống thanh toán và quản lý hồ sơ khách hàng cho các ngân hàng số tại Việt Nam.',
    'Lập trình viên Back-end chuyên sâu hệ sinh thái Java/Spring và tối ưu hóa giao dịch cơ sở dữ liệu quy mô lớn.',
    'https://facebook.com/quochuy.java', 'https://github.com/huydq-java', 1
),
(
    'CV2026-011', 'Ngô Thanh Tâm', 'Nữ', '2005-02-14', 'Data Analyst / BI Developer', 'Trí tuệ Nhân tạo & Dữ liệu',
    1.5, 'Fresher', 'Kỹ sư Khoa học Dữ liệu - PTIT',
    'tamnt.bi@ptit-tech.vn', '0971234510', 'Tây Hồ, Hà Nội', 'sv10.png',
    'SQL, Python, Pandas, Chart.js, Tableau, Excel VBA',
    'Xây dựng hệ thống Dashboard báo cáo biến động nhân sự và đánh giá hiệu suất tuyển dụng theo thời gian thực.',
    'Chuyên viên Phân tích Dữ liệu trẻ giàu nhiệt huyết, có khả năng biến dữ liệu thô thành các biểu đồ trực quan hỗ trợ ra quyết định.',
    'https://facebook.com/thanhtam.bi', 'https://github.com/tamnt-bi', 1
);
