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
-- Dữ liệu mẫu bảng candidates (100 hồ sơ nhân sự / ứng viên CNTT tiêu biểu)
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
),
(
    'CV2026-012', 'Nguyễn Hoàng Long', 'Nam', '2003-05-11', 'Mobile Flutter Developer', 'Phát triển Phần mềm',
    3.5, 'Mid-level', 'Đại học Bách khoa Hà Nội (HUST)',
    'longnh.flutter@techcv.vn', '0912445512', 'Hai Bà Trưng, Hà Nội', 'sv12.png',
    'Flutter, Dart, Firebase, RESTful API, Clean Architecture, Git',
    'Phát triển 6 ứng dụng đa nền tảng iOS/Android đạt hơn 200.000 lượt tải trên App Store và Google Play.',
    'Kỹ sư Mobile chuyên sâu Flutter & tối ưu hiệu năng ứng dụng đa nền tảng, chú trọng trải nghiệm mượt mà 60fps.',
    'https://facebook.com/hoanglong.flutter', 'https://github.com/longnh-flutter', 1
),
(
    'CV2026-013', 'Lê Minh Thư', 'Nữ', '2004-08-24', 'Frontend React & Next.js Developer', 'Phát triển Phần mềm',
    2.5, 'Junior', 'Trường Đại học Công nghệ - ĐHQGHN (UET)',
    'thulm.next@techcv.vn', '0988112213', 'Cầu Giấy, Hà Nội', 'sv13.png',
    'ReactJS, Next.js, TypeScript, TailwindCSS, GraphQL, Jest',
    'Xây dựng cổng thương mại điện tử SSR bằng Next.js giúp tăng 35% điểm SEO và tốc độ tải trang Core Web Vitals.',
    'Lập trình viên Front-end chuyên sâu hệ sinh thái React/TypeScript và thiết kế giao diện thân thiện người dùng.',
    'https://facebook.com/minhthu.react', 'https://github.com/thulm-next', 1
),
(
    'CV2026-014', 'Trần Quang Minh', 'Nam', '2002-11-03', 'Golang Backend Engineer', 'Phát triển Phần mềm',
    4.5, 'Senior', 'Đại học Bách khoa TP.HCM (HCMUT)',
    'minhtq.go@techcv.vn', '0909334414', 'Quận 10, TP.HCM', 'sv14.png',
    'Golang, gRPC, Microservices, PostgreSQL, Kafka, Docker, K8s',
    'Thiết kế hệ thống xử lý giao dịch thời gian thực chịu tải 25.000 request/giây cho nền tảng ví điện tử.',
    'Kỹ sư Back-end Senior đam mê hệ thống phân tán hiệu năng cao, kiến trúc hướng sự kiện và tối ưu độ trễ.',
    'https://facebook.com/quangminh.go', 'https://github.com/minhtq-go', 2
),
(
    'CV2026-015', 'Vũ Thảo Nguyên', 'Nữ', '2004-02-28', 'Cyber Security Pentester', 'An toàn Thông tin',
    3.0, 'Mid-level', 'Học viện Kỹ thuật Mật mã (ACT)',
    'nguyenvt.sec@techcv.vn', '0977556615', 'Thanh Xuân, Hà Nội', 'sv15.png',
    'Pentest Web, Burp Suite, OWASP Top 10, Python, Kali Linux, SIEM',
    'Thực hiện kiểm thử xâm nhập hơn 40 hệ thống ngân hàng và cổng dịch vụ công; đạt chứng chỉ CEH & eJPT.',
    'Chuyên viên Kiểm thử Xâm nhập & Đánh giá lỗ hổng bảo mật Web/API, giàu kinh nghiệm tư vấn vá lỗi ứng dụng.',
    'https://facebook.com/thaonguyen.sec', 'https://github.com/nguyenvt-sec', 1
),
(
    'CV2026-016', 'Đinh Tuấn Kiệt', 'Nam', '2003-09-14', 'Data Scientist (NLP & LLM)', 'Trí tuệ Nhân tạo & Dữ liệu',
    3.5, 'Mid-level', 'Đại học Công nghệ Thông tin - ĐHQG TP.HCM (UIT)',
    'kietdt.ai@techcv.vn', '0933778816', 'TP. Thủ Đức, TP.HCM', 'sv16.png',
    'Python, PyTorch, LangChain, RAG, NLP, SQL, FastAPI',
    'Triển khai hệ thống Chatbot AI tra cứu văn bản nội bộ và tự động chấm điểm CV ứng viên độ chính xác 92%.',
    'Nhà khoa học dữ liệu chuyên về xử lý ngôn ngữ tự nhiên tiếng Việt và tích hợp mô hình ngôn ngữ lớn (LLM).',
    'https://facebook.com/tuankiet.llm', 'https://github.com/kietdt-ai', 1
),
(
    'CV2026-017', 'Phan Hải Yến', 'Nữ', '2005-04-09', 'iOS Swift Developer', 'Phát triển Phần mềm',
    2.0, 'Junior', 'Đại học FPT (FPT University)',
    'yenph.ios@techcv.vn', '0966889917', 'Hòa Lạc, Hà Nội', 'sv17.png',
    'Swift, SwiftUI, UIKit, CoreData, Combine, REST API, Xcode',
    'Tham gia phát triển ứng dụng đặt lịch khám sức khỏe và quản lý hồ sơ bệnh án điện tử trên iOS.',
    'Lập trình viên iOS tỉ mỉ, tuân thủ nghiêm ngặt Human Interface Guidelines của Apple và lập trình sạch.',
    'https://facebook.com/haiyen.ios', 'https://github.com/yenph-ios', 2
),
(
    'CV2026-018', 'Bùi Mạnh Hùng', 'Nam', '2001-12-19', 'Cloud Solutions Architect', 'Hạ tầng & Đám mây',
    5.5, 'Tech Lead', 'Học viện Công nghệ Bưu chính Viễn thông (PTIT)',
    'hungbm.cloud@techcv.vn', '0919223318', 'Nam Từ Liêm, Hà Nội', 'sv18.png',
    'AWS, Terraform, Kubernetes, Docker, Linux, CI/CD, Prometheus',
    'Tư vấn chuyển đổi hạ tầng lên AWS cho 12 doanh nghiệp tài chính, giúp tiết kiệm 30% chi phí vận hành Cloud.',
    'Kiến trúc sư Giải pháp Đám mây sở hữu chứng chỉ AWS Solutions Architect Professional và kinh nghiệm lãnh đạo kỹ thuật.',
    'https://facebook.com/manhhung.aws', 'https://github.com/hungbm-cloud', 1
),
(
    'CV2026-019', 'Nguyễn Khánh Vân', 'Nữ', '2004-06-05', 'IT Project Manager / Scrum Master', 'Phân tích Nghiệp vụ',
    3.5, 'Mid-level', 'Đại học Kinh tế Quốc dân (NEU)',
    'vannk.pm@techcv.vn', '0982334419', 'Hoàn Kiếm, Hà Nội', 'sv19.png',
    'Agile/Scrum, Jira, Confluence, Risk Management, SQL, Stakeholder',
    'Điều phối thành công 10 dự án chuyển đổi số cho khối giáo dục và nhân sự với quy mô đội nhóm 15 thành viên.',
    'Quản trị dự án CNTT giàu năng lượng, có khả năng điều phối tiến độ chuẩn xác và kết nối chặt chẽ giữa BA, Dev và QA.',
    'https://facebook.com/khanhvan.pm', 'https://github.com/vannk-pm', 2
),
(
    'CV2026-020', 'Lý Gia Huy', 'Nam', '2004-10-27', 'Android Kotlin Developer', 'Phát triển Phần mềm',
    2.5, 'Junior', 'Đại học Sư phạm Kỹ thuật TP.HCM (HCMUTE)',
    'huylg.android@techcv.vn', '0938445520', 'Quận Bình Thạnh, TP.HCM', 'sv20.png',
    'Kotlin, Jetpack Compose, Coroutines, Room DB, Retrofit, MVVM',
    'Phát triển ứng dụng giao vận nội thành tích hợp bản đồ GPS thời gian thực phục vụ 15.000 tài xế.',
    'Kỹ sư Android hiện đại thành thạo Kotlin và Jetpack Compose, tối ưu pin và xử lý dữ liệu offline mượt mà.',
    'https://facebook.com/giahuy.kotlin', 'https://github.com/huylg-android', 1
),
(
    'CV2026-021', 'Đoàn Minh Châu', 'Nữ', '2005-03-16', 'UI/UX & Motion Designer', 'Thiết kế Sản phẩm',
    1.5, 'Fresher', 'Đại học Công nghiệp Hà Nội (HaUI)',
    'chaudm.design@techcv.vn', '0974556621', 'Bắc Từ Liêm, Hà Nội', 'sv21.png',
    'Figma, Lottie, Adobe XD, Illustrator, CSS Animation, Design System',
    'Xây dựng bộ nhận diện sản phẩm và thư viện component tương tác cho ứng dụng tuyển dụng sinh viên mới ra trường.',
    'Nhà thiết kế giao diện trẻ sáng tạo, mạnh về thiết kế chuyển động (Micro-interaction) và trực quan hóa luồng người dùng.',
    'https://facebook.com/minhchau.uiux', 'https://github.com/chaudm-ui', 1
),
(
    'CV2026-022', 'Trương Công Thành', 'Nam', '2002-07-08', 'Database Administrator (DBA)', 'Hạ tầng & Đám mây',
    4.0, 'Senior', 'Đại học Bách khoa - ĐH Đà Nẵng (DUT)',
    'thanhtc.dba@techcv.vn', '0905667722', 'Hải Châu, Đà Nẵng', 'sv22.png',
    'MySQL, PostgreSQL, SQL Server, Oracle, Replication, Tuning, Bash',
    'Quản trị cụm CSDL hơn 10TB, thiết lập cơ chế sao lưu tự động và phục hồi thảm họa (DR) với RPO dưới 5 phút.',
    'Chuyên gia Quản trị Cơ sở dữ liệu dày dạn kinh nghiệm tối ưu chỉ mục (Index), phân vùng bảng và đảm bảo an toàn dữ liệu.',
    'https://facebook.com/congthanh.dba', 'https://github.com/thanhtc-dba', 2
),
(
    'CV2026-023', 'Hồ Bảo Trâm', 'Nữ', '2004-01-30', 'Python / Django Full-stack Developer', 'Phát triển Phần mềm',
    2.5, 'Junior', 'Đại học Giao thông Vận tải (UTC)',
    'tramhb.py@techcv.vn', '0942778823', 'Đống Đa, Hà Nội', 'sv23.png',
    'Python, Django, DRF, PostgreSQL, VueJS, Redis, Docker',
    'Xây dựng nền tảng quản lý đào tạo trực tuyến (LMS) và hệ thống thi trắc nghiệm tự động cho 20.000 học viên.',
    'Lập trình viên Full-stack Python có nền tảng thuật toán tốt, viết API chuẩn REST và tài liệu OpenAPI rõ ràng.',
    'https://facebook.com/baotram.py', 'https://github.com/tramhb-django', 1
),
(
    'CV2026-024', 'Nguyễn Tấn Phát', 'Nam', '2003-11-22', 'Embedded & IoT Systems Engineer', 'An toàn Thông tin',
    3.0, 'Mid-level', 'Học viện Công nghệ Bưu chính Viễn thông (PTIT)',
    'phatnt.iot@techcv.vn', '0916889924', 'Hà Đông, Hà Nội', 'sv24.png',
    'C/C++, Embedded Linux, MQTT, ESP32, Python, Security IoT, MySQL',
    'Thiết kế hệ thống chấm công thông minh nhận diện thẻ NFC kết nối Web Dashboard theo thời gian thực qua giao thức MQTT.',
    'Kỹ sư Hệ thống Nhúng & IoT đam mê kết nối thiết bị phần cứng với nền tảng Web quản trị tập trung an toàn.',
    'https://facebook.com/tanphat.iot', 'https://github.com/phatnt-iot', 1
),
(
    'CV2026-025', 'Nguyễn Hoàng Minh', 'Nam', '2005-01-01', 'PHP Laravel Backend Developer', 'Phát triển Phần mềm',
    1.0, 'Fresher', 'Học viện Công nghệ Bưu chính Viễn thông (PTIT)',
    'minhnh.025@techcv.vn', '0910130850', 'Cầu Giấy, Hà Nội', 'sv25.png',
    'PHP, Laravel, MySQL, Redis, RESTful API, Git',
    'Phát triển hệ thống CRM và cổng quản trị doanh nghiệp bằng Laravel, tối ưu truy vấn giảm 40% tải máy chủ.',
    'Lập trình viên PHP chuyên sâu kiến trúc MVC, bảo mật ứng dụng Web và thiết kế cơ sở dữ liệu quan hệ.',
    'https://facebook.com/minhnh.cv025', 'https://github.com/minhnh-dev025', 2
),
(
    'CV2026-026', 'Nguyễn Thùy Linh', 'Nữ', '2003-02-08', 'Node.js & Express Engineer', 'Phát triển Phần mềm',
    2.5, 'Junior', 'Đại học Bách khoa Hà Nội (HUST)',
    'linhnt.026@techcv.vn', '0911132084', 'Đống Đa, Hà Nội', 'sv26.png',
    'Node.js, Express, TypeScript, MongoDB, MySQL, Docker',
    'Xây dựng hệ thống Backend API phục vụ ứng dụng đặt lịch và thương mại điện tử với trên 30.000 người dùng.',
    'Kỹ sư Back-end Node.js chú trọng code sạch, xử lý bất đồng bộ hiệu quả và tối ưu tốc độ phản hồi API.',
    'https://facebook.com/linhnt.cv026', 'https://github.com/linhnt-dev026', 1
),
(
    'CV2026-027', 'Trần Đức Thắng', 'Nam', '2002-03-15', 'ReactJS Frontend Developer', 'Phát triển Phần mềm',
    4.0, 'Senior', 'Trường Đại học Công nghệ - ĐHQGHN (UET)',
    'thangtd.027@techcv.vn', '0912133318', 'Hà Đông, Hà Nội', 'sv27.png',
    'ReactJS, TypeScript, Redux, TailwindCSS, HTML5, CSS3',
    'Hiện thực hóa giao diện Dashboard phân tích thời gian thực chuẩn Responsive tương thích đa trình duyệt.',
    'Lập trình viên Front-end sáng tạo, am hiểu tối ưu hiệu năng render React và trải nghiệm người dùng hiện đại.',
    'https://facebook.com/thangtd.cv027', 'https://github.com/thangtd-dev027', 1
),
(
    'CV2026-028', 'Trần Ngọc Ánh', 'Nữ', '1999-04-22', 'Vue.js & Nuxt.js Developer', 'Phát triển Phần mềm',
    6.0, 'Tech Lead', 'Đại học FPT (FPT University)',
    'anhtn.028@techcv.vn', '0913134552', 'Thanh Xuân, Hà Nội', 'sv28.png',
    'VueJS, Nuxt.js, JavaScript ES6, Pinia, SCSS, Vite',
    'Xây dựng hệ thống cổng thông tin tuyển dụng và quản lý học trực tuyến tốc độ tải trang dưới 1 giây.',
    'Kỹ sư giao diện chuyên hệ sinh thái Vue/Nuxt với tư duy tổ chức Component tái sử dụng cao.',
    'https://facebook.com/anhtn.cv028', 'https://github.com/anhtn-dev028', 2
),
(
    'CV2026-029', 'Lê Văn Hùng', 'Nam', '2004-05-02', 'Java Spring Cloud Developer', 'Phát triển Phần mềm',
    2.0, 'Junior', 'Đại học Công nghiệp Hà Nội (HaUI)',
    'hunglv.029@techcv.vn', '0914135786', 'Nam Từ Liêm, Hà Nội', 'sv29.png',
    'Java, Spring Boot, Spring Cloud, MySQL, Kafka, Docker',
    'Tham gia phát triển kiến trúc Microservices cho hệ thống ngân hàng lõi và cổng thanh toán trực tuyến.',
    'Lập trình viên Java vững nền tảng OOP, lập trình đa luồng và xử lý giao dịch phân tán tin cậy.',
    'https://facebook.com/hunglv.cv029', 'https://github.com/hunglv-dev029', 1
),
(
    'CV2026-030', 'Phạm Quang Vinh', 'Nam', '2002-06-09', '.NET Core & C# Engineer', 'Phát triển Phần mềm',
    3.5, 'Mid-level', 'Học viện Kỹ thuật Mật mã (ACT)',
    'vinhpq.030@techcv.vn', '0915137020', 'Hai Bà Trưng, Hà Nội', 'sv30.png',
    'C#, .NET Core, ASP.NET, SQL Server, Entity Framework, Azure',
    'Xây dựng phần mềm quản trị nhân sự HRM và kế toán doanh nghiệp triển khai cho hơn 50 công ty.',
    'Kỹ sư phần mềm hệ sinh thái Microsoft .NET, thành thạo tối ưu Stored Procedure và kiến trúc Clean Architecture.',
    'https://facebook.com/vinhpq.cv030', 'https://github.com/vinhpq-dev030', 1
),
(
    'CV2026-031', 'Lê Mai Phương', 'Nữ', '2001-07-16', 'Full-stack MERN Developer', 'Phát triển Phần mềm',
    5.0, 'Senior', 'Đại học Giao thông Vận tải (UTC)',
    'phuonglm.031@techcv.vn', '0916138254', 'Quận 1, TP.HCM', 'sv31.png',
    'MongoDB, Express, ReactJS, Node.js, TypeScript, AWS',
    'Đảm nhận toàn trình từ thiết kế giao diện đến triển khai API và CI/CD cho sản phẩm SaaS quản lý công việc.',
    'Lập trình viên Full-stack linh hoạt, chủ động giải quyết vấn đề xuyên suốt Front-end và Back-end.',
    'https://facebook.com/phuonglm.cv031', 'https://github.com/phuonglm-dev031', 2
),
(
    'CV2026-032', 'Hoàng Tuấn Anh', 'Nam', '2004-08-23', 'Angular Enterprise Developer', 'Phát triển Phần mềm',
    1.5, 'Fresher', 'Đại học Kinh tế Quốc dân (NEU)',
    'anhht.032@techcv.vn', '0917139488', 'TP. Thủ Đức, TP.HCM', 'sv32.png',
    'Angular, TypeScript, RxJS, NgRx, HTML5, CSS3, REST API',
    'Phát triển hệ thống quản lý chuỗi cung ứng và kho vận quy mô lớn với giao diện bảng dữ liệu thời gian thực.',
    'Kỹ sư Front-end chuyên sâu Angular, lập trình phản ứng RxJS và kiểm thử đơn vị Unit Test.',
    'https://facebook.com/anhht.cv032', 'https://github.com/anhht-dev032', 1
),
(
    'CV2026-033', 'Phạm Thanh Huyền', 'Nữ', '2003-09-03', 'Flutter Cross-platform Developer', 'Phát triển Phần mềm',
    3.0, 'Mid-level', 'Đại học Công nghệ Thông tin - ĐHQG TP.HCM (UIT)',
    'huyenpt.033@techcv.vn', '0918140722', 'Quận Bình Thạnh, TP.HCM', 'sv33.png',
    'Flutter, Dart, Bloc, Firebase, SQLite, REST API',
    'Phát triển ứng dụng học ngoại ngữ và quản lý tài chính cá nhân đạt 4.8 sao trên Google Play.',
    'Lập trình viên Mobile đam mê xây dựng giao diện mượt mà trên cả Android và iOS từ một mã nguồn chung.',
    'https://facebook.com/huyenpt.cv033', 'https://github.com/huyenpt-dev033', 1
),
(
    'CV2026-034', 'Vũ Đình Khải', 'Nam', '2001-10-10', 'Python FastAPI Backend Developer', 'Phát triển Phần mềm',
    4.5, 'Senior', 'Đại học Bách khoa TP.HCM (HCMUT)',
    'khaivd.034@techcv.vn', '0919141956', 'Hải Châu, Đà Nẵng', 'sv34.png',
    'Python, FastAPI, PostgreSQL, SQLAlchemy, Redis, Docker',
    'Thiết kế hệ thống API hiệu năng cao tích hợp mô hình AI gợi ý hồ sơ ứng viên theo từ khóa kỹ năng.',
    'Kỹ sư Back-end Python chú trọng tự động hóa tài liệu OpenAPI, hiệu năng bất đồng bộ và chất lượng mã.',
    'https://facebook.com/khaivd.cv034', 'https://github.com/khaivd-dev034', 2
),
(
    'CV2026-035', 'Đặng Bảo Nam', 'Nam', '2005-11-17', 'SOC Security Analyst', 'An toàn Thông tin',
    1.0, 'Fresher', 'Đại học Sư phạm Kỹ thuật TP.HCM (HCMUTE)',
    'namdb.035@techcv.vn', '0920143190', 'Ngô Quyền, Hải Phòng', 'sv35.png',
    'SIEM, Splunk, Threat Hunting, Wireshark, Linux, Python',
    'Giám sát an ninh mạng 24/7, phát hiện và ứng cứu kịp thời hơn 120 sự cố tấn công Web/DDoS.',
    'Chuyên viên giám sát và phản ứng sự cố an toàn thông tin có tư duy phân tích log sắc bén.',
    'https://facebook.com/namdb.cv035', 'https://github.com/namdb-dev035', 1
),
(
    'CV2026-036', 'Hoàng Minh Ngọc', 'Nữ', '2003-12-24', 'Cloud Security Engineer', 'An toàn Thông tin',
    2.5, 'Junior', 'Đại học Bách khoa - ĐH Đà Nẵng (DUT)',
    'ngochm.036@techcv.vn', '0921144424', 'Ninh Kiều, Cần Thơ', 'sv36.png',
    'AWS Security, IAM, WAF, DevSecOps, Docker, OWASP',
    'Thiết lập quy trình quét lỗ hổng tự động SAST/DAST trong pipeline CI/CD cho 25 dịch vụ Cloud.',
    'Kỹ sư bảo mật đám mây giàu kinh nghiệm đánh giá cấu hình hạ tầng và phòng chống tấn công ứng dụng Web.',
    'https://facebook.com/ngochm.cv036', 'https://github.com/ngochm-dev036', 1
),
(
    'CV2026-037', 'Bùi Nhật Quang', 'Nam', '2002-01-04', 'Network & Firewall Engineer', 'An toàn Thông tin',
    4.0, 'Senior', 'Học viện Công nghệ Bưu chính Viễn thông (PTIT)',
    'quangbn.037@techcv.vn', '0922145658', 'Cầu Giấy, Hà Nội', 'sv37.png',
    'Cisco, Fortinet, VPN, Linux, TCP/IP, IDS/IPS, Bash',
    'Thiết kế và vận hành hạ tầng mạng doanh nghiệp đa chi nhánh đảm bảo bảo mật phân vùng VLAN/DMZ.',
    'Kỹ sư mạng và an ninh hệ thống nắm vững giao thức mạng và tối ưu băng thông đường truyền.',
    'https://facebook.com/quangbn.cv037', 'https://github.com/quangbn-dev037', 2
),
(
    'CV2026-038', 'Vũ Bảo Trâm', 'Nữ', '1999-02-11', 'Computer Vision Engineer', 'Trí tuệ Nhân tạo & Dữ liệu',
    6.0, 'Tech Lead', 'Đại học Bách khoa Hà Nội (HUST)',
    'tramvb.038@techcv.vn', '0923146892', 'Đống Đa, Hà Nội', 'sv38.png',
    'Python, OpenCV, PyTorch, YOLO, OCR, FastAPI, Docker',
    'Phát triển hệ thống trích xuất thông tin tự động từ ảnh CV/CCCD bằng công nghệ OCR đạt độ chính xác 96%.',
    'Kỹ sư Thị giác máy tính tập trung tối ưu mô hình học sâu chạy thời gian thực trên Edge và Cloud.',
    'https://facebook.com/tramvb.cv038', 'https://github.com/tramvb-dev038', 1
),
(
    'CV2026-039', 'Đỗ Mạnh Cường', 'Nam', '2004-03-18', 'Data Engineer (Big Data)', 'Trí tuệ Nhân tạo & Dữ liệu',
    2.0, 'Junior', 'Trường Đại học Công nghệ - ĐHQGHN (UET)',
    'cuongdm.039@techcv.vn', '0924148126', 'Hà Đông, Hà Nội', 'sv39.png',
    'Python, Apache Spark, Airflow, SQL, Kafka, Snowflake',
    'Xây dựng đường ống ETL xử lý hơn 50 triệu bản ghi dữ liệu hành vi người dùng mỗi ngày.',
    'Kỹ sư dữ liệu chuyên thiết kế Data Warehouse/Data Lake phục vụ báo cáo phân tích kinh doanh.',
    'https://facebook.com/cuongdm.cv039', 'https://github.com/cuongdm-dev039', 1
),
(
    'CV2026-040', 'Hồ Minh Đức', 'Nam', '2002-04-25', 'MLOps & AI Platform Engineer', 'Trí tuệ Nhân tạo & Dữ liệu',
    3.5, 'Mid-level', 'Đại học FPT (FPT University)',
    'duchm.040@techcv.vn', '0925149360', 'Thanh Xuân, Hà Nội', 'sv40.png',
    'Python, MLflow, Kubernetes, Docker, FastAPI, AWS',
    'Tự động hóa quy trình huấn luyện, đóng gói và giám sát 15 mô hình học máy trong môi trường Production.',
    'Kỹ sư MLOps kết hợp kỹ năng phần mềm và hạ tầng giúp đưa mô hình AI vận hành ổn định quy mô lớn.',
    'https://facebook.com/duchm.cv040', 'https://github.com/duchm-dev040', 2
),
(
    'CV2026-041', 'Đặng Khánh Huyền', 'Nữ', '2001-05-05', 'BI & Data Visualization Analyst', 'Trí tuệ Nhân tạo & Dữ liệu',
    5.0, 'Senior', 'Đại học Công nghiệp Hà Nội (HaUI)',
    'huyendk.041@techcv.vn', '0926150594', 'Nam Từ Liêm, Hà Nội', 'sv41.png',
    'SQL, PowerBI, Tableau, Python, Excel, Data Modeling',
    'Xây dựng hệ thống báo cáo KPI nhân sự và doanh thu giúp ban lãnh đạo rút ngắn 60% thời gian tổng hợp.',
    'Chuyên viên phân tích dữ liệu có tư duy trực quan sắc bén, chuyển hóa số liệu thành hành động cụ thể.',
    'https://facebook.com/huyendk.cv041', 'https://github.com/huyendk-dev041', 1
),
(
    'CV2026-042', 'Ngô Quốc Bảo', 'Nam', '2004-06-12', 'Site Reliability Engineer (SRE)', 'Hạ tầng & Đám mây',
    1.5, 'Fresher', 'Học viện Kỹ thuật Mật mã (ACT)',
    'baonq.042@techcv.vn', '0927151828', 'Hai Bà Trưng, Hà Nội', 'sv42.png',
    'Linux, Kubernetes, Terraform, Prometheus, Grafana, Go',
    'Thiết lập hệ thống giám sát cảnh báo tự động giúp nâng thời gian hoạt động hệ thống lên 99.95%.',
    'Kỹ sư độ tin cậy hệ thống đam mê tự động hóa vận hành, tối ưu hiệu năng và xử lý sự cố nhanh.',
    'https://facebook.com/baonq.cv042', 'https://github.com/baonq-dev042', 1
),
(
    'CV2026-043', 'Bùi Thảo Vy', 'Nữ', '2003-07-19', 'DevOps CI/CD Specialist', 'Hạ tầng & Đám mây',
    3.0, 'Mid-level', 'Đại học Giao thông Vận tải (UTC)',
    'vybt.043@techcv.vn', '0928153062', 'Quận 1, TP.HCM', 'sv43.png',
    'GitLab CI, GitHub Actions, Docker, Ansible, Nginx, AWS',
    'Chuẩn hóa quy trình triển khai Zero-downtime cho đội ngũ 40 lập trình viên trên môi trường Kubernetes.',
    'Chuyên viên DevOps thành thạo hạ tầng dưới dạng mã (IaC) và tối ưu chi phí máy chủ đám mây.',
    'https://facebook.com/vybt.cv043', 'https://github.com/vybt-dev043', 2
),
(
    'CV2026-044', 'Dương Thanh Sơn', 'Nam', '2001-08-26', 'UI/UX Product Designer', 'Thiết kế Sản phẩm',
    4.5, 'Senior', 'Đại học Kinh tế Quốc dân (NEU)',
    'sondt.044@techcv.vn', '0929154296', 'TP. Thủ Đức, TP.HCM', 'sv44.png',
    'Figma, Design System, Wireframe, Prototype, HTML5, CSS3',
    'Thiết kế lại trải nghiệm cổng tra cứu hồ sơ và đặt lịch trực tuyến giúp tăng 42% tỷ lệ hoàn thành biểu mẫu.',
    'Nhà thiết kế sản phẩm lấy người dùng làm trung tâm, có khả năng phối hợp trực tiếp với kỹ sư Front-end.',
    'https://facebook.com/sondt.cv044', 'https://github.com/sondt-dev044', 1
),
(
    'CV2026-045', 'Lý Minh Quân', 'Nam', '2005-09-06', 'UX Researcher & Interaction Designer', 'Thiết kế Sản phẩm',
    1.0, 'Fresher', 'Đại học Công nghệ Thông tin - ĐHQG TP.HCM (UIT)',
    'quanlm.045@techcv.vn', '0930155530', 'Quận Bình Thạnh, TP.HCM', 'sv45.png',
    'User Testing, Figma, Maze, Journey Map, Accessibility',
    'Thực hiện hơn 30 buổi phỏng vấn người dùng và kiểm thử khả dụng cho các ứng dụng Fintech & EdTech.',
    'Chuyên viên nghiên cứu trải nghiệm người dùng chú trọng tính dễ sử dụng và chuẩn tiếp cận WCAG.',
    'https://facebook.com/quanlm.cv045', 'https://github.com/quanlm-dev045', 1
),
(
    'CV2026-046', 'Đỗ Hải Yến', 'Nữ', '2003-10-13', 'Business Analyst (HRM & ERP)', 'Phân tích Nghiệp vụ',
    2.5, 'Junior', 'Đại học Bách khoa TP.HCM (HCMUT)',
    'yendh.046@techcv.vn', '0931156764', 'Hải Châu, Đà Nẵng', 'sv46.png',
    'SRS, UML, BPMN, SQL, Figma, Jira, Agile/Scrum',
    'Khảo sát nghiệp vụ và đặc tả chi tiết hơn 150 màn hình chức năng cho hệ thống quản lý nhân sự tập đoàn.',
    'Chuyên viên phân tích nghiệp vụ sắc sảo trong việc mô hình hóa quy trình và kiểm soát phạm vi dự án.',
    'https://facebook.com/yendh.cv046', 'https://github.com/yendh-dev046', 2
),
(
    'CV2026-047', 'Trương Văn Đạt', 'Nam', '2002-11-20', 'Product Owner (Tech)', 'Phân tích Nghiệp vụ',
    4.0, 'Senior', 'Đại học Sư phạm Kỹ thuật TP.HCM (HCMUTE)',
    'dattv.047@techcv.vn', '0932157998', 'Ngô Quyền, Hải Phòng', 'sv47.png',
    'Product Roadmap, Scrum, User Stories, SQL, Analytics',
    'Dẫn dắt lộ trình phát triển sản phẩm cổng việc làm CNTT đạt mốc 100.000 ứng viên đăng ký sau 1 năm.',
    'Product Owner có nền tảng kỹ thuật vững kết hợp tư duy tăng trưởng sản phẩm dựa trên dữ liệu.',
    'https://facebook.com/dattv.cv047', 'https://github.com/dattv-dev047', 1
),
(
    'CV2026-048', 'Hồ Ngọc Diệp', 'Nữ', '1999-12-27', 'Automation QA Engineer', 'Đảm bảo Chất lượng',
    6.0, 'Tech Lead', 'Đại học Bách khoa - ĐH Đà Nẵng (DUT)',
    'diephn.048@techcv.vn', '0933159232', 'Ninh Kiều, Cần Thơ', 'sv48.png',
    'Playwright, Cypress, Selenium, TypeScript, Postman, SQL',
    'Xây dựng framework kiểm thử tự động hồi quy chạy hàng đêm phát hiện sớm 90% lỗi trước khi phát hành.',
    'Kỹ sư kiểm thử tự động thành thạo kiểm thử giao diện E2E, kiểm thử API và tích hợp CI/CD.',
    'https://facebook.com/diephn.cv048', 'https://github.com/diephn-dev048', 1
),
(
    'CV2026-049', 'Phan Hữu Nghĩa', 'Nam', '2004-01-07', 'Performance & API Tester', 'Đảm bảo Chất lượng',
    2.0, 'Junior', 'Học viện Công nghệ Bưu chính Viễn thông (PTIT)',
    'nghiaph.049@techcv.vn', '0934160466', 'Cầu Giấy, Hà Nội', 'sv49.png',
    'JMeter, k6, Postman, SQL, Test Strategy, Bug Tracking',
    'Thực hiện kiểm thử chịu tải 10.000 người dùng đồng thời và tối ưu điểm nghẽn API trước sự kiện ra mắt.',
    'Chuyên viên kiểm thử hiệu năng và đảm bảo chất lượng phần mềm cẩn trọng, giàu kinh nghiệm quy trình QA.',
    'https://facebook.com/nghiaph.cv049', 'https://github.com/nghiaph-dev049', 2
),
(
    'CV2026-050', 'Nguyễn Trọng Hiếu', 'Nam', '2002-02-14', 'PHP Laravel Backend Developer', 'Phát triển Phần mềm',
    3.5, 'Mid-level', 'Đại học Bách khoa Hà Nội (HUST)',
    'hieunt.050@techcv.vn', '0935161700', 'Đống Đa, Hà Nội', 'sv50.png',
    'PHP, Laravel, MySQL, Redis, RESTful API, Git',
    'Phát triển hệ thống CRM và cổng quản trị doanh nghiệp bằng Laravel, tối ưu truy vấn giảm 40% tải máy chủ.',
    'Lập trình viên PHP chuyên sâu kiến trúc MVC, bảo mật ứng dụng Web và thiết kế cơ sở dữ liệu quan hệ.',
    'https://facebook.com/hieunt.cv050', 'https://github.com/hieunt-dev050', 1
),
(
    'CV2026-051', 'Ngô Phương Anh', 'Nữ', '2001-03-21', 'Node.js & Express Engineer', 'Phát triển Phần mềm',
    5.0, 'Senior', 'Trường Đại học Công nghệ - ĐHQGHN (UET)',
    'anhnp.051@techcv.vn', '0936162934', 'Hà Đông, Hà Nội', 'sv51.png',
    'Node.js, Express, TypeScript, MongoDB, MySQL, Docker',
    'Xây dựng hệ thống Backend API phục vụ ứng dụng đặt lịch và thương mại điện tử với trên 30.000 người dùng.',
    'Kỹ sư Back-end Node.js chú trọng code sạch, xử lý bất đồng bộ hiệu quả và tối ưu tốc độ phản hồi API.',
    'https://facebook.com/anhnp.cv051', 'https://github.com/anhnp-dev051', 1
),
(
    'CV2026-052', 'Trần Gia Kiệt', 'Nam', '2004-04-01', 'ReactJS Frontend Developer', 'Phát triển Phần mềm',
    1.5, 'Fresher', 'Đại học FPT (FPT University)',
    'kiettg.052@techcv.vn', '0937164168', 'Thanh Xuân, Hà Nội', 'sv52.png',
    'ReactJS, TypeScript, Redux, TailwindCSS, HTML5, CSS3',
    'Hiện thực hóa giao diện Dashboard phân tích thời gian thực chuẩn Responsive tương thích đa trình duyệt.',
    'Lập trình viên Front-end sáng tạo, am hiểu tối ưu hiệu năng render React và trải nghiệm người dùng hiện đại.',
    'https://facebook.com/kiettg.cv052', 'https://github.com/kiettg-dev052', 2
),
(
    'CV2026-053', 'Dương Quỳnh Như', 'Nữ', '2003-05-08', 'Vue.js & Nuxt.js Developer', 'Phát triển Phần mềm',
    3.0, 'Mid-level', 'Đại học Công nghiệp Hà Nội (HaUI)',
    'nhudq.053@techcv.vn', '0938165402', 'Nam Từ Liêm, Hà Nội', 'sv53.png',
    'VueJS, Nuxt.js, JavaScript ES6, Pinia, SCSS, Vite',
    'Xây dựng hệ thống cổng thông tin tuyển dụng và quản lý học trực tuyến tốc độ tải trang dưới 1 giây.',
    'Kỹ sư giao diện chuyên hệ sinh thái Vue/Nuxt với tư duy tổ chức Component tái sử dụng cao.',
    'https://facebook.com/nhudq.cv053', 'https://github.com/nhudq-dev053', 1
),
(
    'CV2026-054', 'Lê Hữu Phước', 'Nam', '2001-06-15', 'Java Spring Cloud Developer', 'Phát triển Phần mềm',
    4.5, 'Senior', 'Học viện Kỹ thuật Mật mã (ACT)',
    'phuoclh.054@techcv.vn', '0939166636', 'Hai Bà Trưng, Hà Nội', 'sv54.png',
    'Java, Spring Boot, Spring Cloud, MySQL, Kafka, Docker',
    'Tham gia phát triển kiến trúc Microservices cho hệ thống ngân hàng lõi và cổng thanh toán trực tuyến.',
    'Lập trình viên Java vững nền tảng OOP, lập trình đa luồng và xử lý giao dịch phân tán tin cậy.',
    'https://facebook.com/phuoclh.cv054', 'https://github.com/phuoclh-dev054', 1
),
(
    'CV2026-055', 'Phạm Thế Hiển', 'Nam', '2005-07-22', '.NET Core & C# Engineer', 'Phát triển Phần mềm',
    1.0, 'Fresher', 'Đại học Giao thông Vận tải (UTC)',
    'hienpt.055@techcv.vn', '0940167870', 'Quận 1, TP.HCM', 'sv55.png',
    'C#, .NET Core, ASP.NET, SQL Server, Entity Framework, Azure',
    'Xây dựng phần mềm quản trị nhân sự HRM và kế toán doanh nghiệp triển khai cho hơn 50 công ty.',
    'Kỹ sư phần mềm hệ sinh thái Microsoft .NET, thành thạo tối ưu Stored Procedure và kiến trúc Clean Architecture.',
    'https://facebook.com/hienpt.cv055', 'https://github.com/hienpt-dev055', 2
),
(
    'CV2026-056', 'Lý Thu Trang', 'Nữ', '2003-08-02', 'Full-stack MERN Developer', 'Phát triển Phần mềm',
    2.5, 'Junior', 'Đại học Kinh tế Quốc dân (NEU)',
    'tranglt.056@techcv.vn', '0941169104', 'TP. Thủ Đức, TP.HCM', 'sv56.png',
    'MongoDB, Express, ReactJS, Node.js, TypeScript, AWS',
    'Đảm nhận toàn trình từ thiết kế giao diện đến triển khai API và CI/CD cho sản phẩm SaaS quản lý công việc.',
    'Lập trình viên Full-stack linh hoạt, chủ động giải quyết vấn đề xuyên suốt Front-end và Back-end.',
    'https://facebook.com/tranglt.cv056', 'https://github.com/tranglt-dev056', 1
),
(
    'CV2026-057', 'Hoàng Duy Khánh', 'Nam', '2002-09-09', 'Angular Enterprise Developer', 'Phát triển Phần mềm',
    4.0, 'Senior', 'Đại học Công nghệ Thông tin - ĐHQG TP.HCM (UIT)',
    'khanhhd.057@techcv.vn', '0942170338', 'Quận Bình Thạnh, TP.HCM', 'sv57.png',
    'Angular, TypeScript, RxJS, NgRx, HTML5, CSS3, REST API',
    'Phát triển hệ thống quản lý chuỗi cung ứng và kho vận quy mô lớn với giao diện bảng dữ liệu thời gian thực.',
    'Kỹ sư Front-end chuyên sâu Angular, lập trình phản ứng RxJS và kiểm thử đơn vị Unit Test.',
    'https://facebook.com/khanhhd.cv057', 'https://github.com/khanhhd-dev057', 1
),
(
    'CV2026-058', 'Trương Mỹ Duyên', 'Nữ', '1999-10-16', 'Flutter Cross-platform Developer', 'Phát triển Phần mềm',
    6.0, 'Tech Lead', 'Đại học Bách khoa TP.HCM (HCMUT)',
    'duyentm.058@techcv.vn', '0943171572', 'Hải Châu, Đà Nẵng', 'sv58.png',
    'Flutter, Dart, Bloc, Firebase, SQLite, REST API',
    'Phát triển ứng dụng học ngoại ngữ và quản lý tài chính cá nhân đạt 4.8 sao trên Google Play.',
    'Lập trình viên Mobile đam mê xây dựng giao diện mượt mà trên cả Android và iOS từ một mã nguồn chung.',
    'https://facebook.com/duyentm.cv058', 'https://github.com/duyentm-dev058', 2
),
(
    'CV2026-059', 'Vũ Xuân Bách', 'Nam', '2004-11-23', 'Python FastAPI Backend Developer', 'Phát triển Phần mềm',
    2.0, 'Junior', 'Đại học Sư phạm Kỹ thuật TP.HCM (HCMUTE)',
    'bachvx.059@techcv.vn', '0944172806', 'Ngô Quyền, Hải Phòng', 'sv59.png',
    'Python, FastAPI, PostgreSQL, SQLAlchemy, Redis, Docker',
    'Thiết kế hệ thống API hiệu năng cao tích hợp mô hình AI gợi ý hồ sơ ứng viên theo từ khóa kỹ năng.',
    'Kỹ sư Back-end Python chú trọng tự động hóa tài liệu OpenAPI, hiệu năng bất đồng bộ và chất lượng mã.',
    'https://facebook.com/bachvx.cv059', 'https://github.com/bachvx-dev059', 1
),
(
    'CV2026-060', 'Đặng Hải Đăng', 'Nam', '2002-12-03', 'SOC Security Analyst', 'An toàn Thông tin',
    3.5, 'Mid-level', 'Đại học Bách khoa - ĐH Đà Nẵng (DUT)',
    'dangdh.060@techcv.vn', '0945174040', 'Ninh Kiều, Cần Thơ', 'sv60.png',
    'SIEM, Splunk, Threat Hunting, Wireshark, Linux, Python',
    'Giám sát an ninh mạng 24/7, phát hiện và ứng cứu kịp thời hơn 120 sự cố tấn công Web/DDoS.',
    'Chuyên viên giám sát và phản ứng sự cố an toàn thông tin có tư duy phân tích log sắc bén.',
    'https://facebook.com/dangdh.cv060', 'https://github.com/dangdh-dev060', 1
),
(
    'CV2026-061', 'Phan Tường Vi', 'Nữ', '2001-01-10', 'Cloud Security Engineer', 'An toàn Thông tin',
    5.0, 'Senior', 'Học viện Công nghệ Bưu chính Viễn thông (PTIT)',
    'vipt.061@techcv.vn', '0946175274', 'Cầu Giấy, Hà Nội', 'sv61.png',
    'AWS Security, IAM, WAF, DevSecOps, Docker, OWASP',
    'Thiết lập quy trình quét lỗ hổng tự động SAST/DAST trong pipeline CI/CD cho 25 dịch vụ Cloud.',
    'Kỹ sư bảo mật đám mây giàu kinh nghiệm đánh giá cấu hình hạ tầng và phòng chống tấn công ứng dụng Web.',
    'https://facebook.com/vipt.cv061', 'https://github.com/vipt-dev061', 2
),
(
    'CV2026-062', 'Bùi Trung Kiên', 'Nam', '2004-02-17', 'Network & Firewall Engineer', 'An toàn Thông tin',
    1.5, 'Fresher', 'Đại học Bách khoa Hà Nội (HUST)',
    'kienbt.062@techcv.vn', '0947176508', 'Đống Đa, Hà Nội', 'sv62.png',
    'Cisco, Fortinet, VPN, Linux, TCP/IP, IDS/IPS, Bash',
    'Thiết kế và vận hành hạ tầng mạng doanh nghiệp đa chi nhánh đảm bảo bảo mật phân vùng VLAN/DMZ.',
    'Kỹ sư mạng và an ninh hệ thống nắm vững giao thức mạng và tối ưu băng thông đường truyền.',
    'https://facebook.com/kienbt.cv062', 'https://github.com/kienbt-dev062', 1
),
(
    'CV2026-063', 'Nguyễn Kim Ngân', 'Nữ', '2003-03-24', 'Computer Vision Engineer', 'Trí tuệ Nhân tạo & Dữ liệu',
    3.0, 'Mid-level', 'Trường Đại học Công nghệ - ĐHQGHN (UET)',
    'ngannk.063@techcv.vn', '0948177742', 'Hà Đông, Hà Nội', 'sv63.png',
    'Python, OpenCV, PyTorch, YOLO, OCR, FastAPI, Docker',
    'Phát triển hệ thống trích xuất thông tin tự động từ ảnh CV/CCCD bằng công nghệ OCR đạt độ chính xác 96%.',
    'Kỹ sư Thị giác máy tính tập trung tối ưu mô hình học sâu chạy thời gian thực trên Edge và Cloud.',
    'https://facebook.com/ngannk.cv063', 'https://github.com/ngannk-dev063', 1
),
(
    'CV2026-064', 'Đỗ Anh Tuấn', 'Nam', '2001-04-04', 'Data Engineer (Big Data)', 'Trí tuệ Nhân tạo & Dữ liệu',
    4.5, 'Senior', 'Đại học FPT (FPT University)',
    'tuanda.064@techcv.vn', '0949178976', 'Thanh Xuân, Hà Nội', 'sv64.png',
    'Python, Apache Spark, Airflow, SQL, Kafka, Snowflake',
    'Xây dựng đường ống ETL xử lý hơn 50 triệu bản ghi dữ liệu hành vi người dùng mỗi ngày.',
    'Kỹ sư dữ liệu chuyên thiết kế Data Warehouse/Data Lake phục vụ báo cáo phân tích kinh doanh.',
    'https://facebook.com/tuanda.cv064', 'https://github.com/tuanda-dev064', 2
),
(
    'CV2026-065', 'Nguyễn Công Minh', 'Nam', '2005-05-11', 'MLOps & AI Platform Engineer', 'Trí tuệ Nhân tạo & Dữ liệu',
    1.0, 'Fresher', 'Đại học Công nghiệp Hà Nội (HaUI)',
    'minhnc.065@techcv.vn', '0950180210', 'Nam Từ Liêm, Hà Nội', 'sv65.png',
    'Python, MLflow, Kubernetes, Docker, FastAPI, AWS',
    'Tự động hóa quy trình huấn luyện, đóng gói và giám sát 15 mô hình học máy trong môi trường Production.',
    'Kỹ sư MLOps kết hợp kỹ năng phần mềm và hạ tầng giúp đưa mô hình AI vận hành ổn định quy mô lớn.',
    'https://facebook.com/minhnc.cv065', 'https://github.com/minhnc-dev065', 1
),
(
    'CV2026-066', 'Trần Diệu Linh', 'Nữ', '2003-06-18', 'BI & Data Visualization Analyst', 'Trí tuệ Nhân tạo & Dữ liệu',
    2.5, 'Junior', 'Học viện Kỹ thuật Mật mã (ACT)',
    'linhtd.066@techcv.vn', '0951181444', 'Hai Bà Trưng, Hà Nội', 'sv66.png',
    'SQL, PowerBI, Tableau, Python, Excel, Data Modeling',
    'Xây dựng hệ thống báo cáo KPI nhân sự và doanh thu giúp ban lãnh đạo rút ngắn 60% thời gian tổng hợp.',
    'Chuyên viên phân tích dữ liệu có tư duy trực quan sắc bén, chuyển hóa số liệu thành hành động cụ thể.',
    'https://facebook.com/linhtd.cv066', 'https://github.com/linhtd-dev066', 1
),
(
    'CV2026-067', 'Trần Bảo Long', 'Nam', '2002-07-25', 'Site Reliability Engineer (SRE)', 'Hạ tầng & Đám mây',
    4.0, 'Senior', 'Đại học Giao thông Vận tải (UTC)',
    'longtb.067@techcv.vn', '0952182678', 'Quận 1, TP.HCM', 'sv67.png',
    'Linux, Kubernetes, Terraform, Prometheus, Grafana, Go',
    'Thiết lập hệ thống giám sát cảnh báo tự động giúp nâng thời gian hoạt động hệ thống lên 99.95%.',
    'Kỹ sư độ tin cậy hệ thống đam mê tự động hóa vận hành, tối ưu hiệu năng và xử lý sự cố nhanh.',
    'https://facebook.com/longtb.cv067', 'https://github.com/longtb-dev067', 2
),
(
    'CV2026-068', 'Lê Hoàng Yến', 'Nữ', '1999-08-05', 'DevOps CI/CD Specialist', 'Hạ tầng & Đám mây',
    6.0, 'Tech Lead', 'Đại học Kinh tế Quốc dân (NEU)',
    'yenlh.068@techcv.vn', '0953183912', 'TP. Thủ Đức, TP.HCM', 'sv68.png',
    'GitLab CI, GitHub Actions, Docker, Ansible, Nginx, AWS',
    'Chuẩn hóa quy trình triển khai Zero-downtime cho đội ngũ 40 lập trình viên trên môi trường Kubernetes.',
    'Chuyên viên DevOps thành thạo hạ tầng dưới dạng mã (IaC) và tối ưu chi phí máy chủ đám mây.',
    'https://facebook.com/yenlh.cv068', 'https://github.com/yenlh-dev068', 1
),
(
    'CV2026-069', 'Lê Đình Huy', 'Nam', '2004-09-12', 'UI/UX Product Designer', 'Thiết kế Sản phẩm',
    2.0, 'Junior', 'Đại học Công nghệ Thông tin - ĐHQG TP.HCM (UIT)',
    'huyld.069@techcv.vn', '0954185146', 'Quận Bình Thạnh, TP.HCM', 'sv69.png',
    'Figma, Design System, Wireframe, Prototype, HTML5, CSS3',
    'Thiết kế lại trải nghiệm cổng tra cứu hồ sơ và đặt lịch trực tuyến giúp tăng 42% tỷ lệ hoàn thành biểu mẫu.',
    'Nhà thiết kế sản phẩm lấy người dùng làm trung tâm, có khả năng phối hợp trực tiếp với kỹ sư Front-end.',
    'https://facebook.com/huyld.cv069', 'https://github.com/huyld-dev069', 1
),
(
    'CV2026-070', 'Phạm Minh Trí', 'Nam', '2002-10-19', 'UX Researcher & Interaction Designer', 'Thiết kế Sản phẩm',
    3.5, 'Mid-level', 'Đại học Bách khoa TP.HCM (HCMUT)',
    'tripm.070@techcv.vn', '0955186380', 'Hải Châu, Đà Nẵng', 'sv70.png',
    'User Testing, Figma, Maze, Journey Map, Accessibility',
    'Thực hiện hơn 30 buổi phỏng vấn người dùng và kiểm thử khả dụng cho các ứng dụng Fintech & EdTech.',
    'Chuyên viên nghiên cứu trải nghiệm người dùng chú trọng tính dễ sử dụng và chuẩn tiếp cận WCAG.',
    'https://facebook.com/tripm.cv070', 'https://github.com/tripm-dev070', 2
),
(
    'CV2026-071', 'Phạm Nhật Hạ', 'Nữ', '2001-11-26', 'Business Analyst (HRM & ERP)', 'Phân tích Nghiệp vụ',
    5.0, 'Senior', 'Đại học Sư phạm Kỹ thuật TP.HCM (HCMUTE)',
    'hapn.071@techcv.vn', '0956187614', 'Ngô Quyền, Hải Phòng', 'sv71.png',
    'SRS, UML, BPMN, SQL, Figma, Jira, Agile/Scrum',
    'Khảo sát nghiệp vụ và đặc tả chi tiết hơn 150 màn hình chức năng cho hệ thống quản lý nhân sự tập đoàn.',
    'Chuyên viên phân tích nghiệp vụ sắc sảo trong việc mô hình hóa quy trình và kiểm soát phạm vi dự án.',
    'https://facebook.com/hapn.cv071', 'https://github.com/hapn-dev071', 1
),
(
    'CV2026-072', 'Hoàng Văn Toàn', 'Nam', '2004-12-06', 'Product Owner (Tech)', 'Phân tích Nghiệp vụ',
    1.5, 'Fresher', 'Đại học Bách khoa - ĐH Đà Nẵng (DUT)',
    'toanhv.072@techcv.vn', '0957188848', 'Ninh Kiều, Cần Thơ', 'sv72.png',
    'Product Roadmap, Scrum, User Stories, SQL, Analytics',
    'Dẫn dắt lộ trình phát triển sản phẩm cổng việc làm CNTT đạt mốc 100.000 ứng viên đăng ký sau 1 năm.',
    'Product Owner có nền tảng kỹ thuật vững kết hợp tư duy tăng trưởng sản phẩm dựa trên dữ liệu.',
    'https://facebook.com/toanhv.cv072', 'https://github.com/toanhv-dev072', 1
),
(
    'CV2026-073', 'Hoàng Lan Anh', 'Nữ', '2003-01-13', 'Automation QA Engineer', 'Đảm bảo Chất lượng',
    3.0, 'Mid-level', 'Học viện Công nghệ Bưu chính Viễn thông (PTIT)',
    'anhhl.073@techcv.vn', '0958190082', 'Cầu Giấy, Hà Nội', 'sv73.png',
    'Playwright, Cypress, Selenium, TypeScript, Postman, SQL',
    'Xây dựng framework kiểm thử tự động hồi quy chạy hàng đêm phát hiện sớm 90% lỗi trước khi phát hành.',
    'Kỹ sư kiểm thử tự động thành thạo kiểm thử giao diện E2E, kiểm thử API và tích hợp CI/CD.',
    'https://facebook.com/anhhl.cv073', 'https://github.com/anhhl-dev073', 2
),
(
    'CV2026-074', 'Vũ Quốc Khánh', 'Nam', '2001-02-20', 'Performance & API Tester', 'Đảm bảo Chất lượng',
    4.5, 'Senior', 'Đại học Bách khoa Hà Nội (HUST)',
    'khanhvq.074@techcv.vn', '0959191316', 'Đống Đa, Hà Nội', 'sv74.png',
    'JMeter, k6, Postman, SQL, Test Strategy, Bug Tracking',
    'Thực hiện kiểm thử chịu tải 10.000 người dùng đồng thời và tối ưu điểm nghẽn API trước sự kiện ra mắt.',
    'Chuyên viên kiểm thử hiệu năng và đảm bảo chất lượng phần mềm cẩn trọng, giàu kinh nghiệm quy trình QA.',
    'https://facebook.com/khanhvq.cv074', 'https://github.com/khanhvq-dev074', 1
),
(
    'CV2026-075', 'Đặng Thái Sơn', 'Nam', '2005-03-27', 'PHP Laravel Backend Developer', 'Phát triển Phần mềm',
    1.0, 'Fresher', 'Trường Đại học Công nghệ - ĐHQGHN (UET)',
    'sondt.075@techcv.vn', '0960192550', 'Hà Đông, Hà Nội', 'sv75.png',
    'PHP, Laravel, MySQL, Redis, RESTful API, Git',
    'Phát triển hệ thống CRM và cổng quản trị doanh nghiệp bằng Laravel, tối ưu truy vấn giảm 40% tải máy chủ.',
    'Lập trình viên PHP chuyên sâu kiến trúc MVC, bảo mật ứng dụng Web và thiết kế cơ sở dữ liệu quan hệ.',
    'https://facebook.com/sondt.cv075', 'https://github.com/sondt-dev075', 1
),
(
    'CV2026-076', 'Vũ Ngọc Hân', 'Nữ', '2003-04-07', 'Node.js & Express Engineer', 'Phát triển Phần mềm',
    2.5, 'Junior', 'Đại học FPT (FPT University)',
    'hanvn.076@techcv.vn', '0961193784', 'Thanh Xuân, Hà Nội', 'sv76.png',
    'Node.js, Express, TypeScript, MongoDB, MySQL, Docker',
    'Xây dựng hệ thống Backend API phục vụ ứng dụng đặt lịch và thương mại điện tử với trên 30.000 người dùng.',
    'Kỹ sư Back-end Node.js chú trọng code sạch, xử lý bất đồng bộ hiệu quả và tối ưu tốc độ phản hồi API.',
    'https://facebook.com/hanvn.cv076', 'https://github.com/hanvn-dev076', 2
),
(
    'CV2026-077', 'Bùi Việt Hoàng', 'Nam', '2002-05-14', 'ReactJS Frontend Developer', 'Phát triển Phần mềm',
    4.0, 'Senior', 'Đại học Công nghiệp Hà Nội (HaUI)',
    'hoangbv.077@techcv.vn', '0962195018', 'Nam Từ Liêm, Hà Nội', 'sv77.png',
    'ReactJS, TypeScript, Redux, TailwindCSS, HTML5, CSS3',
    'Hiện thực hóa giao diện Dashboard phân tích thời gian thực chuẩn Responsive tương thích đa trình duyệt.',
    'Lập trình viên Front-end sáng tạo, am hiểu tối ưu hiệu năng render React và trải nghiệm người dùng hiện đại.',
    'https://facebook.com/hoangbv.cv077', 'https://github.com/hoangbv-dev077', 1
),
(
    'CV2026-078', 'Đặng Tú Anh', 'Nữ', '1999-06-21', 'Vue.js & Nuxt.js Developer', 'Phát triển Phần mềm',
    6.0, 'Tech Lead', 'Học viện Kỹ thuật Mật mã (ACT)',
    'anhdt.078@techcv.vn', '0963196252', 'Hai Bà Trưng, Hà Nội', 'sv78.png',
    'VueJS, Nuxt.js, JavaScript ES6, Pinia, SCSS, Vite',
    'Xây dựng hệ thống cổng thông tin tuyển dụng và quản lý học trực tuyến tốc độ tải trang dưới 1 giây.',
    'Kỹ sư giao diện chuyên hệ sinh thái Vue/Nuxt với tư duy tổ chức Component tái sử dụng cao.',
    'https://facebook.com/anhdt.cv078', 'https://github.com/anhdt-dev078', 1
),
(
    'CV2026-079', 'Đỗ Hữu Tín', 'Nam', '2004-07-01', 'Java Spring Cloud Developer', 'Phát triển Phần mềm',
    2.0, 'Junior', 'Đại học Giao thông Vận tải (UTC)',
    'tindh.079@techcv.vn', '0964197486', 'Quận 1, TP.HCM', 'sv79.png',
    'Java, Spring Boot, Spring Cloud, MySQL, Kafka, Docker',
    'Tham gia phát triển kiến trúc Microservices cho hệ thống ngân hàng lõi và cổng thanh toán trực tuyến.',
    'Lập trình viên Java vững nền tảng OOP, lập trình đa luồng và xử lý giao dịch phân tán tin cậy.',
    'https://facebook.com/tindh.cv079', 'https://github.com/tindh-dev079', 2
),
(
    'CV2026-080', 'Ngô Đình Phong', 'Nam', '2002-08-08', '.NET Core & C# Engineer', 'Phát triển Phần mềm',
    3.5, 'Mid-level', 'Đại học Kinh tế Quốc dân (NEU)',
    'phongnd.080@techcv.vn', '0965198720', 'TP. Thủ Đức, TP.HCM', 'sv80.png',
    'C#, .NET Core, ASP.NET, SQL Server, Entity Framework, Azure',
    'Xây dựng phần mềm quản trị nhân sự HRM và kế toán doanh nghiệp triển khai cho hơn 50 công ty.',
    'Kỹ sư phần mềm hệ sinh thái Microsoft .NET, thành thạo tối ưu Stored Procedure và kiến trúc Clean Architecture.',
    'https://facebook.com/phongnd.cv080', 'https://github.com/phongnd-dev080', 1
),
(
    'CV2026-081', 'Bùi Quỳnh Chi', 'Nữ', '2001-09-15', 'Full-stack MERN Developer', 'Phát triển Phần mềm',
    5.0, 'Senior', 'Đại học Công nghệ Thông tin - ĐHQG TP.HCM (UIT)',
    'chibq.081@techcv.vn', '0966199954', 'Quận Bình Thạnh, TP.HCM', 'sv81.png',
    'MongoDB, Express, ReactJS, Node.js, TypeScript, AWS',
    'Đảm nhận toàn trình từ thiết kế giao diện đến triển khai API và CI/CD cho sản phẩm SaaS quản lý công việc.',
    'Lập trình viên Full-stack linh hoạt, chủ động giải quyết vấn đề xuyên suốt Front-end và Back-end.',
    'https://facebook.com/chibq.cv081', 'https://github.com/chibq-dev081', 1
),
(
    'CV2026-082', 'Dương Văn Khôi', 'Nam', '2004-10-22', 'Angular Enterprise Developer', 'Phát triển Phần mềm',
    1.5, 'Fresher', 'Đại học Bách khoa TP.HCM (HCMUT)',
    'khoidv.082@techcv.vn', '0967201188', 'Hải Châu, Đà Nẵng', 'sv82.png',
    'Angular, TypeScript, RxJS, NgRx, HTML5, CSS3, REST API',
    'Phát triển hệ thống quản lý chuỗi cung ứng và kho vận quy mô lớn với giao diện bảng dữ liệu thời gian thực.',
    'Kỹ sư Front-end chuyên sâu Angular, lập trình phản ứng RxJS và kiểm thử đơn vị Unit Test.',
    'https://facebook.com/khoidv.cv082', 'https://github.com/khoidv-dev082', 2
),
(
    'CV2026-083', 'Đỗ Gia Hân', 'Nữ', '2003-11-02', 'Flutter Cross-platform Developer', 'Phát triển Phần mềm',
    3.0, 'Mid-level', 'Đại học Sư phạm Kỹ thuật TP.HCM (HCMUTE)',
    'handg.083@techcv.vn', '0968202422', 'Ngô Quyền, Hải Phòng', 'sv83.png',
    'Flutter, Dart, Bloc, Firebase, SQLite, REST API',
    'Phát triển ứng dụng học ngoại ngữ và quản lý tài chính cá nhân đạt 4.8 sao trên Google Play.',
    'Lập trình viên Mobile đam mê xây dựng giao diện mượt mà trên cả Android và iOS từ một mã nguồn chung.',
    'https://facebook.com/handg.cv083', 'https://github.com/handg-dev083', 1
),
(
    'CV2026-084', 'Phan Minh Nhật', 'Nam', '2001-12-09', 'Python FastAPI Backend Developer', 'Phát triển Phần mềm',
    4.5, 'Senior', 'Đại học Bách khoa - ĐH Đà Nẵng (DUT)',
    'nhatpm.084@techcv.vn', '0969203656', 'Ninh Kiều, Cần Thơ', 'sv84.png',
    'Python, FastAPI, PostgreSQL, SQLAlchemy, Redis, Docker',
    'Thiết kế hệ thống API hiệu năng cao tích hợp mô hình AI gợi ý hồ sơ ứng viên theo từ khóa kỹ năng.',
    'Kỹ sư Back-end Python chú trọng tự động hóa tài liệu OpenAPI, hiệu năng bất đồng bộ và chất lượng mã.',
    'https://facebook.com/nhatpm.cv084', 'https://github.com/nhatpm-dev084', 1
),
(
    'CV2026-085', 'Trịnh Gia Hưng', 'Nam', '2005-01-16', 'SOC Security Analyst', 'An toàn Thông tin',
    1.0, 'Fresher', 'Học viện Công nghệ Bưu chính Viễn thông (PTIT)',
    'hungtg.085@techcv.vn', '0970204890', 'Cầu Giấy, Hà Nội', 'sv85.png',
    'SIEM, Splunk, Threat Hunting, Wireshark, Linux, Python',
    'Giám sát an ninh mạng 24/7, phát hiện và ứng cứu kịp thời hơn 120 sự cố tấn công Web/DDoS.',
    'Chuyên viên giám sát và phản ứng sự cố an toàn thông tin có tư duy phân tích log sắc bén.',
    'https://facebook.com/hungtg.cv085', 'https://github.com/hungtg-dev085', 2
),
(
    'CV2026-086', 'Nguyễn Hồng Nhung', 'Nữ', '2003-02-23', 'Cloud Security Engineer', 'An toàn Thông tin',
    2.5, 'Junior', 'Đại học Bách khoa Hà Nội (HUST)',
    'nhungnh.086@techcv.vn', '0971206124', 'Đống Đa, Hà Nội', 'sv86.png',
    'AWS Security, IAM, WAF, DevSecOps, Docker, OWASP',
    'Thiết lập quy trình quét lỗ hổng tự động SAST/DAST trong pipeline CI/CD cho 25 dịch vụ Cloud.',
    'Kỹ sư bảo mật đám mây giàu kinh nghiệm đánh giá cấu hình hạ tầng và phòng chống tấn công ứng dụng Web.',
    'https://facebook.com/nhungnh.cv086', 'https://github.com/nhungnh-dev086', 1
),
(
    'CV2026-087', 'Tạ Quang Huy', 'Nam', '2002-03-03', 'Network & Firewall Engineer', 'An toàn Thông tin',
    4.0, 'Senior', 'Trường Đại học Công nghệ - ĐHQGHN (UET)',
    'huytq.087@techcv.vn', '0972207358', 'Hà Đông, Hà Nội', 'sv87.png',
    'Cisco, Fortinet, VPN, Linux, TCP/IP, IDS/IPS, Bash',
    'Thiết kế và vận hành hạ tầng mạng doanh nghiệp đa chi nhánh đảm bảo bảo mật phân vùng VLAN/DMZ.',
    'Kỹ sư mạng và an ninh hệ thống nắm vững giao thức mạng và tối ưu băng thông đường truyền.',
    'https://facebook.com/huytq.cv087', 'https://github.com/huytq-dev087', 1
),
(
    'CV2026-088', 'Trần Thanh Thảo', 'Nữ', '1999-04-10', 'Computer Vision Engineer', 'Trí tuệ Nhân tạo & Dữ liệu',
    6.0, 'Tech Lead', 'Đại học FPT (FPT University)',
    'thaott.088@techcv.vn', '0973208592', 'Thanh Xuân, Hà Nội', 'sv88.png',
    'Python, OpenCV, PyTorch, YOLO, OCR, FastAPI, Docker',
    'Phát triển hệ thống trích xuất thông tin tự động từ ảnh CV/CCCD bằng công nghệ OCR đạt độ chính xác 96%.',
    'Kỹ sư Thị giác máy tính tập trung tối ưu mô hình học sâu chạy thời gian thực trên Edge và Cloud.',
    'https://facebook.com/thaott.cv088', 'https://github.com/thaott-dev088', 2
),
(
    'CV2026-089', 'Mai Đức Thịnh', 'Nam', '2004-05-17', 'Data Engineer (Big Data)', 'Trí tuệ Nhân tạo & Dữ liệu',
    2.0, 'Junior', 'Đại học Công nghiệp Hà Nội (HaUI)',
    'thinhmd.089@techcv.vn', '0974209826', 'Nam Từ Liêm, Hà Nội', 'sv89.png',
    'Python, Apache Spark, Airflow, SQL, Kafka, Snowflake',
    'Xây dựng đường ống ETL xử lý hơn 50 triệu bản ghi dữ liệu hành vi người dùng mỗi ngày.',
    'Kỹ sư dữ liệu chuyên thiết kế Data Warehouse/Data Lake phục vụ báo cáo phân tích kinh doanh.',
    'https://facebook.com/thinhmd.cv089', 'https://github.com/thinhmd-dev089', 1
),
(
    'CV2026-090', 'Cao Tuấn Kiệt', 'Nam', '2002-06-24', 'MLOps & AI Platform Engineer', 'Trí tuệ Nhân tạo & Dữ liệu',
    3.5, 'Mid-level', 'Học viện Kỹ thuật Mật mã (ACT)',
    'kietct.090@techcv.vn', '0975211060', 'Hai Bà Trưng, Hà Nội', 'sv90.png',
    'Python, MLflow, Kubernetes, Docker, FastAPI, AWS',
    'Tự động hóa quy trình huấn luyện, đóng gói và giám sát 15 mô hình học máy trong môi trường Production.',
    'Kỹ sư MLOps kết hợp kỹ năng phần mềm và hạ tầng giúp đưa mô hình AI vận hành ổn định quy mô lớn.',
    'https://facebook.com/kietct.cv090', 'https://github.com/kietct-dev090', 1
),
(
    'CV2026-091', 'Lê Kiều Oanh', 'Nữ', '2001-07-04', 'BI & Data Visualization Analyst', 'Trí tuệ Nhân tạo & Dữ liệu',
    5.0, 'Senior', 'Đại học Giao thông Vận tải (UTC)',
    'oanhlk.091@techcv.vn', '0976212294', 'Quận 1, TP.HCM', 'sv91.png',
    'SQL, PowerBI, Tableau, Python, Excel, Data Modeling',
    'Xây dựng hệ thống báo cáo KPI nhân sự và doanh thu giúp ban lãnh đạo rút ngắn 60% thời gian tổng hợp.',
    'Chuyên viên phân tích dữ liệu có tư duy trực quan sắc bén, chuyển hóa số liệu thành hành động cụ thể.',
    'https://facebook.com/oanhlk.cv091', 'https://github.com/oanhlk-dev091', 2
),
(
    'CV2026-092', 'Lương Văn Tùng', 'Nam', '2004-08-11', 'Site Reliability Engineer (SRE)', 'Hạ tầng & Đám mây',
    1.5, 'Fresher', 'Đại học Kinh tế Quốc dân (NEU)',
    'tunglv.092@techcv.vn', '0977213528', 'TP. Thủ Đức, TP.HCM', 'sv92.png',
    'Linux, Kubernetes, Terraform, Prometheus, Grafana, Go',
    'Thiết lập hệ thống giám sát cảnh báo tự động giúp nâng thời gian hoạt động hệ thống lên 99.95%.',
    'Kỹ sư độ tin cậy hệ thống đam mê tự động hóa vận hành, tối ưu hiệu năng và xử lý sự cố nhanh.',
    'https://facebook.com/tunglv.cv092', 'https://github.com/tunglv-dev092', 1
),
(
    'CV2026-093', 'Phạm Ánh Dương', 'Nữ', '2003-09-18', 'DevOps CI/CD Specialist', 'Hạ tầng & Đám mây',
    3.0, 'Mid-level', 'Đại học Công nghệ Thông tin - ĐHQG TP.HCM (UIT)',
    'duongpa.093@techcv.vn', '0978214762', 'Quận Bình Thạnh, TP.HCM', 'sv93.png',
    'GitLab CI, GitHub Actions, Docker, Ansible, Nginx, AWS',
    'Chuẩn hóa quy trình triển khai Zero-downtime cho đội ngũ 40 lập trình viên trên môi trường Kubernetes.',
    'Chuyên viên DevOps thành thạo hạ tầng dưới dạng mã (IaC) và tối ưu chi phí máy chủ đám mây.',
    'https://facebook.com/duongpa.cv093', 'https://github.com/duongpa-dev093', 1
),
(
    'CV2026-094', 'Nguyễn Tiến Dũng', 'Nam', '2001-10-25', 'UI/UX Product Designer', 'Thiết kế Sản phẩm',
    4.5, 'Senior', 'Đại học Bách khoa TP.HCM (HCMUT)',
    'dungnt.094@techcv.vn', '0979215996', 'Hải Châu, Đà Nẵng', 'sv94.png',
    'Figma, Design System, Wireframe, Prototype, HTML5, CSS3',
    'Thiết kế lại trải nghiệm cổng tra cứu hồ sơ và đặt lịch trực tuyến giúp tăng 42% tỷ lệ hoàn thành biểu mẫu.',
    'Nhà thiết kế sản phẩm lấy người dùng làm trung tâm, có khả năng phối hợp trực tiếp với kỹ sư Front-end.',
    'https://facebook.com/dungnt.cv094', 'https://github.com/dungnt-dev094', 2
),
(
    'CV2026-095', 'Trần Hữu Lộc', 'Nam', '2005-11-05', 'UX Researcher & Interaction Designer', 'Thiết kế Sản phẩm',
    1.0, 'Fresher', 'Đại học Sư phạm Kỹ thuật TP.HCM (HCMUTE)',
    'locth.095@techcv.vn', '0980217230', 'Ngô Quyền, Hải Phòng', 'sv95.png',
    'User Testing, Figma, Maze, Journey Map, Accessibility',
    'Thực hiện hơn 30 buổi phỏng vấn người dùng và kiểm thử khả dụng cho các ứng dụng Fintech & EdTech.',
    'Chuyên viên nghiên cứu trải nghiệm người dùng chú trọng tính dễ sử dụng và chuẩn tiếp cận WCAG.',
    'https://facebook.com/locth.cv095', 'https://github.com/locth-dev095', 1
),
(
    'CV2026-096', 'Hoàng Phương Linh', 'Nữ', '2003-12-12', 'Business Analyst (HRM & ERP)', 'Phân tích Nghiệp vụ',
    2.5, 'Junior', 'Đại học Bách khoa - ĐH Đà Nẵng (DUT)',
    'linhhp.096@techcv.vn', '0981218464', 'Ninh Kiều, Cần Thơ', 'sv96.png',
    'SRS, UML, BPMN, SQL, Figma, Jira, Agile/Scrum',
    'Khảo sát nghiệp vụ và đặc tả chi tiết hơn 150 màn hình chức năng cho hệ thống quản lý nhân sự tập đoàn.',
    'Chuyên viên phân tích nghiệp vụ sắc sảo trong việc mô hình hóa quy trình và kiểm soát phạm vi dự án.',
    'https://facebook.com/linhhp.cv096', 'https://github.com/linhhp-dev096', 1
),
(
    'CV2026-097', 'Lê Anh Khoa', 'Nam', '2002-01-19', 'Product Owner (Tech)', 'Phân tích Nghiệp vụ',
    4.0, 'Senior', 'Học viện Công nghệ Bưu chính Viễn thông (PTIT)',
    'khoala.097@techcv.vn', '0982219698', 'Cầu Giấy, Hà Nội', 'sv97.png',
    'Product Roadmap, Scrum, User Stories, SQL, Analytics',
    'Dẫn dắt lộ trình phát triển sản phẩm cổng việc làm CNTT đạt mốc 100.000 ứng viên đăng ký sau 1 năm.',
    'Product Owner có nền tảng kỹ thuật vững kết hợp tư duy tăng trưởng sản phẩm dựa trên dữ liệu.',
    'https://facebook.com/khoala.cv097', 'https://github.com/khoala-dev097', 2
),
(
    'CV2026-098', 'Vũ Hoài An', 'Nữ', '1999-02-26', 'Automation QA Engineer', 'Đảm bảo Chất lượng',
    6.0, 'Tech Lead', 'Đại học Bách khoa Hà Nội (HUST)',
    'anvh.098@techcv.vn', '0983220932', 'Đống Đa, Hà Nội', 'sv98.png',
    'Playwright, Cypress, Selenium, TypeScript, Postman, SQL',
    'Xây dựng framework kiểm thử tự động hồi quy chạy hàng đêm phát hiện sớm 90% lỗi trước khi phát hành.',
    'Kỹ sư kiểm thử tự động thành thạo kiểm thử giao diện E2E, kiểm thử API và tích hợp CI/CD.',
    'https://facebook.com/anvh.cv098', 'https://github.com/anvh-dev098', 1
),
(
    'CV2026-099', 'Phạm Gia Bảo', 'Nam', '2004-03-06', 'Performance & API Tester', 'Đảm bảo Chất lượng',
    2.0, 'Junior', 'Trường Đại học Công nghệ - ĐHQGHN (UET)',
    'baopg.099@techcv.vn', '0984222166', 'Hà Đông, Hà Nội', 'sv99.png',
    'JMeter, k6, Postman, SQL, Test Strategy, Bug Tracking',
    'Thực hiện kiểm thử chịu tải 10.000 người dùng đồng thời và tối ưu điểm nghẽn API trước sự kiện ra mắt.',
    'Chuyên viên kiểm thử hiệu năng và đảm bảo chất lượng phần mềm cẩn trọng, giàu kinh nghiệm quy trình QA.',
    'https://facebook.com/baopg.cv099', 'https://github.com/baopg-dev099', 1
),
(
    'CV2026-100', 'Đặng Mỹ Linh', 'Nữ', '2002-04-13', 'PHP Laravel Backend Developer', 'Phát triển Phần mềm',
    3.5, 'Mid-level', 'Đại học FPT (FPT University)',
    'linhdm.100@techcv.vn', '0985223400', 'Thanh Xuân, Hà Nội', 'sv100.png',
    'PHP, Laravel, MySQL, Redis, RESTful API, Git',
    'Phát triển hệ thống CRM và cổng quản trị doanh nghiệp bằng Laravel, tối ưu truy vấn giảm 40% tải máy chủ.',
    'Lập trình viên PHP chuyên sâu kiến trúc MVC, bảo mật ứng dụng Web và thiết kế cơ sở dữ liệu quan hệ.',
    'https://facebook.com/linhdm.cv100', 'https://github.com/linhdm-dev100', 2
);
