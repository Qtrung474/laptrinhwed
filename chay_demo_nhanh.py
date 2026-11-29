#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TRÌNH CHẠY DEMO NHANH - WEBSITE QUẢN LÝ HỒ SƠ NHÂN SỰ & ỨNG VIÊN (CV MANAGEMENT)
Nhóm thực hiện: N10-N9 (Trịnh Quốc Trung, Tăng Thanh Tú, Nguyễn Đức Anh, Phạm Quốc Anh - Lớp D25TXCN09-B)
"""

import email.parser
import email.policy
import html
import http.cookies
import json
import math
import os
import sqlite3
import sys
import time
import urllib.parse
from http.server import BaseHTTPRequestHandler, HTTPServer, ThreadingHTTPServer

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
APP_DIR = os.path.join(BASE_DIR, "student-profile-app")
DB_PATH = os.path.join(BASE_DIR, "demo_cv_preview.sqlite3")
SESSIONS = {}

SAMPLE_CANDIDATES = [
    ("CV2026-001", "Trịnh Quốc Trung", "Nam", "2006-04-20", "Full-stack Web Developer", "Phát triển Phần mềm", 3.5, "Mid-level",
     "Kỹ sư CNTT - Học viện Công nghệ Bưu chính Viễn thông (PTIT)", "trungtq.b25dtcn263@stu.ptit.edu.vn", "0912345263", "Cầu Giấy, Hà Nội", "sv1.png",
     "PHP, MySQL, Laravel, JavaScript, ReactJS, Docker",
     "Chủ trì phát triển hệ thống Quản lý Hồ sơ Nhân sự trực tuyến; Tối ưu truy vấn MySQL giảm 45% thời gian phản hồi API.",
     "Lập trình viên Full-stack có tư duy kiến trúc hệ thống vững chắc, thành thạo thiết kế CSDL quan hệ và phát triển RESTful API bảo mật cao.",
     "https://facebook.com/trinhquoctrung.ptit", "https://github.com/quoctrung-ptit"),
    ("CV2026-002", "Tăng Thanh Tú", "Nam", "2007-10-18", "Front-end & UI/UX Engineer", "Phát triển Phần mềm", 2.5, "Junior",
     "Kỹ sư CNTT - Học viện Công nghệ Bưu chính Viễn thông (PTIT)", "tutt.b25dtcn281@stu.ptit.edu.vn", "0987654281", "Đống Đa, Hà Nội", "sv3.png",
     "HTML5, CSS3, JavaScript ES6, ReactJS, TailwindCSS, Figma",
     "Thiết kế Design System và xây dựng giao diện Responsive cho hơn 15 dự án Web doanh nghiệp và cổng thông tin nhân sự.",
     "Kỹ sư Front-end đam mê tối ưu trải nghiệm người dùng (UI/UX), chuyên sâu về CSS Grid/Flexbox và tương tác bất đồng bộ Fetch API.",
     "https://facebook.com/tangthanhtu.ptit", "https://github.com/thanhtu-ui"),
    ("CV2026-003", "Nguyễn Đức Anh", "Nam", "2007-04-17", "Back-end & Security Engineer", "An toàn Thông tin", 2.5, "Junior",
     "Kỹ sư CNTT - Học viện Công nghệ Bưu chính Viễn thông (PTIT)", "anhnd.b25dtcn220@stu.ptit.edu.vn", "0903456220", "Hà Đông, Hà Nội", "sv5.png",
     "PHP, Node.js, MySQL, OWASP Security, Linux, Git",
     "Xây dựng module xác thực người dùng (Session/Cookie, Bcrypt, CSRF) và kiểm thử bảo mật chống SQL Injection/XSS.",
     "Kỹ sư Back-end chú trọng hiệu năng và an toàn dữ liệu, có kinh nghiệm bảo vệ hệ thống Web và kiểm thử tự động.",
     "https://facebook.com/nguyenducanh.ptit", "https://github.com/ducanh-sec"),
    ("CV2026-004", "Phạm Quốc Anh", "Nam", "2007-07-15", "QA & DevOps Engineer", "Đảm bảo Chất lượng", 2.0, "Junior",
     "Kỹ sư CNTT - Học viện Công nghệ Bưu chính Viễn thông (PTIT)", "anhpq.b25dtcn222@stu.ptit.edu.vn", "0915678222", "Cầu Giấy, Hà Nội", "sv11.png",
     "PHP, MySQL, Selenium, Postman, Docker, Git",
     "Xây dựng kịch bản kiểm thử toàn diện CRUD/Search/Upload ảnh cho cổng hồ sơ nhân sự và triển khai môi trường chạy ổn định.",
     "Kỹ sư kiểm thử & vận hành hệ thống tỉ mỉ, có thế mạnh về kiểm thử tự động, tối ưu quy trình quản lý dữ liệu và trải nghiệm người dùng.",
     "https://facebook.com/phamquocanh.ptit", "https://github.com/quocanh-ptit"),
    ("CV2026-005", "Phạm Thu Hà", "Nữ", "2004-01-19", "AI & Data Engineer", "Trí tuệ Nhân tạo & Dữ liệu", 4.0, "Senior",
     "Thạc sĩ Khoa học Máy tính - PTIT", "hapt.data@ptit-tech.vn", "0978123404", "Thanh Xuân, Hà Nội", "sv4.png",
     "Python, Machine Learning, SQL, TensorFlow, PowerBI",
     "Xây dựng mô hình gợi ý ứng viên tự động dựa trên phân tích hồ sơ CV và từ khóa kỹ năng chuyên môn.",
     "Chuyên gia Kỹ thuật Dữ liệu & AI với 4 năm kinh nghiệm triển khai các bài toán xử lý ngôn ngữ tự nhiên và phân tích dữ liệu nhân sự.",
     "https://facebook.com/thuha.ai", "https://github.com/hapt-ai"),
    ("CV2026-006", "Trần Khánh Linh", "Nữ", "2005-07-22", "Product Designer (UI/UX)", "Thiết kế Sản phẩm", 2.0, "Junior",
     "Cử nhân Công nghệ Đa phương tiện - PTIT", "linhtk.design@ptit-tech.vn", "0934567805", "Ba Đình, Hà Nội", "sv2.png",
     "Figma, UI/UX Research, Prototyping, HTML5, CSS3",
     "Thiết kế giao diện cổng tuyển dụng và hệ thống đánh giá năng lực nhân sự đạt giải thưởng sáng tạo trẻ.",
     "Nhà thiết kế sản phẩm số có khả năng kết hợp nghiên cứu hành vi người dùng với kỹ năng hiện thực hóa giao diện HTML/CSS.",
     "https://facebook.com/khanhlinh.ux", "https://github.com/linhtk-ux"),
    ("CV2026-007", "Đỗ Ngọc Mai", "Nữ", "2004-09-12", "IT Business Analyst (BA)", "Phân tích Nghiệp vụ", 3.0, "Mid-level",
     "Kỹ sư Hệ thống Thông tin - PTIT", "maidn.ba@ptit-tech.vn", "0965432106", "Cầu Giấy, Hà Nội", "sv6.png",
     "Business Analysis, SQL, UML, BPMN, Jira, Agile/Scrum",
     "Phân tích yêu cầu nghiệp vụ và thiết kế CSDL cho 8 hệ thống ERP và Quản trị Nguồn nhân lực (HRM).",
     "Business Analyst có thế mạnh chuẩn hóa quy trình nghiệp vụ, viết tài liệu SRS/PRD chi tiết và kết nối hiệu quả giữa khách hàng với đội ngũ kỹ thuật.",
     "https://facebook.com/ngocmai.ba", "https://github.com/maidn-ba"),
    ("CV2026-008", "Hoàng Gia Bảo", "Nam", "2003-04-04", "DevOps & Cloud Architect", "Hạ tầng & Đám mây", 4.5, "Senior",
     "Kỹ sư Công nghệ Thông tin - PTIT", "baohg.devops@ptit-tech.vn", "0945678907", "Nam Từ Liêm, Hà Nội", "sv7.png",
     "Docker, Kubernetes, AWS, CI/CD, Linux, Nginx, MySQL",
     "Vận hành hạ tầng Cloud phục vụ hơn 500.000 người dùng; Tự động hóa quy trình CI/CD rút ngắn 70% thời gian triển khai.",
     "Kỹ sư DevOps dày dạn kinh nghiệm về kiến trúc Microservices, tự động hóa hạ tầng và đảm bảo độ sẵn sàng cao (99.9%).",
     "https://facebook.com/giabao.cloud", "https://github.com/baohg-devops"),
    ("CV2026-009", "Bùi Phương Thảo", "Nữ", "2005-12-25", "QA / Automation Tester", "Đảm bảo Chất lượng", 2.0, "Junior",
     "Kỹ sư Phần mềm - PTIT", "thaobp.qa@ptit-tech.vn", "0923456708", "Hà Đông, Hà Nội", "sv8.png",
     "Selenium, Playwright, Postman, SQL, Python, Test Plan",
     "Xây dựng bộ kịch bản kiểm thử tự động cho các hệ thống Web thương mại điện tử và cổng quản trị nhân sự.",
     "Chuyên viên Kiểm thử Phần mềm tỉ mỉ, nắm vững quy trình kiểm thử hộp đen/hộp trắng và tự động hóa kiểm thử giao diện Web.",
     "https://facebook.com/phuongthao.qa", "https://github.com/thaobp-qa"),
    ("CV2026-010", "Đặng Quốc Huy", "Nam", "2004-08-17", "Java Backend Developer", "Phát triển Phần mềm", 3.0, "Mid-level",
     "Kỹ sư Công nghệ Thông tin - PTIT", "huydq.java@ptit-tech.vn", "0918765409", "Hoàng Mai, Hà Nội", "sv9.png",
     "Java, Spring Boot, MySQL, Redis, Microservices, Git",
     "Phát triển hệ thống thanh toán và quản lý hồ sơ khách hàng cho các ngân hàng số tại Việt Nam.",
     "Lập trình viên Back-end chuyên sâu hệ sinh thái Java/Spring và tối ưu hóa giao dịch cơ sở dữ liệu quy mô lớn.",
     "https://facebook.com/quochuy.java", "https://github.com/huydq-java"),
    ("CV2026-011", "Ngô Thanh Tâm", "Nữ", "2005-02-14", "Data Analyst / BI Developer", "Trí tuệ Nhân tạo & Dữ liệu", 1.5, "Fresher",
     "Kỹ sư Khoa học Dữ liệu - PTIT", "tamnt.bi@ptit-tech.vn", "0971234510", "Tây Hồ, Hà Nội", "sv10.png",
     "SQL, Python, Pandas, Chart.js, Tableau, Excel VBA",
     "Xây dựng hệ thống Dashboard báo cáo biến động nhân sự và đánh giá hiệu suất tuyển dụng theo thời gian thực.",
     "Chuyên viên Phân tích Dữ liệu trẻ giàu nhiệt huyết, có khả năng biến dữ liệu thô thành các biểu đồ trực quan hỗ trợ ra quyết định.",
     "https://facebook.com/thanhtam.bi", "https://github.com/tamnt-bi"),
    ('CV2026-012', 'Nguyễn Hoàng Long', 'Nam', '2003-05-11', 'Mobile Flutter Developer', 'Phát triển Phần mềm', 3.5, 'Mid-level', 'Đại học Bách khoa Hà Nội (HUST)', 'longnh.flutter@techcv.vn', '0912445512', 'Hai Bà Trưng, Hà Nội', 'sv12.png', 'Flutter, Dart, Firebase, RESTful API, Clean Architecture, Git', 'Phát triển 6 ứng dụng đa nền tảng iOS/Android đạt hơn 200.000 lượt tải trên App Store và Google Play.', 'Kỹ sư Mobile chuyên sâu Flutter & tối ưu hiệu năng ứng dụng đa nền tảng, chú trọng trải nghiệm mượt mà 60fps.', 'https://facebook.com/hoanglong.flutter', 'https://github.com/longnh-flutter'),
    ('CV2026-013', 'Lê Minh Thư', 'Nữ', '2004-08-24', 'Frontend React & Next.js Developer', 'Phát triển Phần mềm', 2.5, 'Junior', 'Trường Đại học Công nghệ - ĐHQGHN (UET)', 'thulm.next@techcv.vn', '0988112213', 'Cầu Giấy, Hà Nội', 'sv13.png', 'ReactJS, Next.js, TypeScript, TailwindCSS, GraphQL, Jest', 'Xây dựng cổng thương mại điện tử SSR bằng Next.js giúp tăng 35% điểm SEO và tốc độ tải trang Core Web Vitals.', 'Lập trình viên Front-end chuyên sâu hệ sinh thái React/TypeScript và thiết kế giao diện thân thiện người dùng.', 'https://facebook.com/minhthu.react', 'https://github.com/thulm-next'),
    ('CV2026-014', 'Trần Quang Minh', 'Nam', '2002-11-03', 'Golang Backend Engineer', 'Phát triển Phần mềm', 4.5, 'Senior', 'Đại học Bách khoa TP.HCM (HCMUT)', 'minhtq.go@techcv.vn', '0909334414', 'Quận 10, TP.HCM', 'sv14.png', 'Golang, gRPC, Microservices, PostgreSQL, Kafka, Docker, K8s', 'Thiết kế hệ thống xử lý giao dịch thời gian thực chịu tải 25.000 request/giây cho nền tảng ví điện tử.', 'Kỹ sư Back-end Senior đam mê hệ thống phân tán hiệu năng cao, kiến trúc hướng sự kiện và tối ưu độ trễ.', 'https://facebook.com/quangminh.go', 'https://github.com/minhtq-go'),
    ('CV2026-015', 'Vũ Thảo Nguyên', 'Nữ', '2004-02-28', 'Cyber Security Pentester', 'An toàn Thông tin', 3.0, 'Mid-level', 'Học viện Kỹ thuật Mật mã (ACT)', 'nguyenvt.sec@techcv.vn', '0977556615', 'Thanh Xuân, Hà Nội', 'sv15.png', 'Pentest Web, Burp Suite, OWASP Top 10, Python, Kali Linux, SIEM', 'Thực hiện kiểm thử xâm nhập hơn 40 hệ thống ngân hàng và cổng dịch vụ công; đạt chứng chỉ CEH & eJPT.', 'Chuyên viên Kiểm thử Xâm nhập & Đánh giá lỗ hổng bảo mật Web/API, giàu kinh nghiệm tư vấn vá lỗi ứng dụng.', 'https://facebook.com/thaonguyen.sec', 'https://github.com/nguyenvt-sec'),
    ('CV2026-016', 'Đinh Tuấn Kiệt', 'Nam', '2003-09-14', 'Data Scientist (NLP & LLM)', 'Trí tuệ Nhân tạo & Dữ liệu', 3.5, 'Mid-level', 'Đại học Công nghệ Thông tin - ĐHQG TP.HCM (UIT)', 'kietdt.ai@techcv.vn', '0933778816', 'TP. Thủ Đức, TP.HCM', 'sv16.png', 'Python, PyTorch, LangChain, RAG, NLP, SQL, FastAPI', 'Triển khai hệ thống Chatbot AI tra cứu văn bản nội bộ và tự động chấm điểm CV ứng viên độ chính xác 92%.', 'Nhà khoa học dữ liệu chuyên về xử lý ngôn ngữ tự nhiên tiếng Việt và tích hợp mô hình ngôn ngữ lớn (LLM).', 'https://facebook.com/tuankiet.llm', 'https://github.com/kietdt-ai'),
    ('CV2026-017', 'Phan Hải Yến', 'Nữ', '2005-04-09', 'iOS Swift Developer', 'Phát triển Phần mềm', 2.0, 'Junior', 'Đại học FPT (FPT University)', 'yenph.ios@techcv.vn', '0966889917', 'Hòa Lạc, Hà Nội', 'sv17.png', 'Swift, SwiftUI, UIKit, CoreData, Combine, REST API, Xcode', 'Tham gia phát triển ứng dụng đặt lịch khám sức khỏe và quản lý hồ sơ bệnh án điện tử trên iOS.', 'Lập trình viên iOS tỉ mỉ, tuân thủ nghiêm ngặt Human Interface Guidelines của Apple và lập trình sạch.', 'https://facebook.com/haiyen.ios', 'https://github.com/yenph-ios'),
    ('CV2026-018', 'Bùi Mạnh Hùng', 'Nam', '2001-12-19', 'Cloud Solutions Architect', 'Hạ tầng & Đám mây', 5.5, 'Tech Lead', 'Học viện Công nghệ Bưu chính Viễn thông (PTIT)', 'hungbm.cloud@techcv.vn', '0919223318', 'Nam Từ Liêm, Hà Nội', 'sv18.png', 'AWS, Terraform, Kubernetes, Docker, Linux, CI/CD, Prometheus', 'Tư vấn chuyển đổi hạ tầng lên AWS cho 12 doanh nghiệp tài chính, giúp tiết kiệm 30% chi phí vận hành Cloud.', 'Kiến trúc sư Giải pháp Đám mây sở hữu chứng chỉ AWS Solutions Architect Professional và kinh nghiệm lãnh đạo kỹ thuật.', 'https://facebook.com/manhhung.aws', 'https://github.com/hungbm-cloud'),
    ('CV2026-019', 'Nguyễn Khánh Vân', 'Nữ', '2004-06-05', 'IT Project Manager / Scrum Master', 'Phân tích Nghiệp vụ', 3.5, 'Mid-level', 'Đại học Kinh tế Quốc dân (NEU)', 'vannk.pm@techcv.vn', '0982334419', 'Hoàn Kiếm, Hà Nội', 'sv19.png', 'Agile/Scrum, Jira, Confluence, Risk Management, SQL, Stakeholder', 'Điều phối thành công 10 dự án chuyển đổi số cho khối giáo dục và nhân sự với quy mô đội nhóm 15 thành viên.', 'Quản trị dự án CNTT giàu năng lượng, có khả năng điều phối tiến độ chuẩn xác và kết nối chặt chẽ giữa BA, Dev và QA.', 'https://facebook.com/khanhvan.pm', 'https://github.com/vannk-pm'),
    ('CV2026-020', 'Lý Gia Huy', 'Nam', '2004-10-27', 'Android Kotlin Developer', 'Phát triển Phần mềm', 2.5, 'Junior', 'Đại học Sư phạm Kỹ thuật TP.HCM (HCMUTE)', 'huylg.android@techcv.vn', '0938445520', 'Quận Bình Thạnh, TP.HCM', 'sv20.png', 'Kotlin, Jetpack Compose, Coroutines, Room DB, Retrofit, MVVM', 'Phát triển ứng dụng giao vận nội thành tích hợp bản đồ GPS thời gian thực phục vụ 15.000 tài xế.', 'Kỹ sư Android hiện đại thành thạo Kotlin và Jetpack Compose, tối ưu pin và xử lý dữ liệu offline mượt mà.', 'https://facebook.com/giahuy.kotlin', 'https://github.com/huylg-android'),
    ('CV2026-021', 'Đoàn Minh Châu', 'Nữ', '2005-03-16', 'UI/UX & Motion Designer', 'Thiết kế Sản phẩm', 1.5, 'Fresher', 'Đại học Công nghiệp Hà Nội (HaUI)', 'chaudm.design@techcv.vn', '0974556621', 'Bắc Từ Liêm, Hà Nội', 'sv21.png', 'Figma, Lottie, Adobe XD, Illustrator, CSS Animation, Design System', 'Xây dựng bộ nhận diện sản phẩm và thư viện component tương tác cho ứng dụng tuyển dụng sinh viên mới ra trường.', 'Nhà thiết kế giao diện trẻ sáng tạo, mạnh về thiết kế chuyển động (Micro-interaction) và trực quan hóa luồng người dùng.', 'https://facebook.com/minhchau.uiux', 'https://github.com/chaudm-ui'),
    ('CV2026-022', 'Trương Công Thành', 'Nam', '2002-07-08', 'Database Administrator (DBA)', 'Hạ tầng & Đám mây', 4.0, 'Senior', 'Đại học Bách khoa - ĐH Đà Nẵng (DUT)', 'thanhtc.dba@techcv.vn', '0905667722', 'Hải Châu, Đà Nẵng', 'sv22.png', 'MySQL, PostgreSQL, SQL Server, Oracle, Replication, Tuning, Bash', 'Quản trị cụm CSDL hơn 10TB, thiết lập cơ chế sao lưu tự động và phục hồi thảm họa (DR) với RPO dưới 5 phút.', 'Chuyên gia Quản trị Cơ sở dữ liệu dày dạn kinh nghiệm tối ưu chỉ mục (Index), phân vùng bảng và đảm bảo an toàn dữ liệu.', 'https://facebook.com/congthanh.dba', 'https://github.com/thanhtc-dba'),
    ('CV2026-023', 'Hồ Bảo Trâm', 'Nữ', '2004-01-30', 'Python / Django Full-stack Developer', 'Phát triển Phần mềm', 2.5, 'Junior', 'Đại học Giao thông Vận tải (UTC)', 'tramhb.py@techcv.vn', '0942778823', 'Đống Đa, Hà Nội', 'sv23.png', 'Python, Django, DRF, PostgreSQL, VueJS, Redis, Docker', 'Xây dựng nền tảng quản lý đào tạo trực tuyến (LMS) và hệ thống thi trắc nghiệm tự động cho 20.000 học viên.', 'Lập trình viên Full-stack Python có nền tảng thuật toán tốt, viết API chuẩn REST và tài liệu OpenAPI rõ ràng.', 'https://facebook.com/baotram.py', 'https://github.com/tramhb-django'),
    ('CV2026-024', 'Nguyễn Tấn Phát', 'Nam', '2003-11-22', 'Embedded & IoT Systems Engineer', 'An toàn Thông tin', 3.0, 'Mid-level', 'Học viện Công nghệ Bưu chính Viễn thông (PTIT)', 'phatnt.iot@techcv.vn', '0916889924', 'Hà Đông, Hà Nội', 'sv24.png', 'C/C++, Embedded Linux, MQTT, ESP32, Python, Security IoT, MySQL', 'Thiết kế hệ thống chấm công thông minh nhận diện thẻ NFC kết nối Web Dashboard theo thời gian thực qua giao thức MQTT.', 'Kỹ sư Hệ thống Nhúng & IoT đam mê kết nối thiết bị phần cứng với nền tảng Web quản trị tập trung an toàn.', 'https://facebook.com/tanphat.iot', 'https://github.com/phatnt-iot'),
    ('CV2026-025', 'Nguyễn Hoàng Minh', 'Nam', '2005-01-01', 'PHP Laravel Backend Developer', 'Phát triển Phần mềm', 1.0, 'Fresher', 'Học viện Công nghệ Bưu chính Viễn thông (PTIT)', 'minhnh.025@techcv.vn', '0910130850', 'Cầu Giấy, Hà Nội', 'sv25.png', 'PHP, Laravel, MySQL, Redis, RESTful API, Git', 'Phát triển hệ thống CRM và cổng quản trị doanh nghiệp bằng Laravel, tối ưu truy vấn giảm 40% tải máy chủ.', 'Lập trình viên PHP chuyên sâu kiến trúc MVC, bảo mật ứng dụng Web và thiết kế cơ sở dữ liệu quan hệ.', 'https://facebook.com/minhnh.cv025', 'https://github.com/minhnh-dev025'),
    ('CV2026-026', 'Nguyễn Thùy Linh', 'Nữ', '2003-02-08', 'Node.js & Express Engineer', 'Phát triển Phần mềm', 2.5, 'Junior', 'Đại học Bách khoa Hà Nội (HUST)', 'linhnt.026@techcv.vn', '0911132084', 'Đống Đa, Hà Nội', 'sv26.png', 'Node.js, Express, TypeScript, MongoDB, MySQL, Docker', 'Xây dựng hệ thống Backend API phục vụ ứng dụng đặt lịch và thương mại điện tử với trên 30.000 người dùng.', 'Kỹ sư Back-end Node.js chú trọng code sạch, xử lý bất đồng bộ hiệu quả và tối ưu tốc độ phản hồi API.', 'https://facebook.com/linhnt.cv026', 'https://github.com/linhnt-dev026'),
    ('CV2026-027', 'Trần Đức Thắng', 'Nam', '2002-03-15', 'ReactJS Frontend Developer', 'Phát triển Phần mềm', 4.0, 'Senior', 'Trường Đại học Công nghệ - ĐHQGHN (UET)', 'thangtd.027@techcv.vn', '0912133318', 'Hà Đông, Hà Nội', 'sv27.png', 'ReactJS, TypeScript, Redux, TailwindCSS, HTML5, CSS3', 'Hiện thực hóa giao diện Dashboard phân tích thời gian thực chuẩn Responsive tương thích đa trình duyệt.', 'Lập trình viên Front-end sáng tạo, am hiểu tối ưu hiệu năng render React và trải nghiệm người dùng hiện đại.', 'https://facebook.com/thangtd.cv027', 'https://github.com/thangtd-dev027'),
    ('CV2026-028', 'Trần Ngọc Ánh', 'Nữ', '1999-04-22', 'Vue.js & Nuxt.js Developer', 'Phát triển Phần mềm', 6.0, 'Tech Lead', 'Đại học FPT (FPT University)', 'anhtn.028@techcv.vn', '0913134552', 'Thanh Xuân, Hà Nội', 'sv28.png', 'VueJS, Nuxt.js, JavaScript ES6, Pinia, SCSS, Vite', 'Xây dựng hệ thống cổng thông tin tuyển dụng và quản lý học trực tuyến tốc độ tải trang dưới 1 giây.', 'Kỹ sư giao diện chuyên hệ sinh thái Vue/Nuxt với tư duy tổ chức Component tái sử dụng cao.', 'https://facebook.com/anhtn.cv028', 'https://github.com/anhtn-dev028'),
    ('CV2026-029', 'Lê Văn Hùng', 'Nam', '2004-05-02', 'Java Spring Cloud Developer', 'Phát triển Phần mềm', 2.0, 'Junior', 'Đại học Công nghiệp Hà Nội (HaUI)', 'hunglv.029@techcv.vn', '0914135786', 'Nam Từ Liêm, Hà Nội', 'sv29.png', 'Java, Spring Boot, Spring Cloud, MySQL, Kafka, Docker', 'Tham gia phát triển kiến trúc Microservices cho hệ thống ngân hàng lõi và cổng thanh toán trực tuyến.', 'Lập trình viên Java vững nền tảng OOP, lập trình đa luồng và xử lý giao dịch phân tán tin cậy.', 'https://facebook.com/hunglv.cv029', 'https://github.com/hunglv-dev029'),
    ('CV2026-030', 'Phạm Quang Vinh', 'Nam', '2002-06-09', '.NET Core & C# Engineer', 'Phát triển Phần mềm', 3.5, 'Mid-level', 'Học viện Kỹ thuật Mật mã (ACT)', 'vinhpq.030@techcv.vn', '0915137020', 'Hai Bà Trưng, Hà Nội', 'sv30.png', 'C#, .NET Core, ASP.NET, SQL Server, Entity Framework, Azure', 'Xây dựng phần mềm quản trị nhân sự HRM và kế toán doanh nghiệp triển khai cho hơn 50 công ty.', 'Kỹ sư phần mềm hệ sinh thái Microsoft .NET, thành thạo tối ưu Stored Procedure và kiến trúc Clean Architecture.', 'https://facebook.com/vinhpq.cv030', 'https://github.com/vinhpq-dev030'),
    ('CV2026-031', 'Lê Mai Phương', 'Nữ', '2001-07-16', 'Full-stack MERN Developer', 'Phát triển Phần mềm', 5.0, 'Senior', 'Đại học Giao thông Vận tải (UTC)', 'phuonglm.031@techcv.vn', '0916138254', 'Quận 1, TP.HCM', 'sv31.png', 'MongoDB, Express, ReactJS, Node.js, TypeScript, AWS', 'Đảm nhận toàn trình từ thiết kế giao diện đến triển khai API và CI/CD cho sản phẩm SaaS quản lý công việc.', 'Lập trình viên Full-stack linh hoạt, chủ động giải quyết vấn đề xuyên suốt Front-end và Back-end.', 'https://facebook.com/phuonglm.cv031', 'https://github.com/phuonglm-dev031'),
    ('CV2026-032', 'Hoàng Tuấn Anh', 'Nam', '2004-08-23', 'Angular Enterprise Developer', 'Phát triển Phần mềm', 1.5, 'Fresher', 'Đại học Kinh tế Quốc dân (NEU)', 'anhht.032@techcv.vn', '0917139488', 'TP. Thủ Đức, TP.HCM', 'sv32.png', 'Angular, TypeScript, RxJS, NgRx, HTML5, CSS3, REST API', 'Phát triển hệ thống quản lý chuỗi cung ứng và kho vận quy mô lớn với giao diện bảng dữ liệu thời gian thực.', 'Kỹ sư Front-end chuyên sâu Angular, lập trình phản ứng RxJS và kiểm thử đơn vị Unit Test.', 'https://facebook.com/anhht.cv032', 'https://github.com/anhht-dev032'),
    ('CV2026-033', 'Phạm Thanh Huyền', 'Nữ', '2003-09-03', 'Flutter Cross-platform Developer', 'Phát triển Phần mềm', 3.0, 'Mid-level', 'Đại học Công nghệ Thông tin - ĐHQG TP.HCM (UIT)', 'huyenpt.033@techcv.vn', '0918140722', 'Quận Bình Thạnh, TP.HCM', 'sv33.png', 'Flutter, Dart, Bloc, Firebase, SQLite, REST API', 'Phát triển ứng dụng học ngoại ngữ và quản lý tài chính cá nhân đạt 4.8 sao trên Google Play.', 'Lập trình viên Mobile đam mê xây dựng giao diện mượt mà trên cả Android và iOS từ một mã nguồn chung.', 'https://facebook.com/huyenpt.cv033', 'https://github.com/huyenpt-dev033'),
    ('CV2026-034', 'Vũ Đình Khải', 'Nam', '2001-10-10', 'Python FastAPI Backend Developer', 'Phát triển Phần mềm', 4.5, 'Senior', 'Đại học Bách khoa TP.HCM (HCMUT)', 'khaivd.034@techcv.vn', '0919141956', 'Hải Châu, Đà Nẵng', 'sv34.png', 'Python, FastAPI, PostgreSQL, SQLAlchemy, Redis, Docker', 'Thiết kế hệ thống API hiệu năng cao tích hợp mô hình AI gợi ý hồ sơ ứng viên theo từ khóa kỹ năng.', 'Kỹ sư Back-end Python chú trọng tự động hóa tài liệu OpenAPI, hiệu năng bất đồng bộ và chất lượng mã.', 'https://facebook.com/khaivd.cv034', 'https://github.com/khaivd-dev034'),
    ('CV2026-035', 'Đặng Bảo Nam', 'Nam', '2005-11-17', 'SOC Security Analyst', 'An toàn Thông tin', 1.0, 'Fresher', 'Đại học Sư phạm Kỹ thuật TP.HCM (HCMUTE)', 'namdb.035@techcv.vn', '0920143190', 'Ngô Quyền, Hải Phòng', 'sv35.png', 'SIEM, Splunk, Threat Hunting, Wireshark, Linux, Python', 'Giám sát an ninh mạng 24/7, phát hiện và ứng cứu kịp thời hơn 120 sự cố tấn công Web/DDoS.', 'Chuyên viên giám sát và phản ứng sự cố an toàn thông tin có tư duy phân tích log sắc bén.', 'https://facebook.com/namdb.cv035', 'https://github.com/namdb-dev035'),
    ('CV2026-036', 'Hoàng Minh Ngọc', 'Nữ', '2003-12-24', 'Cloud Security Engineer', 'An toàn Thông tin', 2.5, 'Junior', 'Đại học Bách khoa - ĐH Đà Nẵng (DUT)', 'ngochm.036@techcv.vn', '0921144424', 'Ninh Kiều, Cần Thơ', 'sv36.png', 'AWS Security, IAM, WAF, DevSecOps, Docker, OWASP', 'Thiết lập quy trình quét lỗ hổng tự động SAST/DAST trong pipeline CI/CD cho 25 dịch vụ Cloud.', 'Kỹ sư bảo mật đám mây giàu kinh nghiệm đánh giá cấu hình hạ tầng và phòng chống tấn công ứng dụng Web.', 'https://facebook.com/ngochm.cv036', 'https://github.com/ngochm-dev036'),
    ('CV2026-037', 'Bùi Nhật Quang', 'Nam', '2002-01-04', 'Network & Firewall Engineer', 'An toàn Thông tin', 4.0, 'Senior', 'Học viện Công nghệ Bưu chính Viễn thông (PTIT)', 'quangbn.037@techcv.vn', '0922145658', 'Cầu Giấy, Hà Nội', 'sv37.png', 'Cisco, Fortinet, VPN, Linux, TCP/IP, IDS/IPS, Bash', 'Thiết kế và vận hành hạ tầng mạng doanh nghiệp đa chi nhánh đảm bảo bảo mật phân vùng VLAN/DMZ.', 'Kỹ sư mạng và an ninh hệ thống nắm vững giao thức mạng và tối ưu băng thông đường truyền.', 'https://facebook.com/quangbn.cv037', 'https://github.com/quangbn-dev037'),
    ('CV2026-038', 'Vũ Bảo Trâm', 'Nữ', '1999-02-11', 'Computer Vision Engineer', 'Trí tuệ Nhân tạo & Dữ liệu', 6.0, 'Tech Lead', 'Đại học Bách khoa Hà Nội (HUST)', 'tramvb.038@techcv.vn', '0923146892', 'Đống Đa, Hà Nội', 'sv38.png', 'Python, OpenCV, PyTorch, YOLO, OCR, FastAPI, Docker', 'Phát triển hệ thống trích xuất thông tin tự động từ ảnh CV/CCCD bằng công nghệ OCR đạt độ chính xác 96%.', 'Kỹ sư Thị giác máy tính tập trung tối ưu mô hình học sâu chạy thời gian thực trên Edge và Cloud.', 'https://facebook.com/tramvb.cv038', 'https://github.com/tramvb-dev038'),
    ('CV2026-039', 'Đỗ Mạnh Cường', 'Nam', '2004-03-18', 'Data Engineer (Big Data)', 'Trí tuệ Nhân tạo & Dữ liệu', 2.0, 'Junior', 'Trường Đại học Công nghệ - ĐHQGHN (UET)', 'cuongdm.039@techcv.vn', '0924148126', 'Hà Đông, Hà Nội', 'sv39.png', 'Python, Apache Spark, Airflow, SQL, Kafka, Snowflake', 'Xây dựng đường ống ETL xử lý hơn 50 triệu bản ghi dữ liệu hành vi người dùng mỗi ngày.', 'Kỹ sư dữ liệu chuyên thiết kế Data Warehouse/Data Lake phục vụ báo cáo phân tích kinh doanh.', 'https://facebook.com/cuongdm.cv039', 'https://github.com/cuongdm-dev039'),
    ('CV2026-040', 'Hồ Minh Đức', 'Nam', '2002-04-25', 'MLOps & AI Platform Engineer', 'Trí tuệ Nhân tạo & Dữ liệu', 3.5, 'Mid-level', 'Đại học FPT (FPT University)', 'duchm.040@techcv.vn', '0925149360', 'Thanh Xuân, Hà Nội', 'sv40.png', 'Python, MLflow, Kubernetes, Docker, FastAPI, AWS', 'Tự động hóa quy trình huấn luyện, đóng gói và giám sát 15 mô hình học máy trong môi trường Production.', 'Kỹ sư MLOps kết hợp kỹ năng phần mềm và hạ tầng giúp đưa mô hình AI vận hành ổn định quy mô lớn.', 'https://facebook.com/duchm.cv040', 'https://github.com/duchm-dev040'),
    ('CV2026-041', 'Đặng Khánh Huyền', 'Nữ', '2001-05-05', 'BI & Data Visualization Analyst', 'Trí tuệ Nhân tạo & Dữ liệu', 5.0, 'Senior', 'Đại học Công nghiệp Hà Nội (HaUI)', 'huyendk.041@techcv.vn', '0926150594', 'Nam Từ Liêm, Hà Nội', 'sv41.png', 'SQL, PowerBI, Tableau, Python, Excel, Data Modeling', 'Xây dựng hệ thống báo cáo KPI nhân sự và doanh thu giúp ban lãnh đạo rút ngắn 60% thời gian tổng hợp.', 'Chuyên viên phân tích dữ liệu có tư duy trực quan sắc bén, chuyển hóa số liệu thành hành động cụ thể.', 'https://facebook.com/huyendk.cv041', 'https://github.com/huyendk-dev041'),
    ('CV2026-042', 'Ngô Quốc Bảo', 'Nam', '2004-06-12', 'Site Reliability Engineer (SRE)', 'Hạ tầng & Đám mây', 1.5, 'Fresher', 'Học viện Kỹ thuật Mật mã (ACT)', 'baonq.042@techcv.vn', '0927151828', 'Hai Bà Trưng, Hà Nội', 'sv42.png', 'Linux, Kubernetes, Terraform, Prometheus, Grafana, Go', 'Thiết lập hệ thống giám sát cảnh báo tự động giúp nâng thời gian hoạt động hệ thống lên 99.95%.', 'Kỹ sư độ tin cậy hệ thống đam mê tự động hóa vận hành, tối ưu hiệu năng và xử lý sự cố nhanh.', 'https://facebook.com/baonq.cv042', 'https://github.com/baonq-dev042'),
    ('CV2026-043', 'Bùi Thảo Vy', 'Nữ', '2003-07-19', 'DevOps CI/CD Specialist', 'Hạ tầng & Đám mây', 3.0, 'Mid-level', 'Đại học Giao thông Vận tải (UTC)', 'vybt.043@techcv.vn', '0928153062', 'Quận 1, TP.HCM', 'sv43.png', 'GitLab CI, GitHub Actions, Docker, Ansible, Nginx, AWS', 'Chuẩn hóa quy trình triển khai Zero-downtime cho đội ngũ 40 lập trình viên trên môi trường Kubernetes.', 'Chuyên viên DevOps thành thạo hạ tầng dưới dạng mã (IaC) và tối ưu chi phí máy chủ đám mây.', 'https://facebook.com/vybt.cv043', 'https://github.com/vybt-dev043'),
    ('CV2026-044', 'Dương Thanh Sơn', 'Nam', '2001-08-26', 'UI/UX Product Designer', 'Thiết kế Sản phẩm', 4.5, 'Senior', 'Đại học Kinh tế Quốc dân (NEU)', 'sondt.044@techcv.vn', '0929154296', 'TP. Thủ Đức, TP.HCM', 'sv44.png', 'Figma, Design System, Wireframe, Prototype, HTML5, CSS3', 'Thiết kế lại trải nghiệm cổng tra cứu hồ sơ và đặt lịch trực tuyến giúp tăng 42% tỷ lệ hoàn thành biểu mẫu.', 'Nhà thiết kế sản phẩm lấy người dùng làm trung tâm, có khả năng phối hợp trực tiếp với kỹ sư Front-end.', 'https://facebook.com/sondt.cv044', 'https://github.com/sondt-dev044'),
    ('CV2026-045', 'Lý Minh Quân', 'Nam', '2005-09-06', 'UX Researcher & Interaction Designer', 'Thiết kế Sản phẩm', 1.0, 'Fresher', 'Đại học Công nghệ Thông tin - ĐHQG TP.HCM (UIT)', 'quanlm.045@techcv.vn', '0930155530', 'Quận Bình Thạnh, TP.HCM', 'sv45.png', 'User Testing, Figma, Maze, Journey Map, Accessibility', 'Thực hiện hơn 30 buổi phỏng vấn người dùng và kiểm thử khả dụng cho các ứng dụng Fintech & EdTech.', 'Chuyên viên nghiên cứu trải nghiệm người dùng chú trọng tính dễ sử dụng và chuẩn tiếp cận WCAG.', 'https://facebook.com/quanlm.cv045', 'https://github.com/quanlm-dev045'),
    ('CV2026-046', 'Đỗ Hải Yến', 'Nữ', '2003-10-13', 'Business Analyst (HRM & ERP)', 'Phân tích Nghiệp vụ', 2.5, 'Junior', 'Đại học Bách khoa TP.HCM (HCMUT)', 'yendh.046@techcv.vn', '0931156764', 'Hải Châu, Đà Nẵng', 'sv46.png', 'SRS, UML, BPMN, SQL, Figma, Jira, Agile/Scrum', 'Khảo sát nghiệp vụ và đặc tả chi tiết hơn 150 màn hình chức năng cho hệ thống quản lý nhân sự tập đoàn.', 'Chuyên viên phân tích nghiệp vụ sắc sảo trong việc mô hình hóa quy trình và kiểm soát phạm vi dự án.', 'https://facebook.com/yendh.cv046', 'https://github.com/yendh-dev046'),
    ('CV2026-047', 'Trương Văn Đạt', 'Nam', '2002-11-20', 'Product Owner (Tech)', 'Phân tích Nghiệp vụ', 4.0, 'Senior', 'Đại học Sư phạm Kỹ thuật TP.HCM (HCMUTE)', 'dattv.047@techcv.vn', '0932157998', 'Ngô Quyền, Hải Phòng', 'sv47.png', 'Product Roadmap, Scrum, User Stories, SQL, Analytics', 'Dẫn dắt lộ trình phát triển sản phẩm cổng việc làm CNTT đạt mốc 100.000 ứng viên đăng ký sau 1 năm.', 'Product Owner có nền tảng kỹ thuật vững kết hợp tư duy tăng trưởng sản phẩm dựa trên dữ liệu.', 'https://facebook.com/dattv.cv047', 'https://github.com/dattv-dev047'),
    ('CV2026-048', 'Hồ Ngọc Diệp', 'Nữ', '1999-12-27', 'Automation QA Engineer', 'Đảm bảo Chất lượng', 6.0, 'Tech Lead', 'Đại học Bách khoa - ĐH Đà Nẵng (DUT)', 'diephn.048@techcv.vn', '0933159232', 'Ninh Kiều, Cần Thơ', 'sv48.png', 'Playwright, Cypress, Selenium, TypeScript, Postman, SQL', 'Xây dựng framework kiểm thử tự động hồi quy chạy hàng đêm phát hiện sớm 90% lỗi trước khi phát hành.', 'Kỹ sư kiểm thử tự động thành thạo kiểm thử giao diện E2E, kiểm thử API và tích hợp CI/CD.', 'https://facebook.com/diephn.cv048', 'https://github.com/diephn-dev048'),
    ('CV2026-049', 'Phan Hữu Nghĩa', 'Nam', '2004-01-07', 'Performance & API Tester', 'Đảm bảo Chất lượng', 2.0, 'Junior', 'Học viện Công nghệ Bưu chính Viễn thông (PTIT)', 'nghiaph.049@techcv.vn', '0934160466', 'Cầu Giấy, Hà Nội', 'sv49.png', 'JMeter, k6, Postman, SQL, Test Strategy, Bug Tracking', 'Thực hiện kiểm thử chịu tải 10.000 người dùng đồng thời và tối ưu điểm nghẽn API trước sự kiện ra mắt.', 'Chuyên viên kiểm thử hiệu năng và đảm bảo chất lượng phần mềm cẩn trọng, giàu kinh nghiệm quy trình QA.', 'https://facebook.com/nghiaph.cv049', 'https://github.com/nghiaph-dev049'),
    ('CV2026-050', 'Nguyễn Trọng Hiếu', 'Nam', '2002-02-14', 'PHP Laravel Backend Developer', 'Phát triển Phần mềm', 3.5, 'Mid-level', 'Đại học Bách khoa Hà Nội (HUST)', 'hieunt.050@techcv.vn', '0935161700', 'Đống Đa, Hà Nội', 'sv50.png', 'PHP, Laravel, MySQL, Redis, RESTful API, Git', 'Phát triển hệ thống CRM và cổng quản trị doanh nghiệp bằng Laravel, tối ưu truy vấn giảm 40% tải máy chủ.', 'Lập trình viên PHP chuyên sâu kiến trúc MVC, bảo mật ứng dụng Web và thiết kế cơ sở dữ liệu quan hệ.', 'https://facebook.com/hieunt.cv050', 'https://github.com/hieunt-dev050'),
    ('CV2026-051', 'Ngô Phương Anh', 'Nữ', '2001-03-21', 'Node.js & Express Engineer', 'Phát triển Phần mềm', 5.0, 'Senior', 'Trường Đại học Công nghệ - ĐHQGHN (UET)', 'anhnp.051@techcv.vn', '0936162934', 'Hà Đông, Hà Nội', 'sv51.png', 'Node.js, Express, TypeScript, MongoDB, MySQL, Docker', 'Xây dựng hệ thống Backend API phục vụ ứng dụng đặt lịch và thương mại điện tử với trên 30.000 người dùng.', 'Kỹ sư Back-end Node.js chú trọng code sạch, xử lý bất đồng bộ hiệu quả và tối ưu tốc độ phản hồi API.', 'https://facebook.com/anhnp.cv051', 'https://github.com/anhnp-dev051'),
    ('CV2026-052', 'Trần Gia Kiệt', 'Nam', '2004-04-01', 'ReactJS Frontend Developer', 'Phát triển Phần mềm', 1.5, 'Fresher', 'Đại học FPT (FPT University)', 'kiettg.052@techcv.vn', '0937164168', 'Thanh Xuân, Hà Nội', 'sv52.png', 'ReactJS, TypeScript, Redux, TailwindCSS, HTML5, CSS3', 'Hiện thực hóa giao diện Dashboard phân tích thời gian thực chuẩn Responsive tương thích đa trình duyệt.', 'Lập trình viên Front-end sáng tạo, am hiểu tối ưu hiệu năng render React và trải nghiệm người dùng hiện đại.', 'https://facebook.com/kiettg.cv052', 'https://github.com/kiettg-dev052'),
    ('CV2026-053', 'Dương Quỳnh Như', 'Nữ', '2003-05-08', 'Vue.js & Nuxt.js Developer', 'Phát triển Phần mềm', 3.0, 'Mid-level', 'Đại học Công nghiệp Hà Nội (HaUI)', 'nhudq.053@techcv.vn', '0938165402', 'Nam Từ Liêm, Hà Nội', 'sv53.png', 'VueJS, Nuxt.js, JavaScript ES6, Pinia, SCSS, Vite', 'Xây dựng hệ thống cổng thông tin tuyển dụng và quản lý học trực tuyến tốc độ tải trang dưới 1 giây.', 'Kỹ sư giao diện chuyên hệ sinh thái Vue/Nuxt với tư duy tổ chức Component tái sử dụng cao.', 'https://facebook.com/nhudq.cv053', 'https://github.com/nhudq-dev053'),
    ('CV2026-054', 'Lê Hữu Phước', 'Nam', '2001-06-15', 'Java Spring Cloud Developer', 'Phát triển Phần mềm', 4.5, 'Senior', 'Học viện Kỹ thuật Mật mã (ACT)', 'phuoclh.054@techcv.vn', '0939166636', 'Hai Bà Trưng, Hà Nội', 'sv54.png', 'Java, Spring Boot, Spring Cloud, MySQL, Kafka, Docker', 'Tham gia phát triển kiến trúc Microservices cho hệ thống ngân hàng lõi và cổng thanh toán trực tuyến.', 'Lập trình viên Java vững nền tảng OOP, lập trình đa luồng và xử lý giao dịch phân tán tin cậy.', 'https://facebook.com/phuoclh.cv054', 'https://github.com/phuoclh-dev054'),
    ('CV2026-055', 'Phạm Thế Hiển', 'Nam', '2005-07-22', '.NET Core & C# Engineer', 'Phát triển Phần mềm', 1.0, 'Fresher', 'Đại học Giao thông Vận tải (UTC)', 'hienpt.055@techcv.vn', '0940167870', 'Quận 1, TP.HCM', 'sv55.png', 'C#, .NET Core, ASP.NET, SQL Server, Entity Framework, Azure', 'Xây dựng phần mềm quản trị nhân sự HRM và kế toán doanh nghiệp triển khai cho hơn 50 công ty.', 'Kỹ sư phần mềm hệ sinh thái Microsoft .NET, thành thạo tối ưu Stored Procedure và kiến trúc Clean Architecture.', 'https://facebook.com/hienpt.cv055', 'https://github.com/hienpt-dev055'),
    ('CV2026-056', 'Lý Thu Trang', 'Nữ', '2003-08-02', 'Full-stack MERN Developer', 'Phát triển Phần mềm', 2.5, 'Junior', 'Đại học Kinh tế Quốc dân (NEU)', 'tranglt.056@techcv.vn', '0941169104', 'TP. Thủ Đức, TP.HCM', 'sv56.png', 'MongoDB, Express, ReactJS, Node.js, TypeScript, AWS', 'Đảm nhận toàn trình từ thiết kế giao diện đến triển khai API và CI/CD cho sản phẩm SaaS quản lý công việc.', 'Lập trình viên Full-stack linh hoạt, chủ động giải quyết vấn đề xuyên suốt Front-end và Back-end.', 'https://facebook.com/tranglt.cv056', 'https://github.com/tranglt-dev056'),
    ('CV2026-057', 'Hoàng Duy Khánh', 'Nam', '2002-09-09', 'Angular Enterprise Developer', 'Phát triển Phần mềm', 4.0, 'Senior', 'Đại học Công nghệ Thông tin - ĐHQG TP.HCM (UIT)', 'khanhhd.057@techcv.vn', '0942170338', 'Quận Bình Thạnh, TP.HCM', 'sv57.png', 'Angular, TypeScript, RxJS, NgRx, HTML5, CSS3, REST API', 'Phát triển hệ thống quản lý chuỗi cung ứng và kho vận quy mô lớn với giao diện bảng dữ liệu thời gian thực.', 'Kỹ sư Front-end chuyên sâu Angular, lập trình phản ứng RxJS và kiểm thử đơn vị Unit Test.', 'https://facebook.com/khanhhd.cv057', 'https://github.com/khanhhd-dev057'),
    ('CV2026-058', 'Trương Mỹ Duyên', 'Nữ', '1999-10-16', 'Flutter Cross-platform Developer', 'Phát triển Phần mềm', 6.0, 'Tech Lead', 'Đại học Bách khoa TP.HCM (HCMUT)', 'duyentm.058@techcv.vn', '0943171572', 'Hải Châu, Đà Nẵng', 'sv58.png', 'Flutter, Dart, Bloc, Firebase, SQLite, REST API', 'Phát triển ứng dụng học ngoại ngữ và quản lý tài chính cá nhân đạt 4.8 sao trên Google Play.', 'Lập trình viên Mobile đam mê xây dựng giao diện mượt mà trên cả Android và iOS từ một mã nguồn chung.', 'https://facebook.com/duyentm.cv058', 'https://github.com/duyentm-dev058'),
    ('CV2026-059', 'Vũ Xuân Bách', 'Nam', '2004-11-23', 'Python FastAPI Backend Developer', 'Phát triển Phần mềm', 2.0, 'Junior', 'Đại học Sư phạm Kỹ thuật TP.HCM (HCMUTE)', 'bachvx.059@techcv.vn', '0944172806', 'Ngô Quyền, Hải Phòng', 'sv59.png', 'Python, FastAPI, PostgreSQL, SQLAlchemy, Redis, Docker', 'Thiết kế hệ thống API hiệu năng cao tích hợp mô hình AI gợi ý hồ sơ ứng viên theo từ khóa kỹ năng.', 'Kỹ sư Back-end Python chú trọng tự động hóa tài liệu OpenAPI, hiệu năng bất đồng bộ và chất lượng mã.', 'https://facebook.com/bachvx.cv059', 'https://github.com/bachvx-dev059'),
    ('CV2026-060', 'Đặng Hải Đăng', 'Nam', '2002-12-03', 'SOC Security Analyst', 'An toàn Thông tin', 3.5, 'Mid-level', 'Đại học Bách khoa - ĐH Đà Nẵng (DUT)', 'dangdh.060@techcv.vn', '0945174040', 'Ninh Kiều, Cần Thơ', 'sv60.png', 'SIEM, Splunk, Threat Hunting, Wireshark, Linux, Python', 'Giám sát an ninh mạng 24/7, phát hiện và ứng cứu kịp thời hơn 120 sự cố tấn công Web/DDoS.', 'Chuyên viên giám sát và phản ứng sự cố an toàn thông tin có tư duy phân tích log sắc bén.', 'https://facebook.com/dangdh.cv060', 'https://github.com/dangdh-dev060'),
    ('CV2026-061', 'Phan Tường Vi', 'Nữ', '2001-01-10', 'Cloud Security Engineer', 'An toàn Thông tin', 5.0, 'Senior', 'Học viện Công nghệ Bưu chính Viễn thông (PTIT)', 'vipt.061@techcv.vn', '0946175274', 'Cầu Giấy, Hà Nội', 'sv61.png', 'AWS Security, IAM, WAF, DevSecOps, Docker, OWASP', 'Thiết lập quy trình quét lỗ hổng tự động SAST/DAST trong pipeline CI/CD cho 25 dịch vụ Cloud.', 'Kỹ sư bảo mật đám mây giàu kinh nghiệm đánh giá cấu hình hạ tầng và phòng chống tấn công ứng dụng Web.', 'https://facebook.com/vipt.cv061', 'https://github.com/vipt-dev061'),
    ('CV2026-062', 'Bùi Trung Kiên', 'Nam', '2004-02-17', 'Network & Firewall Engineer', 'An toàn Thông tin', 1.5, 'Fresher', 'Đại học Bách khoa Hà Nội (HUST)', 'kienbt.062@techcv.vn', '0947176508', 'Đống Đa, Hà Nội', 'sv62.png', 'Cisco, Fortinet, VPN, Linux, TCP/IP, IDS/IPS, Bash', 'Thiết kế và vận hành hạ tầng mạng doanh nghiệp đa chi nhánh đảm bảo bảo mật phân vùng VLAN/DMZ.', 'Kỹ sư mạng và an ninh hệ thống nắm vững giao thức mạng và tối ưu băng thông đường truyền.', 'https://facebook.com/kienbt.cv062', 'https://github.com/kienbt-dev062'),
    ('CV2026-063', 'Nguyễn Kim Ngân', 'Nữ', '2003-03-24', 'Computer Vision Engineer', 'Trí tuệ Nhân tạo & Dữ liệu', 3.0, 'Mid-level', 'Trường Đại học Công nghệ - ĐHQGHN (UET)', 'ngannk.063@techcv.vn', '0948177742', 'Hà Đông, Hà Nội', 'sv63.png', 'Python, OpenCV, PyTorch, YOLO, OCR, FastAPI, Docker', 'Phát triển hệ thống trích xuất thông tin tự động từ ảnh CV/CCCD bằng công nghệ OCR đạt độ chính xác 96%.', 'Kỹ sư Thị giác máy tính tập trung tối ưu mô hình học sâu chạy thời gian thực trên Edge và Cloud.', 'https://facebook.com/ngannk.cv063', 'https://github.com/ngannk-dev063'),
    ('CV2026-064', 'Đỗ Anh Tuấn', 'Nam', '2001-04-04', 'Data Engineer (Big Data)', 'Trí tuệ Nhân tạo & Dữ liệu', 4.5, 'Senior', 'Đại học FPT (FPT University)', 'tuanda.064@techcv.vn', '0949178976', 'Thanh Xuân, Hà Nội', 'sv64.png', 'Python, Apache Spark, Airflow, SQL, Kafka, Snowflake', 'Xây dựng đường ống ETL xử lý hơn 50 triệu bản ghi dữ liệu hành vi người dùng mỗi ngày.', 'Kỹ sư dữ liệu chuyên thiết kế Data Warehouse/Data Lake phục vụ báo cáo phân tích kinh doanh.', 'https://facebook.com/tuanda.cv064', 'https://github.com/tuanda-dev064'),
    ('CV2026-065', 'Nguyễn Công Minh', 'Nam', '2005-05-11', 'MLOps & AI Platform Engineer', 'Trí tuệ Nhân tạo & Dữ liệu', 1.0, 'Fresher', 'Đại học Công nghiệp Hà Nội (HaUI)', 'minhnc.065@techcv.vn', '0950180210', 'Nam Từ Liêm, Hà Nội', 'sv65.png', 'Python, MLflow, Kubernetes, Docker, FastAPI, AWS', 'Tự động hóa quy trình huấn luyện, đóng gói và giám sát 15 mô hình học máy trong môi trường Production.', 'Kỹ sư MLOps kết hợp kỹ năng phần mềm và hạ tầng giúp đưa mô hình AI vận hành ổn định quy mô lớn.', 'https://facebook.com/minhnc.cv065', 'https://github.com/minhnc-dev065'),
    ('CV2026-066', 'Trần Diệu Linh', 'Nữ', '2003-06-18', 'BI & Data Visualization Analyst', 'Trí tuệ Nhân tạo & Dữ liệu', 2.5, 'Junior', 'Học viện Kỹ thuật Mật mã (ACT)', 'linhtd.066@techcv.vn', '0951181444', 'Hai Bà Trưng, Hà Nội', 'sv66.png', 'SQL, PowerBI, Tableau, Python, Excel, Data Modeling', 'Xây dựng hệ thống báo cáo KPI nhân sự và doanh thu giúp ban lãnh đạo rút ngắn 60% thời gian tổng hợp.', 'Chuyên viên phân tích dữ liệu có tư duy trực quan sắc bén, chuyển hóa số liệu thành hành động cụ thể.', 'https://facebook.com/linhtd.cv066', 'https://github.com/linhtd-dev066'),
    ('CV2026-067', 'Trần Bảo Long', 'Nam', '2002-07-25', 'Site Reliability Engineer (SRE)', 'Hạ tầng & Đám mây', 4.0, 'Senior', 'Đại học Giao thông Vận tải (UTC)', 'longtb.067@techcv.vn', '0952182678', 'Quận 1, TP.HCM', 'sv67.png', 'Linux, Kubernetes, Terraform, Prometheus, Grafana, Go', 'Thiết lập hệ thống giám sát cảnh báo tự động giúp nâng thời gian hoạt động hệ thống lên 99.95%.', 'Kỹ sư độ tin cậy hệ thống đam mê tự động hóa vận hành, tối ưu hiệu năng và xử lý sự cố nhanh.', 'https://facebook.com/longtb.cv067', 'https://github.com/longtb-dev067'),
    ('CV2026-068', 'Lê Hoàng Yến', 'Nữ', '1999-08-05', 'DevOps CI/CD Specialist', 'Hạ tầng & Đám mây', 6.0, 'Tech Lead', 'Đại học Kinh tế Quốc dân (NEU)', 'yenlh.068@techcv.vn', '0953183912', 'TP. Thủ Đức, TP.HCM', 'sv68.png', 'GitLab CI, GitHub Actions, Docker, Ansible, Nginx, AWS', 'Chuẩn hóa quy trình triển khai Zero-downtime cho đội ngũ 40 lập trình viên trên môi trường Kubernetes.', 'Chuyên viên DevOps thành thạo hạ tầng dưới dạng mã (IaC) và tối ưu chi phí máy chủ đám mây.', 'https://facebook.com/yenlh.cv068', 'https://github.com/yenlh-dev068'),
    ('CV2026-069', 'Lê Đình Huy', 'Nam', '2004-09-12', 'UI/UX Product Designer', 'Thiết kế Sản phẩm', 2.0, 'Junior', 'Đại học Công nghệ Thông tin - ĐHQG TP.HCM (UIT)', 'huyld.069@techcv.vn', '0954185146', 'Quận Bình Thạnh, TP.HCM', 'sv69.png', 'Figma, Design System, Wireframe, Prototype, HTML5, CSS3', 'Thiết kế lại trải nghiệm cổng tra cứu hồ sơ và đặt lịch trực tuyến giúp tăng 42% tỷ lệ hoàn thành biểu mẫu.', 'Nhà thiết kế sản phẩm lấy người dùng làm trung tâm, có khả năng phối hợp trực tiếp với kỹ sư Front-end.', 'https://facebook.com/huyld.cv069', 'https://github.com/huyld-dev069'),
    ('CV2026-070', 'Phạm Minh Trí', 'Nam', '2002-10-19', 'UX Researcher & Interaction Designer', 'Thiết kế Sản phẩm', 3.5, 'Mid-level', 'Đại học Bách khoa TP.HCM (HCMUT)', 'tripm.070@techcv.vn', '0955186380', 'Hải Châu, Đà Nẵng', 'sv70.png', 'User Testing, Figma, Maze, Journey Map, Accessibility', 'Thực hiện hơn 30 buổi phỏng vấn người dùng và kiểm thử khả dụng cho các ứng dụng Fintech & EdTech.', 'Chuyên viên nghiên cứu trải nghiệm người dùng chú trọng tính dễ sử dụng và chuẩn tiếp cận WCAG.', 'https://facebook.com/tripm.cv070', 'https://github.com/tripm-dev070'),
    ('CV2026-071', 'Phạm Nhật Hạ', 'Nữ', '2001-11-26', 'Business Analyst (HRM & ERP)', 'Phân tích Nghiệp vụ', 5.0, 'Senior', 'Đại học Sư phạm Kỹ thuật TP.HCM (HCMUTE)', 'hapn.071@techcv.vn', '0956187614', 'Ngô Quyền, Hải Phòng', 'sv71.png', 'SRS, UML, BPMN, SQL, Figma, Jira, Agile/Scrum', 'Khảo sát nghiệp vụ và đặc tả chi tiết hơn 150 màn hình chức năng cho hệ thống quản lý nhân sự tập đoàn.', 'Chuyên viên phân tích nghiệp vụ sắc sảo trong việc mô hình hóa quy trình và kiểm soát phạm vi dự án.', 'https://facebook.com/hapn.cv071', 'https://github.com/hapn-dev071'),
    ('CV2026-072', 'Hoàng Văn Toàn', 'Nam', '2004-12-06', 'Product Owner (Tech)', 'Phân tích Nghiệp vụ', 1.5, 'Fresher', 'Đại học Bách khoa - ĐH Đà Nẵng (DUT)', 'toanhv.072@techcv.vn', '0957188848', 'Ninh Kiều, Cần Thơ', 'sv72.png', 'Product Roadmap, Scrum, User Stories, SQL, Analytics', 'Dẫn dắt lộ trình phát triển sản phẩm cổng việc làm CNTT đạt mốc 100.000 ứng viên đăng ký sau 1 năm.', 'Product Owner có nền tảng kỹ thuật vững kết hợp tư duy tăng trưởng sản phẩm dựa trên dữ liệu.', 'https://facebook.com/toanhv.cv072', 'https://github.com/toanhv-dev072'),
    ('CV2026-073', 'Hoàng Lan Anh', 'Nữ', '2003-01-13', 'Automation QA Engineer', 'Đảm bảo Chất lượng', 3.0, 'Mid-level', 'Học viện Công nghệ Bưu chính Viễn thông (PTIT)', 'anhhl.073@techcv.vn', '0958190082', 'Cầu Giấy, Hà Nội', 'sv73.png', 'Playwright, Cypress, Selenium, TypeScript, Postman, SQL', 'Xây dựng framework kiểm thử tự động hồi quy chạy hàng đêm phát hiện sớm 90% lỗi trước khi phát hành.', 'Kỹ sư kiểm thử tự động thành thạo kiểm thử giao diện E2E, kiểm thử API và tích hợp CI/CD.', 'https://facebook.com/anhhl.cv073', 'https://github.com/anhhl-dev073'),
    ('CV2026-074', 'Vũ Quốc Khánh', 'Nam', '2001-02-20', 'Performance & API Tester', 'Đảm bảo Chất lượng', 4.5, 'Senior', 'Đại học Bách khoa Hà Nội (HUST)', 'khanhvq.074@techcv.vn', '0959191316', 'Đống Đa, Hà Nội', 'sv74.png', 'JMeter, k6, Postman, SQL, Test Strategy, Bug Tracking', 'Thực hiện kiểm thử chịu tải 10.000 người dùng đồng thời và tối ưu điểm nghẽn API trước sự kiện ra mắt.', 'Chuyên viên kiểm thử hiệu năng và đảm bảo chất lượng phần mềm cẩn trọng, giàu kinh nghiệm quy trình QA.', 'https://facebook.com/khanhvq.cv074', 'https://github.com/khanhvq-dev074'),
    ('CV2026-075', 'Đặng Thái Sơn', 'Nam', '2005-03-27', 'PHP Laravel Backend Developer', 'Phát triển Phần mềm', 1.0, 'Fresher', 'Trường Đại học Công nghệ - ĐHQGHN (UET)', 'sondt.075@techcv.vn', '0960192550', 'Hà Đông, Hà Nội', 'sv75.png', 'PHP, Laravel, MySQL, Redis, RESTful API, Git', 'Phát triển hệ thống CRM và cổng quản trị doanh nghiệp bằng Laravel, tối ưu truy vấn giảm 40% tải máy chủ.', 'Lập trình viên PHP chuyên sâu kiến trúc MVC, bảo mật ứng dụng Web và thiết kế cơ sở dữ liệu quan hệ.', 'https://facebook.com/sondt.cv075', 'https://github.com/sondt-dev075'),
    ('CV2026-076', 'Vũ Ngọc Hân', 'Nữ', '2003-04-07', 'Node.js & Express Engineer', 'Phát triển Phần mềm', 2.5, 'Junior', 'Đại học FPT (FPT University)', 'hanvn.076@techcv.vn', '0961193784', 'Thanh Xuân, Hà Nội', 'sv76.png', 'Node.js, Express, TypeScript, MongoDB, MySQL, Docker', 'Xây dựng hệ thống Backend API phục vụ ứng dụng đặt lịch và thương mại điện tử với trên 30.000 người dùng.', 'Kỹ sư Back-end Node.js chú trọng code sạch, xử lý bất đồng bộ hiệu quả và tối ưu tốc độ phản hồi API.', 'https://facebook.com/hanvn.cv076', 'https://github.com/hanvn-dev076'),
    ('CV2026-077', 'Bùi Việt Hoàng', 'Nam', '2002-05-14', 'ReactJS Frontend Developer', 'Phát triển Phần mềm', 4.0, 'Senior', 'Đại học Công nghiệp Hà Nội (HaUI)', 'hoangbv.077@techcv.vn', '0962195018', 'Nam Từ Liêm, Hà Nội', 'sv77.png', 'ReactJS, TypeScript, Redux, TailwindCSS, HTML5, CSS3', 'Hiện thực hóa giao diện Dashboard phân tích thời gian thực chuẩn Responsive tương thích đa trình duyệt.', 'Lập trình viên Front-end sáng tạo, am hiểu tối ưu hiệu năng render React và trải nghiệm người dùng hiện đại.', 'https://facebook.com/hoangbv.cv077', 'https://github.com/hoangbv-dev077'),
    ('CV2026-078', 'Đặng Tú Anh', 'Nữ', '1999-06-21', 'Vue.js & Nuxt.js Developer', 'Phát triển Phần mềm', 6.0, 'Tech Lead', 'Học viện Kỹ thuật Mật mã (ACT)', 'anhdt.078@techcv.vn', '0963196252', 'Hai Bà Trưng, Hà Nội', 'sv78.png', 'VueJS, Nuxt.js, JavaScript ES6, Pinia, SCSS, Vite', 'Xây dựng hệ thống cổng thông tin tuyển dụng và quản lý học trực tuyến tốc độ tải trang dưới 1 giây.', 'Kỹ sư giao diện chuyên hệ sinh thái Vue/Nuxt với tư duy tổ chức Component tái sử dụng cao.', 'https://facebook.com/anhdt.cv078', 'https://github.com/anhdt-dev078'),
    ('CV2026-079', 'Đỗ Hữu Tín', 'Nam', '2004-07-01', 'Java Spring Cloud Developer', 'Phát triển Phần mềm', 2.0, 'Junior', 'Đại học Giao thông Vận tải (UTC)', 'tindh.079@techcv.vn', '0964197486', 'Quận 1, TP.HCM', 'sv79.png', 'Java, Spring Boot, Spring Cloud, MySQL, Kafka, Docker', 'Tham gia phát triển kiến trúc Microservices cho hệ thống ngân hàng lõi và cổng thanh toán trực tuyến.', 'Lập trình viên Java vững nền tảng OOP, lập trình đa luồng và xử lý giao dịch phân tán tin cậy.', 'https://facebook.com/tindh.cv079', 'https://github.com/tindh-dev079'),
    ('CV2026-080', 'Ngô Đình Phong', 'Nam', '2002-08-08', '.NET Core & C# Engineer', 'Phát triển Phần mềm', 3.5, 'Mid-level', 'Đại học Kinh tế Quốc dân (NEU)', 'phongnd.080@techcv.vn', '0965198720', 'TP. Thủ Đức, TP.HCM', 'sv80.png', 'C#, .NET Core, ASP.NET, SQL Server, Entity Framework, Azure', 'Xây dựng phần mềm quản trị nhân sự HRM và kế toán doanh nghiệp triển khai cho hơn 50 công ty.', 'Kỹ sư phần mềm hệ sinh thái Microsoft .NET, thành thạo tối ưu Stored Procedure và kiến trúc Clean Architecture.', 'https://facebook.com/phongnd.cv080', 'https://github.com/phongnd-dev080'),
    ('CV2026-081', 'Bùi Quỳnh Chi', 'Nữ', '2001-09-15', 'Full-stack MERN Developer', 'Phát triển Phần mềm', 5.0, 'Senior', 'Đại học Công nghệ Thông tin - ĐHQG TP.HCM (UIT)', 'chibq.081@techcv.vn', '0966199954', 'Quận Bình Thạnh, TP.HCM', 'sv81.png', 'MongoDB, Express, ReactJS, Node.js, TypeScript, AWS', 'Đảm nhận toàn trình từ thiết kế giao diện đến triển khai API và CI/CD cho sản phẩm SaaS quản lý công việc.', 'Lập trình viên Full-stack linh hoạt, chủ động giải quyết vấn đề xuyên suốt Front-end và Back-end.', 'https://facebook.com/chibq.cv081', 'https://github.com/chibq-dev081'),
    ('CV2026-082', 'Dương Văn Khôi', 'Nam', '2004-10-22', 'Angular Enterprise Developer', 'Phát triển Phần mềm', 1.5, 'Fresher', 'Đại học Bách khoa TP.HCM (HCMUT)', 'khoidv.082@techcv.vn', '0967201188', 'Hải Châu, Đà Nẵng', 'sv82.png', 'Angular, TypeScript, RxJS, NgRx, HTML5, CSS3, REST API', 'Phát triển hệ thống quản lý chuỗi cung ứng và kho vận quy mô lớn với giao diện bảng dữ liệu thời gian thực.', 'Kỹ sư Front-end chuyên sâu Angular, lập trình phản ứng RxJS và kiểm thử đơn vị Unit Test.', 'https://facebook.com/khoidv.cv082', 'https://github.com/khoidv-dev082'),
    ('CV2026-083', 'Đỗ Gia Hân', 'Nữ', '2003-11-02', 'Flutter Cross-platform Developer', 'Phát triển Phần mềm', 3.0, 'Mid-level', 'Đại học Sư phạm Kỹ thuật TP.HCM (HCMUTE)', 'handg.083@techcv.vn', '0968202422', 'Ngô Quyền, Hải Phòng', 'sv83.png', 'Flutter, Dart, Bloc, Firebase, SQLite, REST API', 'Phát triển ứng dụng học ngoại ngữ và quản lý tài chính cá nhân đạt 4.8 sao trên Google Play.', 'Lập trình viên Mobile đam mê xây dựng giao diện mượt mà trên cả Android và iOS từ một mã nguồn chung.', 'https://facebook.com/handg.cv083', 'https://github.com/handg-dev083'),
    ('CV2026-084', 'Phan Minh Nhật', 'Nam', '2001-12-09', 'Python FastAPI Backend Developer', 'Phát triển Phần mềm', 4.5, 'Senior', 'Đại học Bách khoa - ĐH Đà Nẵng (DUT)', 'nhatpm.084@techcv.vn', '0969203656', 'Ninh Kiều, Cần Thơ', 'sv84.png', 'Python, FastAPI, PostgreSQL, SQLAlchemy, Redis, Docker', 'Thiết kế hệ thống API hiệu năng cao tích hợp mô hình AI gợi ý hồ sơ ứng viên theo từ khóa kỹ năng.', 'Kỹ sư Back-end Python chú trọng tự động hóa tài liệu OpenAPI, hiệu năng bất đồng bộ và chất lượng mã.', 'https://facebook.com/nhatpm.cv084', 'https://github.com/nhatpm-dev084'),
    ('CV2026-085', 'Trịnh Gia Hưng', 'Nam', '2005-01-16', 'SOC Security Analyst', 'An toàn Thông tin', 1.0, 'Fresher', 'Học viện Công nghệ Bưu chính Viễn thông (PTIT)', 'hungtg.085@techcv.vn', '0970204890', 'Cầu Giấy, Hà Nội', 'sv85.png', 'SIEM, Splunk, Threat Hunting, Wireshark, Linux, Python', 'Giám sát an ninh mạng 24/7, phát hiện và ứng cứu kịp thời hơn 120 sự cố tấn công Web/DDoS.', 'Chuyên viên giám sát và phản ứng sự cố an toàn thông tin có tư duy phân tích log sắc bén.', 'https://facebook.com/hungtg.cv085', 'https://github.com/hungtg-dev085'),
    ('CV2026-086', 'Nguyễn Hồng Nhung', 'Nữ', '2003-02-23', 'Cloud Security Engineer', 'An toàn Thông tin', 2.5, 'Junior', 'Đại học Bách khoa Hà Nội (HUST)', 'nhungnh.086@techcv.vn', '0971206124', 'Đống Đa, Hà Nội', 'sv86.png', 'AWS Security, IAM, WAF, DevSecOps, Docker, OWASP', 'Thiết lập quy trình quét lỗ hổng tự động SAST/DAST trong pipeline CI/CD cho 25 dịch vụ Cloud.', 'Kỹ sư bảo mật đám mây giàu kinh nghiệm đánh giá cấu hình hạ tầng và phòng chống tấn công ứng dụng Web.', 'https://facebook.com/nhungnh.cv086', 'https://github.com/nhungnh-dev086'),
    ('CV2026-087', 'Tạ Quang Huy', 'Nam', '2002-03-03', 'Network & Firewall Engineer', 'An toàn Thông tin', 4.0, 'Senior', 'Trường Đại học Công nghệ - ĐHQGHN (UET)', 'huytq.087@techcv.vn', '0972207358', 'Hà Đông, Hà Nội', 'sv87.png', 'Cisco, Fortinet, VPN, Linux, TCP/IP, IDS/IPS, Bash', 'Thiết kế và vận hành hạ tầng mạng doanh nghiệp đa chi nhánh đảm bảo bảo mật phân vùng VLAN/DMZ.', 'Kỹ sư mạng và an ninh hệ thống nắm vững giao thức mạng và tối ưu băng thông đường truyền.', 'https://facebook.com/huytq.cv087', 'https://github.com/huytq-dev087'),
    ('CV2026-088', 'Trần Thanh Thảo', 'Nữ', '1999-04-10', 'Computer Vision Engineer', 'Trí tuệ Nhân tạo & Dữ liệu', 6.0, 'Tech Lead', 'Đại học FPT (FPT University)', 'thaott.088@techcv.vn', '0973208592', 'Thanh Xuân, Hà Nội', 'sv88.png', 'Python, OpenCV, PyTorch, YOLO, OCR, FastAPI, Docker', 'Phát triển hệ thống trích xuất thông tin tự động từ ảnh CV/CCCD bằng công nghệ OCR đạt độ chính xác 96%.', 'Kỹ sư Thị giác máy tính tập trung tối ưu mô hình học sâu chạy thời gian thực trên Edge và Cloud.', 'https://facebook.com/thaott.cv088', 'https://github.com/thaott-dev088'),
    ('CV2026-089', 'Mai Đức Thịnh', 'Nam', '2004-05-17', 'Data Engineer (Big Data)', 'Trí tuệ Nhân tạo & Dữ liệu', 2.0, 'Junior', 'Đại học Công nghiệp Hà Nội (HaUI)', 'thinhmd.089@techcv.vn', '0974209826', 'Nam Từ Liêm, Hà Nội', 'sv89.png', 'Python, Apache Spark, Airflow, SQL, Kafka, Snowflake', 'Xây dựng đường ống ETL xử lý hơn 50 triệu bản ghi dữ liệu hành vi người dùng mỗi ngày.', 'Kỹ sư dữ liệu chuyên thiết kế Data Warehouse/Data Lake phục vụ báo cáo phân tích kinh doanh.', 'https://facebook.com/thinhmd.cv089', 'https://github.com/thinhmd-dev089'),
    ('CV2026-090', 'Cao Tuấn Kiệt', 'Nam', '2002-06-24', 'MLOps & AI Platform Engineer', 'Trí tuệ Nhân tạo & Dữ liệu', 3.5, 'Mid-level', 'Học viện Kỹ thuật Mật mã (ACT)', 'kietct.090@techcv.vn', '0975211060', 'Hai Bà Trưng, Hà Nội', 'sv90.png', 'Python, MLflow, Kubernetes, Docker, FastAPI, AWS', 'Tự động hóa quy trình huấn luyện, đóng gói và giám sát 15 mô hình học máy trong môi trường Production.', 'Kỹ sư MLOps kết hợp kỹ năng phần mềm và hạ tầng giúp đưa mô hình AI vận hành ổn định quy mô lớn.', 'https://facebook.com/kietct.cv090', 'https://github.com/kietct-dev090'),
    ('CV2026-091', 'Lê Kiều Oanh', 'Nữ', '2001-07-04', 'BI & Data Visualization Analyst', 'Trí tuệ Nhân tạo & Dữ liệu', 5.0, 'Senior', 'Đại học Giao thông Vận tải (UTC)', 'oanhlk.091@techcv.vn', '0976212294', 'Quận 1, TP.HCM', 'sv91.png', 'SQL, PowerBI, Tableau, Python, Excel, Data Modeling', 'Xây dựng hệ thống báo cáo KPI nhân sự và doanh thu giúp ban lãnh đạo rút ngắn 60% thời gian tổng hợp.', 'Chuyên viên phân tích dữ liệu có tư duy trực quan sắc bén, chuyển hóa số liệu thành hành động cụ thể.', 'https://facebook.com/oanhlk.cv091', 'https://github.com/oanhlk-dev091'),
    ('CV2026-092', 'Lương Văn Tùng', 'Nam', '2004-08-11', 'Site Reliability Engineer (SRE)', 'Hạ tầng & Đám mây', 1.5, 'Fresher', 'Đại học Kinh tế Quốc dân (NEU)', 'tunglv.092@techcv.vn', '0977213528', 'TP. Thủ Đức, TP.HCM', 'sv92.png', 'Linux, Kubernetes, Terraform, Prometheus, Grafana, Go', 'Thiết lập hệ thống giám sát cảnh báo tự động giúp nâng thời gian hoạt động hệ thống lên 99.95%.', 'Kỹ sư độ tin cậy hệ thống đam mê tự động hóa vận hành, tối ưu hiệu năng và xử lý sự cố nhanh.', 'https://facebook.com/tunglv.cv092', 'https://github.com/tunglv-dev092'),
    ('CV2026-093', 'Phạm Ánh Dương', 'Nữ', '2003-09-18', 'DevOps CI/CD Specialist', 'Hạ tầng & Đám mây', 3.0, 'Mid-level', 'Đại học Công nghệ Thông tin - ĐHQG TP.HCM (UIT)', 'duongpa.093@techcv.vn', '0978214762', 'Quận Bình Thạnh, TP.HCM', 'sv93.png', 'GitLab CI, GitHub Actions, Docker, Ansible, Nginx, AWS', 'Chuẩn hóa quy trình triển khai Zero-downtime cho đội ngũ 40 lập trình viên trên môi trường Kubernetes.', 'Chuyên viên DevOps thành thạo hạ tầng dưới dạng mã (IaC) và tối ưu chi phí máy chủ đám mây.', 'https://facebook.com/duongpa.cv093', 'https://github.com/duongpa-dev093'),
    ('CV2026-094', 'Nguyễn Tiến Dũng', 'Nam', '2001-10-25', 'UI/UX Product Designer', 'Thiết kế Sản phẩm', 4.5, 'Senior', 'Đại học Bách khoa TP.HCM (HCMUT)', 'dungnt.094@techcv.vn', '0979215996', 'Hải Châu, Đà Nẵng', 'sv94.png', 'Figma, Design System, Wireframe, Prototype, HTML5, CSS3', 'Thiết kế lại trải nghiệm cổng tra cứu hồ sơ và đặt lịch trực tuyến giúp tăng 42% tỷ lệ hoàn thành biểu mẫu.', 'Nhà thiết kế sản phẩm lấy người dùng làm trung tâm, có khả năng phối hợp trực tiếp với kỹ sư Front-end.', 'https://facebook.com/dungnt.cv094', 'https://github.com/dungnt-dev094'),
    ('CV2026-095', 'Trần Hữu Lộc', 'Nam', '2005-11-05', 'UX Researcher & Interaction Designer', 'Thiết kế Sản phẩm', 1.0, 'Fresher', 'Đại học Sư phạm Kỹ thuật TP.HCM (HCMUTE)', 'locth.095@techcv.vn', '0980217230', 'Ngô Quyền, Hải Phòng', 'sv95.png', 'User Testing, Figma, Maze, Journey Map, Accessibility', 'Thực hiện hơn 30 buổi phỏng vấn người dùng và kiểm thử khả dụng cho các ứng dụng Fintech & EdTech.', 'Chuyên viên nghiên cứu trải nghiệm người dùng chú trọng tính dễ sử dụng và chuẩn tiếp cận WCAG.', 'https://facebook.com/locth.cv095', 'https://github.com/locth-dev095'),
    ('CV2026-096', 'Hoàng Phương Linh', 'Nữ', '2003-12-12', 'Business Analyst (HRM & ERP)', 'Phân tích Nghiệp vụ', 2.5, 'Junior', 'Đại học Bách khoa - ĐH Đà Nẵng (DUT)', 'linhhp.096@techcv.vn', '0981218464', 'Ninh Kiều, Cần Thơ', 'sv96.png', 'SRS, UML, BPMN, SQL, Figma, Jira, Agile/Scrum', 'Khảo sát nghiệp vụ và đặc tả chi tiết hơn 150 màn hình chức năng cho hệ thống quản lý nhân sự tập đoàn.', 'Chuyên viên phân tích nghiệp vụ sắc sảo trong việc mô hình hóa quy trình và kiểm soát phạm vi dự án.', 'https://facebook.com/linhhp.cv096', 'https://github.com/linhhp-dev096'),
    ('CV2026-097', 'Lê Anh Khoa', 'Nam', '2002-01-19', 'Product Owner (Tech)', 'Phân tích Nghiệp vụ', 4.0, 'Senior', 'Học viện Công nghệ Bưu chính Viễn thông (PTIT)', 'khoala.097@techcv.vn', '0982219698', 'Cầu Giấy, Hà Nội', 'sv97.png', 'Product Roadmap, Scrum, User Stories, SQL, Analytics', 'Dẫn dắt lộ trình phát triển sản phẩm cổng việc làm CNTT đạt mốc 100.000 ứng viên đăng ký sau 1 năm.', 'Product Owner có nền tảng kỹ thuật vững kết hợp tư duy tăng trưởng sản phẩm dựa trên dữ liệu.', 'https://facebook.com/khoala.cv097', 'https://github.com/khoala-dev097'),
    ('CV2026-098', 'Vũ Hoài An', 'Nữ', '1999-02-26', 'Automation QA Engineer', 'Đảm bảo Chất lượng', 6.0, 'Tech Lead', 'Đại học Bách khoa Hà Nội (HUST)', 'anvh.098@techcv.vn', '0983220932', 'Đống Đa, Hà Nội', 'sv98.png', 'Playwright, Cypress, Selenium, TypeScript, Postman, SQL', 'Xây dựng framework kiểm thử tự động hồi quy chạy hàng đêm phát hiện sớm 90% lỗi trước khi phát hành.', 'Kỹ sư kiểm thử tự động thành thạo kiểm thử giao diện E2E, kiểm thử API và tích hợp CI/CD.', 'https://facebook.com/anvh.cv098', 'https://github.com/anvh-dev098'),
    ('CV2026-099', 'Phạm Gia Bảo', 'Nam', '2004-03-06', 'Performance & API Tester', 'Đảm bảo Chất lượng', 2.0, 'Junior', 'Trường Đại học Công nghệ - ĐHQGHN (UET)', 'baopg.099@techcv.vn', '0984222166', 'Hà Đông, Hà Nội', 'sv99.png', 'JMeter, k6, Postman, SQL, Test Strategy, Bug Tracking', 'Thực hiện kiểm thử chịu tải 10.000 người dùng đồng thời và tối ưu điểm nghẽn API trước sự kiện ra mắt.', 'Chuyên viên kiểm thử hiệu năng và đảm bảo chất lượng phần mềm cẩn trọng, giàu kinh nghiệm quy trình QA.', 'https://facebook.com/baopg.cv099', 'https://github.com/baopg-dev099'),
    ('CV2026-100', 'Đặng Mỹ Linh', 'Nữ', '2002-04-13', 'PHP Laravel Backend Developer', 'Phát triển Phần mềm', 3.5, 'Mid-level', 'Đại học FPT (FPT University)', 'linhdm.100@techcv.vn', '0985223400', 'Thanh Xuân, Hà Nội', 'sv100.png', 'PHP, Laravel, MySQL, Redis, RESTful API, Git', 'Phát triển hệ thống CRM và cổng quản trị doanh nghiệp bằng Laravel, tối ưu truy vấn giảm 40% tải máy chủ.', 'Lập trình viên PHP chuyên sâu kiến trúc MVC, bảo mật ứng dụng Web và thiết kế cơ sở dữ liệu quan hệ.', 'https://facebook.com/linhdm.cv100', 'https://github.com/linhdm-dev100'),
]


def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password_plain TEXT,
            fullname TEXT,
            role TEXT
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS candidates (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            candidate_code TEXT UNIQUE,
            fullname TEXT,
            gender TEXT,
            dob TEXT,
            position TEXT,
            department TEXT,
            exp_years REAL,
            level_name TEXT,
            education TEXT,
            email TEXT,
            phone TEXT,
            address TEXT,
            avatar TEXT,
            skills TEXT,
            experience_detail TEXT,
            bio TEXT,
            facebook_url TEXT,
            github_url TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)
    if cur.execute("SELECT COUNT(*) FROM users").fetchone()[0] == 0:
        cur.execute("INSERT INTO users (username, password_plain, fullname, role) VALUES ('admin', 'admin123', 'Trịnh Quốc Trung (HR Admin)', 'admin')")
        cur.execute("INSERT INTO users (username, password_plain, fullname, role) VALUES ('hr_ptit', '123456', 'Chuyên viên Tuyển dụng PTIT', 'admin')")
    if cur.execute("SELECT COUNT(*) FROM candidates").fetchone()[0] == 0:
        cur.executemany("""
            INSERT INTO candidates (
                candidate_code, fullname, gender, dob, position, department, exp_years, level_name,
                education, email, phone, address, avatar, skills, experience_detail, bio, facebook_url, github_url
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, SAMPLE_CANDIDATES)
    conn.commit()
    conn.close()


def e(val):
    return html.escape("" if val is None else str(val), quote=True)


def avatar_url(avatar, prefix=""):
    if avatar and avatar != "default-avatar.png":
        p = os.path.join(APP_DIR, "uploads", os.path.basename(avatar))
        if os.path.isfile(p):
            return f"{prefix}uploads/{urllib.parse.quote(os.path.basename(avatar))}"
    return f"{prefix}assets/images/default-avatar.png"


def sidebar_html(active):
    def cls(name):
        return "sidebar-link active" if active == name else "sidebar-link"
    return f"""
    <aside class="admin-sidebar">
        <a href="/admin/dashboard.php" class="sidebar-brand">
            <img src="/assets/images/logo.png" alt="Logo PTIT">
            <div><strong>PTIT HR ADMIN</strong><span>Quản trị Hồ sơ CV</span></div>
        </a>
        <nav class="sidebar-menu">
            <span class="sidebar-section-label">Bảng điều khiển</span>
            <a href="/admin/dashboard.php" class="{cls('dashboard')}">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/></svg>
                <span>Dashboard Nhân sự</span>
            </a>
            <a href="/admin/manage.php" class="{cls('manage')}">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>
                <span>Quản lý Ứng viên (CV)</span>
            </a>
            <a href="/admin/form.php" class="{cls('form')}">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="16"/><line x1="8" y1="12" x2="16" y2="12"/></svg>
                <span>Thêm Ứng viên mới</span>
            </a>
            <a href="/admin/dashboard.php#dept-stats" class="sidebar-link">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 10v6M2 10l10-5 10 5-10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/></svg>
                <span>Thống kê Phòng ban</span>
            </a>
            <span class="sidebar-section-label" style="margin-top:12px;">Liên kết ngoài</span>
            <a href="/index.php" class="sidebar-link">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/></svg>
                <span>Xem Cổng Tuyển dụng</span>
            </a>
            <a href="/admin/logout.php" class="sidebar-link logout-link">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/><polyline points="16 17 21 12 16 7"/><line x1="21" y1="12" x2="9" y2="12"/></svg>
                <span>Đăng xuất hệ thống</span>
            </a>
        </nav>
    </aside>
    """


class DemoHandler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        pass

    def get_db(self):
        if not os.path.isfile(DB_PATH) or os.path.getsize(DB_PATH) == 0:
            init_db()
        c = sqlite3.connect(DB_PATH, timeout=15.0)
        c.row_factory = sqlite3.Row
        c.execute("PRAGMA journal_mode=WAL")
        c.execute("PRAGMA busy_timeout=15000")
        return c

    def get_admin(self, qs=None):
        if qs and qs.get("_autoadmin") == ["1"]:
            return {"id": 1, "username": "admin", "fullname": "Trịnh Quốc Trung (HR Admin)"}
        cookie_hdr = self.headers.get("Cookie", "")
        c = http.cookies.SimpleCookie()
        c.load(cookie_hdr)
        if "demo_sid" in c and c["demo_sid"].value in SESSIONS:
            return SESSIONS[c["demo_sid"].value]
        return None

    def send_html(self, body, status=200, extra_headers=None):
        data = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        if extra_headers:
            for k, v in extra_headers:
                self.send_header(k, v)
        self.end_headers()
        self.wfile.write(data)

    def redirect(self, location, extra_headers=None):
        self.send_response(302)
        self.send_header("Location", location)
        if extra_headers:
            for k, v in extra_headers:
                self.send_header(k, v)
        self.end_headers()

    def serve_static(self, rel_path):
        full = os.path.normpath(os.path.join(APP_DIR, rel_path.lstrip("/")))
        if not full.startswith(APP_DIR) or not os.path.isfile(full):
            self.send_error(404)
            return
        ext = os.path.splitext(full)[1].lower()
        mime = {
            ".css": "text/css; charset=utf-8",
            ".js": "application/javascript; charset=utf-8",
            ".png": "image/png",
            ".jpg": "image/jpeg",
            ".jpeg": "image/jpeg",
            ".webp": "image/webp",
            ".gif": "image/gif",
            ".svg": "image/svg+xml",
        }.get(ext, "application/octet-stream")
        with open(full, "rb") as f:
            content = f.read()
        self.send_response(200)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        qs = urllib.parse.parse_qs(parsed.query)

        if path == "/favicon.ico":
            return self.serve_static("/assets/images/logo.png")
        if path.startswith("/assets/") or path.startswith("/uploads/"):
            return self.serve_static(path)
        if path in ("/", "/index.php"):
            return self.render_index(qs)
        if path == "/detail.php":
            return self.render_detail(qs)
        if path == "/api/students.php":
            return self.render_api(qs)
        if path == "/admin/login.php":
            return self.render_login()
        if path == "/admin/logout.php":
            return self.redirect("/admin/login.php", [("Set-Cookie", "demo_sid=; Max-Age=0; Path=/")])
        if path in ("/admin", "/admin/", "/admin/dashboard.php"):
            return self.render_dashboard(qs)
        if path == "/admin/manage.php":
            return self.render_manage(qs)
        if path == "/admin/form.php":
            return self.render_form(qs)
        self.send_error(404)

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        qs = urllib.parse.parse_qs(parsed.query)

        if path == "/admin/login.php":
            length = int(self.headers.get("Content-Length", 0))
            form = urllib.parse.parse_qs(self.rfile.read(length).decode("utf-8"))
            u = (form.get("username", [""])[0]).strip()
            p = form.get("password", [""])[0]
            conn = self.get_db()
            row = conn.execute("SELECT * FROM users WHERE username = ? AND password_plain = ?", (u, p)).fetchone()
            conn.close()
            if row:
                sid = f"sid_{int(time.time()*1000)}"
                SESSIONS[sid] = dict(row)
                return self.redirect("/admin/dashboard.php", [("Set-Cookie", f"demo_sid={sid}; Path=/")])
            return self.render_login("Tên đăng nhập hoặc mật khẩu không chính xác.", u)

        if path == "/admin/manage.php":
            admin = self.get_admin(qs)
            if not admin:
                return self.redirect("/admin/login.php")
            length = int(self.headers.get("Content-Length", 0))
            form = urllib.parse.parse_qs(self.rfile.read(length).decode("utf-8"))
            if form.get("action", [""])[0] == "delete":
                del_id = int(form.get("id", ["0"])[0] or 0)
                conn = self.get_db()
                conn.execute("DELETE FROM candidates WHERE id = ?", (del_id,))
                conn.commit()
                conn.close()
            return self.redirect("/admin/manage.php")

        if path == "/admin/form.php":
            admin = self.get_admin(qs)
            if not admin:
                return self.redirect("/admin/login.php")
            ctype = self.headers.get("Content-Type", "")
            clen = int(self.headers.get("Content-Length", "0") or 0)
            raw_body = self.rfile.read(clen)
            fields = {}
            uploaded_file = None
            if "multipart/form-data" in ctype:
                hdr_bytes = f"Content-Type: {ctype}\r\nMIME-Version: 1.0\r\n\r\n".encode("utf-8")
                msg = email.parser.BytesParser(policy=email.policy.default).parsebytes(hdr_bytes + raw_body)
                for part in msg.iter_parts():
                    pname = part.get_param("name", header="content-disposition")
                    fname = part.get_filename()
                    payload = part.get_payload(decode=True) or b""
                    if fname:
                        uploaded_file = (fname, payload)
                    elif pname:
                        fields[pname] = payload.decode("utf-8", errors="replace")
            else:
                parsed_form = urllib.parse.parse_qs(raw_body.decode("utf-8", errors="replace"))
                fields = {k: v[0] for k, v in parsed_form.items()}

            edit_id = int(fields.get("id", "0") or 0)
            code = (fields.get("candidate_code", "") or "").strip().upper()
            fullname = (fields.get("fullname", "") or "").strip()
            gender = fields.get("gender", "Nam")
            dob = fields.get("dob", "")
            position = (fields.get("position", "") or "").strip()
            department = (fields.get("department", "Phát triển Phần mềm") or "Phát triển Phần mềm").strip()
            exp_raw = (fields.get("exp_years", "2.0") or "2.0").strip().replace(",", ".")
            try:
                exp_years = round(float(exp_raw), 1)
            except ValueError:
                exp_years = 2.0
            level_name = (fields.get("level_name", "Junior") or "Junior").strip()
            edu_sel = (fields.get("education_select", "") or "").strip()
            edu_custom = (fields.get("education_custom", "") or "").strip()
            if edu_sel == "__other__":
                education = edu_custom or "Học viện Công nghệ Bưu chính Viễn thông (PTIT)"
            elif edu_sel:
                education = edu_sel
            else:
                education = (fields.get("education", "") or "").strip() or "Học viện Công nghệ Bưu chính Viễn thông (PTIT)"
            email_addr = (fields.get("email", "") or "").strip()
            phone = (fields.get("phone", "") or "").strip()
            address = (fields.get("address", "") or "").strip() or "Hà Nội"
            skills = (fields.get("skills", "") or "").strip()
            exp_detail = (fields.get("experience_detail", "") or "").strip()
            bio = (fields.get("bio", "") or "").strip()

            form_state = {
                "candidate_code": code, "fullname": fullname, "gender": gender, "dob": dob,
                "position": position, "department": department, "exp_years": str(exp_years),
                "level_name": level_name, "education": education, "email": email_addr,
                "phone": phone, "address": address, "avatar": "default-avatar.png",
                "skills": skills, "experience_detail": exp_detail, "bio": bio,
            }

            conn = self.get_db()
            try:
                existing = conn.execute("SELECT avatar FROM candidates WHERE id = ?", (edit_id,)).fetchone() if edit_id else None
                avatar_name = existing["avatar"] if existing else "default-avatar.png"
                form_state["avatar"] = avatar_name

                # Kiểm tra trùng mã hồ sơ ứng viên trước khi lưu
                dup = conn.execute("SELECT id, fullname FROM candidates WHERE candidate_code = ? AND id != ?", (code, edit_id)).fetchone()
                if dup:
                    return self.render_form(
                        qs,
                        error_msg=f'Mã hồ sơ "{code}" đã tồn tại (thuộc về {dup["fullname"]}). Vui lòng nhập mã hồ sơ khác!',
                        override_data=form_state,
                        override_edit_id=edit_id,
                    )

                if uploaded_file and uploaded_file[0] and uploaded_file[1]:
                    ext = os.path.splitext(uploaded_file[0])[1].lower() or ".png"
                    if ext in (".png", ".jpg", ".jpeg", ".webp", ".gif"):
                        avatar_name = f"cv_{int(time.time())}{ext}"
                        with open(os.path.join(APP_DIR, "uploads", avatar_name), "wb") as out:
                            out.write(uploaded_file[1])

                if edit_id:
                    conn.execute("""
                        UPDATE candidates SET candidate_code=?, fullname=?, gender=?, dob=?, position=?, department=?,
                        exp_years=?, level_name=?, education=?, email=?, phone=?, address=?, avatar=?, skills=?, experience_detail=?, bio=?
                        WHERE id=?
                    """, (code, fullname, gender, dob, position, department, exp_years, level_name, education, email_addr, phone, address, avatar_name, skills, exp_detail, bio, edit_id))
                else:
                    conn.execute("""
                        INSERT INTO candidates (candidate_code, fullname, gender, dob, position, department, exp_years, level_name, education, email, phone, address, avatar, skills, experience_detail, bio, facebook_url, github_url)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, '', '')
                    """, (code, fullname, gender, dob, position, department, exp_years, level_name, education, email_addr, phone, address, avatar_name, skills, exp_detail, bio))
                conn.commit()
            except sqlite3.IntegrityError:
                conn.rollback()
                return self.render_form(
                    qs,
                    error_msg=f'Mã hồ sơ "{code}" đã tồn tại trong hệ thống. Vui lòng chọn mã khác!',
                    override_data=form_state,
                    override_edit_id=edit_id,
                )
            finally:
                conn.close()
            return self.redirect("/admin/manage.php")

    def query_candidates(self, qs):
        kw = (qs.get("q", [""])[0]).strip()
        pos = (qs.get("position", [""])[0]).strip()
        dept = (qs.get("department", [""])[0]).strip()
        sort = (qs.get("sort", ["newest"])[0]).strip()
        page = max(1, int(qs.get("page", ["1"])[0] or 1))
        per_page = 8

        where, params = [], []
        if kw:
            where.append("(skills LIKE ? OR fullname LIKE ? OR candidate_code LIKE ? OR position LIKE ?)")
            params.extend([f"%{kw}%", f"%{kw}%", f"%{kw}%", f"%{kw}%"])
        if pos:
            where.append("position = ?")
            params.append(pos)
        if dept:
            where.append("department = ?")
            params.append(dept)
        wsql = ("WHERE " + " AND ".join(where)) if where else ""
        order = {"newest": "id ASC", "exp_desc": "exp_years DESC, id ASC", "code_asc": "candidate_code ASC", "name_asc": "fullname ASC"}.get(sort, "id ASC")

        conn = self.get_db()
        total = conn.execute(f"SELECT COUNT(*) FROM candidates {wsql}", params).fetchone()[0]
        total_pages = max(1, math.ceil(total / per_page))
        page = min(page, total_pages)
        rows = conn.execute(f"SELECT * FROM candidates {wsql} ORDER BY {order} LIMIT ? OFFSET ?", (*params, per_page, (page - 1) * per_page)).fetchall()
        stats = conn.execute("SELECT COUNT(*) AS tc, COUNT(DISTINCT position) AS tp, COUNT(DISTINCT department) AS td FROM candidates").fetchone()
        positions = [r[0] for r in conn.execute("SELECT DISTINCT position FROM candidates ORDER BY position").fetchall()]
        depts = [r[0] for r in conn.execute("SELECT DISTINCT department FROM candidates ORDER BY department").fetchall()]
        conn.close()
        return rows, total, page, total_pages, stats, positions, depts, kw, pos, dept, sort

    def render_api(self, qs):
        rows, total, page, total_pages, *_ = self.query_candidates(qs)
        data = []
        for r in rows:
            d = dict(r)
            d["avatar_url"] = avatar_url(d["avatar"], "")
            data.append(d)
        payload = json.dumps({
            "success": True,
            "data": data,
            "pagination": {"current_page": page, "per_page": 8, "total_records": total, "total_pages": total_pages}
        }, ensure_ascii=False).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def render_index(self, qs):
        rows, total, page, total_pages, stats, positions, depts, kw, pos, dept, sort = self.query_candidates(qs)
        cards = []
        for r in rows:
            skills = [s.strip() for s in (r["skills"] or "").split(",") if s.strip()]
            chips = "".join(f'<span class="skill-chip">{e(s)}</span>' for s in skills[:3])
            if len(skills) > 3:
                chips += f'<span class="skill-chip">+{len(skills)-3}</span>'
            cards.append(f"""
                <article class="student-card">
                    <div class="card-banner"><span class="card-gpa-badge">{r['exp_years']:.1f} năm KN</span></div>
                    <div class="card-avatar-wrap"><img src="{e(avatar_url(r['avatar']))}" alt="{e(r['fullname'])}"></div>
                    <div class="card-body">
                        <span class="card-code">{e(r['candidate_code'])}</span>
                        <h3 class="card-name">{e(r['fullname'])}</h3>
                        <span class="card-class">{e(r['position'])}</span>
                        <p class="card-major">{e(r['department'])}</p>
                        <div class="card-skills">{chips}</div>
                        <a href="detail.php?id={r['id']}" class="card-footer-btn">
                            <span>Xem Hồ sơ CV</span>
                            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3"><path d="M5 12h14M13 5l7 7-7 7"/></svg>
                        </a>
                    </div>
                </article>
            """)
        pos_opts = "".join(f'<option value="{e(p)}" {"selected" if p==pos else ""}>{e(p)}</option>' for p in positions)
        dp_opts = "".join(f'<option value="{e(d)}" {"selected" if d==dept else ""}>{e(d)}</option>' for d in depts)
        pages_html = "".join(f'<a href="?page={p}" class="page-link {"active" if p==page else ""}">{p}</a>' for p in range(1, total_pages + 1)) if total_pages > 1 else ""

        self.send_html(f"""<!DOCTYPE html><html lang="vi"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Hệ thống Quản lý Hồ sơ Nhân sự &amp; Ứng viên (CV Management) - PTIT</title><link rel="stylesheet" href="assets/css/style.css"></head><body>
        <header class="site-header">
            <div class="header-topbar"><div class="container topbar-inner">
                <span class="topbar-badge">Học viện Công nghệ Bưu chính Viễn thông (PTIT) &bull; Nhóm N10-N9 (Lớp D25TXCN09-B)</span>
                <a href="admin/login.php" class="topbar-admin-link">
                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/></svg>
                    <span>Đăng nhập Quản trị HR</span>
                </a>
            </div></div>
            <div class="container header-main">
                <a href="index.php" class="brand-logo"><img src="assets/images/logo.png" alt="Logo PTIT"><div class="brand-short"><strong>PTIT TALENT CV</strong><span>CV Management Portal</span></div></a>
                <div class="header-center-title"><h1>WEBSITE QUẢN LÝ HỒ SƠ NHÂN SỰ &amp; ỨNG VIÊN (CV MANAGEMENT)</h1><p>Tra cứu hồ sơ năng lực, tìm kiếm ứng viên theo kỹ năng chuyên môn &amp; kinh nghiệm làm việc</p></div>
                <form action="index.php" method="GET" class="header-search-form">
                    <input type="text" name="q" id="headerSearchInput" value="{e(kw)}" placeholder="Tìm theo kỹ năng (PHP, React, SQL)...">
                    <button type="submit" class="header-search-btn"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg></button>
                </form>
            </div>
        </header>
        <section class="hero-banner"><div class="container hero-content">
            <div class="hero-text"><span class="hero-kicker">Cổng Hồ sơ Nhân sự &amp; Tuyển dụng CNTT</span><h2>Kết nối Nhân sự Công nghệ chất lượng cao &amp; Hồ sơ Năng lực số</h2><p>Hệ thống lưu trữ, phân loại và tìm kiếm thông minh hồ sơ ứng viên (CV) theo kỹ năng lập trình, vị trí chuyên môn, cấp bậc và số năm kinh nghiệm thực tế.</p></div>
            <div class="hero-stats">
                <div class="stat-pill"><strong>{stats['tc']}</strong><span>Hồ sơ Ứng viên</span></div>
                <div class="stat-pill"><strong>{stats['tp']}</strong><span>Vị trí Chuyên môn</span></div>
                <div class="stat-pill"><strong>{stats['td']}</strong><span>Khối / Phòng ban</span></div>
            </div>
        </div></section>
        <main class="container">
            <section class="filter-section">
                <form action="index.php" method="GET" id="studentFilterForm" class="filter-bar">
                    <div class="filter-group"><label>Tìm kiếm theo Kỹ năng / Tên ứng viên / Mã CV</label><input type="text" id="filterKeyword" name="q" class="filter-control" value="{e(kw)}" placeholder="Nhập kỹ năng (PHP, MySQL, ReactJS, Python, Docker...) hoặc tên"></div>
                    <div class="filter-group"><label>Vị trí chuyên môn</label><select id="filterPosition" name="position" class="filter-control"><option value="">-- Tất cả vị trí --</option>{pos_opts}</select></div>
                    <div class="filter-group"><label>Khối / Phòng ban</label><select id="filterDepartment" name="department" class="filter-control"><option value="">-- Tất cả phòng ban --</option>{dp_opts}</select></div>
                    <div class="filter-group"><label>Sắp xếp hồ sơ</label><select id="filterSort" name="sort" class="filter-control"><option value="newest">Hồ sơ mới nhất</option><option value="exp_desc">Kinh nghiệm cao nhất</option><option value="code_asc">Mã CV tăng dần</option><option value="name_asc">Họ tên (A - Z)</option></select></div>
                    <div class="filter-actions"><button type="submit" class="btn btn-primary">Lọc hồ sơ</button><a href="index.php" class="btn btn-outline">Đặt lại</a></div>
                </form>
            </section>
            <div class="result-summary"><span>Hiển thị <strong id="resultCountNumber">{total}</strong> hồ sơ ứng viên phù hợp</span><span>Trang {page} / {total_pages}</span></div>
            <section id="studentGridContainer" class="student-grid">{''.join(cards)}</section>
            <nav id="paginationContainer" class="pagination">{pages_html}</nav>
        </main>
        <footer class="site-footer"><div class="container footer-inner"><div><strong>Học viện Công nghệ Bưu chính Viễn thông (PTIT) &bull; Nhóm N10-N9</strong><br><span>Bài tập thực hành Lập trình Web (INT1434) &bull; Đề tài: Website Hồ sơ Nhân sự (CV Management)</span></div><div><span>&copy; 2026 PTIT Talent CV Management.</span></div></div></footer>
        <script src="assets/js/main.js"></script></body></html>""")

    def render_detail(self, qs):
        cid = int(qs.get("id", ["1"])[0] or 1)
        conn = self.get_db()
        cv = conn.execute("SELECT * FROM candidates WHERE id = ?", (cid,)).fetchone() or conn.execute("SELECT * FROM candidates LIMIT 1").fetchone()
        rel = conn.execute("SELECT * FROM candidates WHERE department = ? AND id != ? LIMIT 4", (cv["department"], cv["id"])).fetchall()
        conn.close()
        skills_html = "".join(f'<a href="index.php?q={urllib.parse.quote(s.strip())}" class="skill-badge-lg">{e(s.strip())}</a>' for s in (cv["skills"] or "").split(",") if s.strip())
        rel_html = "".join(f"""
            <article class="student-card">
                <div class="card-banner"><span class="card-gpa-badge">{r['exp_years']:.1f} năm KN</span></div>
                <div class="card-avatar-wrap"><img src="{e(avatar_url(r['avatar']))}" alt="{e(r['fullname'])}"></div>
                <div class="card-body">
                    <span class="card-code">{e(r['candidate_code'])}</span><h3 class="card-name">{e(r['fullname'])}</h3>
                    <span class="card-class">{e(r['position'])}</span><p class="card-major">{e(r['department'])}</p>
                    <a href="detail.php?id={r['id']}" class="card-footer-btn">Xem Hồ sơ CV &rarr;</a>
                </div>
            </article>""" for r in rel)
        self.send_html(f"""<!DOCTYPE html><html lang="vi"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>{e(cv['fullname'])} | PTIT Talent CV</title><link rel="stylesheet" href="assets/css/style.css"></head><body>
        <header class="site-header">
            <div class="header-topbar"><div class="container topbar-inner">
                <span class="topbar-badge">Học viện Công nghệ Bưu chính Viễn thông (PTIT) &bull; Chi tiết Hồ sơ Ứng viên (CV)</span>
                <a href="admin/login.php" class="topbar-admin-link">Đăng nhập Quản trị HR</a>
            </div></div>
            <div class="container header-main">
                <a href="index.php" class="brand-logo"><img src="assets/images/logo.png" alt="Logo PTIT"><div class="brand-short"><strong>PTIT TALENT CV</strong><span>CV Management Portal</span></div></a>
                <div class="header-center-title"><h1>HỒ SƠ NĂNG LỰC ỨNG VIÊN (CURRICULUM VITAE)</h1><p>Thông tin chuyên môn, kỹ năng công nghệ &amp; kinh nghiệm dự án thực tế</p></div>
                <form action="index.php" method="GET" class="header-search-form"><input type="text" name="q" placeholder="Tìm ứng viên theo kỹ năng..."><button type="submit" class="header-search-btn"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg></button></form>
            </div>
        </header>
        <main class="container">
            <div class="breadcrumb-bar">
                <nav class="breadcrumb"><a href="index.php">Danh sách Hồ sơ CV</a><span>/</span><a href="index.php?department={urllib.parse.quote(cv['department'])}">{e(cv['department'])}</a><span>/</span><span>{e(cv['fullname'])}</span></nav>
                <a href="index.php" class="btn btn-outline">&larr; Quay lại danh sách CV</a>
            </div>
            <section class="profile-detail-wrapper">
                <aside class="profile-left-col">
                    <div class="profile-avatar-box"><img src="{e(avatar_url(cv['avatar']))}" alt="{e(cv['fullname'])}"></div>
                    <h2 class="profile-left-name">{e(cv['fullname'])}</h2>
                    <span class="profile-left-code">Mã hồ sơ: {e(cv['candidate_code'])}</span>
                    <div class="profile-quick-badges"><span class="badge-class">{e(cv['position'])}</span><span class="badge-gpa">{cv['exp_years']:.1f} năm KN ({e(cv['level_name'])})</span></div>
                    <p class="social-links-title">Hồ sơ trực tuyến &amp; Liên hệ</p>
                    <div class="social-links">
                        <a href="{e(cv['facebook_url'])}" class="social-btn fb">Trang cá nhân / LinkedIn</a>
                        <a href="{e(cv['github_url'])}" class="social-btn gh">GitHub Portfolio</a>
                        <a href="mailto:{e(cv['email'])}" class="social-btn mail">Gửi Email mời phỏng vấn</a>
                    </div>
                </aside>
                <div class="profile-right-col">
                    <div class="detail-card">
                        <h3 class="detail-card-title"><span>Thông tin Hồ sơ Nhân sự / Ứng viên</span></h3>
                        <div class="bio-quote">{e(cv['bio'])}</div>
                        <div class="info-list-grid">
                            <div class="info-item"><div class="info-icon">#</div><div class="info-meta"><span>Mã hồ sơ CV</span><strong>{e(cv['candidate_code'])}</strong></div></div>
                            <div class="info-item"><div class="info-icon">UV</div><div class="info-meta"><span>Họ và tên &bull; Giới tính</span><strong>{e(cv['fullname'])} ({e(cv['gender'])})</strong></div></div>
                            <div class="info-item"><div class="info-icon">VT</div><div class="info-meta"><span>Vị trí chuyên môn</span><strong>{e(cv['position'])}</strong></div></div>
                            <div class="info-item"><div class="info-icon">PB</div><div class="info-meta"><span>Khối / Phòng ban</span><strong>{e(cv['department'])}</strong></div></div>
                            <div class="info-item"><div class="info-icon">KN</div><div class="info-meta"><span>Kinh nghiệm &amp; Cấp bậc</span><strong>{cv['exp_years']:.1f} năm ({e(cv['level_name'])})</strong></div></div>
                            <div class="info-item"><div class="info-icon">HV</div><div class="info-meta"><span>Trình độ học vấn</span><strong>{e(cv['education'])}</strong></div></div>
                            <div class="info-item"><div class="info-icon">@</div><div class="info-meta"><span>Email liên hệ</span><strong>{e(cv['email'])}</strong></div></div>
                            <div class="info-item"><div class="info-icon">ĐT</div><div class="info-meta"><span>Điện thoại &bull; Khu vực</span><strong>{e(cv['phone'])} &bull; {e(cv['address'])}</strong></div></div>
                        </div>
                    </div>
                    <div class="detail-card"><h3 class="detail-card-title"><span>Kỹ năng Chuyên môn &amp; Công nghệ (Skills)</span></h3><div class="skills-tag-cloud">{skills_html}</div></div>
                    <div class="detail-card"><h3 class="detail-card-title"><span>Kinh nghiệm Làm việc &amp; Dự án Tiêu biểu</span></h3><p class="hobbies-text">{e(cv['experience_detail'])}</p></div>
                </div>
            </section>
            <section class="related-section"><h3>Ứng viên cùng khối {e(cv['department'])}</h3><div class="student-grid">{rel_html}</div></section>
        </main></body></html>""")

    def render_login(self, error="", username=""):
        err_html = f'<div class="alert alert-error">{e(error)}</div>' if error else ""
        self.send_html(f"""<!DOCTYPE html><html lang="vi"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Đăng nhập Quản trị HR - PTIT CV Management</title><link rel="stylesheet" href="/assets/css/admin.css"></head><body class="login-page">
        <div class="login-card">
            <div class="login-header"><img src="/assets/images/logo.png" alt="Logo PTIT"><h1>Đăng nhập Quản trị HR</h1><p>Hệ thống Quản lý Hồ sơ Nhân sự &amp; Ứng viên (CV Management)</p></div>
            <div class="demo-account-box">Tài khoản mặc định: <code>admin</code> &bull; Mật khẩu: <code>admin123</code></div>
            {err_html}
            <form method="POST" action="/admin/login.php">
                <div class="form-group" style="margin-bottom:16px;"><label>Tên đăng nhập <span class="req">*</span></label><input type="text" name="username" class="admin-input" value="{e(username or 'admin')}" required></div>
                <div class="form-group" style="margin-bottom:16px;"><label>Mật khẩu <span class="req">*</span></label><input type="password" name="password" class="admin-input" value="admin123" required></div>
                <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:22px;font-size:13.5px;">
                    <label style="display:inline-flex;align-items:center;gap:8px;color:#475569;"><input type="checkbox" name="remember" checked><span>Ghi nhớ đăng nhập (7 ngày)</span></label>
                    <a href="/index.php" style="color:#2563eb;font-weight:600;">&larr; Trang chủ CV</a>
                </div>
                <button type="submit" class="btn-admin btn-ptit" style="width:100%;height:44px;font-size:15px;">Đăng nhập vào Hệ thống</button>
            </form>
        </div></body></html>""")

    def render_dashboard(self, qs):
        admin = self.get_admin(qs)
        if not admin:
            return self.redirect("/admin/login.php")
        conn = self.get_db()
        ov = conn.execute("SELECT COUNT(*) AS tc, COUNT(DISTINCT position) AS tp, COUNT(DISTINCT department) AS td, ROUND(AVG(exp_years),1) AS ae FROM candidates").fetchone()
        dstats = conn.execute("SELECT department, COUNT(*) AS cnt, ROUND(AVG(exp_years),1) AS ae FROM candidates GROUP BY department ORDER BY cnt DESC").fetchall()
        recent = conn.execute("SELECT * FROM candidates ORDER BY id ASC LIMIT 5").fetchall()
        conn.close()
        tc = ov["tc"] or 1
        ds_rows = "".join(f"""
            <tr>
                <td><a href="/admin/manage.php?department={urllib.parse.quote(d['department'])}" class="class-pill">{e(d['department'])}</a></td>
                <td><strong>{d['cnt']} CV</strong></td>
                <td>{d['ae']:.1f} năm</td>
                <td style="min-width:110px;"><span style="font-size:12px;color:#64748b;">{round(d['cnt']*100/tc)}%</span>
                <div class="progress-track"><div class="progress-fill" style="width:{round(d['cnt']*100/tc)}%;"></div></div></td>
            </tr>""" for d in dstats)
        rc_rows = "".join(f"""
            <tr>
                <td><div style="display:flex;align-items:center;gap:10px;"><img src="/{e(avatar_url(s['avatar']))}" class="table-avatar"><div class="table-student-info"><strong>{e(s['fullname'])}</strong><span>{e(s['department'])}</span></div></div></td>
                <td><span class="code-pill">{e(s['candidate_code'])}</span></td>
                <td>{e(s['position'])}</td>
                <td><div class="action-btns"><a href="/detail.php?id={s['id']}" class="btn-admin btn-sm btn-view">Xem</a><a href="/admin/form.php?id={s['id']}" class="btn-admin btn-sm btn-edit">Sửa</a></div></td>
            </tr>""" for s in recent)
        self.send_html(f"""<!DOCTYPE html><html lang="vi"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Dashboard Nhân sự - PTIT HR Admin</title><link rel="stylesheet" href="/assets/css/admin.css"></head><body>
        <div class="admin-layout">{sidebar_html('dashboard')}
            <div class="admin-main">
                <header class="admin-topbar">
                    <div class="topbar-page-title"><h2>Bảng điều khiển Thống kê Hồ sơ Nhân sự</h2><p>Tổng quan dữ liệu ứng viên, vị trí chuyên môn và kinh nghiệm trong toàn hệ thống</p></div>
                    <div style="display:flex;align-items:center;gap:12px;"><a href="/admin/form.php" class="btn-admin btn-add-green">+ Thêm ứng viên mới</a><div class="admin-user-pill"><span class="admin-user-dot"></span><strong>{e(admin['fullname'])}</strong></div></div>
                </header>
                <main class="admin-content">
                    <section class="stats-grid">
                        <div class="kpi-card"><div class="kpi-info"><span>Tổng Hồ sơ Ứng viên</span><strong>{ov['tc']}</strong></div><div class="kpi-icon red">CV</div></div>
                        <div class="kpi-card"><div class="kpi-info"><span>Vị trí Chuyên môn</span><strong>{ov['tp']}</strong></div><div class="kpi-icon blue">VT</div></div>
                        <div class="kpi-card"><div class="kpi-info"><span>Khối / Phòng ban</span><strong>{ov['td']}</strong></div><div class="kpi-icon green">PB</div></div>
                        <div class="kpi-card"><div class="kpi-info"><span>Kinh nghiệm TB</span><strong>{ov['ae']:.1f} năm</strong></div><div class="kpi-icon amber">★</div></div>
                    </section>
                    <section class="dashboard-two-cols">
                        <div id="dept-stats" class="panel-card"><div class="panel-header"><h3>Phân bố Ứng viên theo Khối / Phòng ban</h3><a href="/admin/manage.php" class="btn-admin btn-sm btn-secondary">Quản lý chi tiết</a></div>
                        <div class="table-responsive"><table class="admin-table"><thead><tr><th>Khối / Phòng ban</th><th>Số lượng CV</th><th>KN TB</th><th>Tỷ trọng</th></tr></thead><tbody>{ds_rows}</tbody></table></div></div>
                        <div class="panel-card"><div class="panel-header"><h3>Hồ sơ Ứng viên tiêu biểu</h3><a href="/admin/manage.php" class="btn-admin btn-sm btn-ptit">Xem tất cả</a></div>
                        <div class="table-responsive"><table class="admin-table"><thead><tr><th>Ứng viên</th><th>Mã CV</th><th>Vị trí</th><th>Thao tác</th></tr></thead><tbody>{rc_rows}</tbody></table></div></div>
                    </section>
                </main>
            </div>
        </div></body></html>""")

    def render_manage(self, qs):
        admin = self.get_admin(qs)
        if not admin:
            return self.redirect("/admin/login.php")
        rows, total, page, total_pages, _, _, depts, kw, _, dept, _ = self.query_candidates(qs)
        dp_opts = "".join(f'<option value="{e(d)}" {"selected" if d==dept else ""}>{e(d)}</option>' for d in depts)
        trs = []
        for idx, r in enumerate(rows, start=(page - 1) * 8 + 1):
            trs.append(f"""
                <tr>
                    <td>{idx}</td>
                    <td><img src="/{e(avatar_url(r['avatar']))}" class="table-avatar"></td>
                    <td><span class="code-pill">{e(r['candidate_code'])}</span></td>
                    <td><div class="table-student-info"><strong>{e(r['fullname'])}</strong><span>{e(r['email'])}</span></div></td>
                    <td><span class="class-pill">{e(r['position'])}</span><div style="font-size:12.5px;color:#64748b;margin-top:3px;">{e(r['department'])}</div></td>
                    <td style="max-width:220px;"><div style="font-size:12.5px;color:#334155;font-weight:600;">{e(r['skills'])}</div></td>
                    <td><strong>{r['exp_years']:.1f} năm</strong><br><span style="font-size:12px;color:#64748b;">{e(r['level_name'])}</span></td>
                    <td><div class="action-btns">
                        <a href="/detail.php?id={r['id']}" class="btn-admin btn-sm btn-view">Xem</a>
                        <a href="/admin/form.php?id={r['id']}" class="btn-admin btn-sm btn-edit">Sửa</a>
                        <form method="POST" action="/admin/manage.php" style="display:inline;" onsubmit="return confirmDeleteStudent('{e(r['fullname'])}','{e(r['candidate_code'])}');">
                            <input type="hidden" name="action" value="delete"><input type="hidden" name="id" value="{r['id']}">
                            <button type="submit" class="btn-admin btn-sm btn-delete">Xóa</button>
                        </form>
                    </div></td>
                </tr>
            """)
        mpages = "".join(f'<a href="?page={p}" class="{"active" if p==page else ""}">{p}</a>' for p in range(1, total_pages + 1)) if total_pages > 1 else ""
        self.send_html(f"""<!DOCTYPE html><html lang="vi"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Quản lý Hồ sơ Ứng viên - PTIT HR Admin</title><link rel="stylesheet" href="/assets/css/admin.css"></head><body>
        <div class="admin-layout">{sidebar_html('manage')}
            <div class="admin-main">
                <header class="admin-topbar">
                    <div class="topbar-page-title"><h2>Quản lý Hồ sơ Nhân sự &amp; Ứng viên (CV)</h2><p>Tìm kiếm theo kỹ năng, thêm ứng viên mới, chỉnh sửa và xóa hồ sơ</p></div>
                    <div class="admin-user-pill"><span class="admin-user-dot"></span><strong>{e(admin['fullname'])}</strong></div>
                </header>
                <main class="admin-content">
                    <div class="panel-card">
                        <div class="manage-toolbar">
                            <a href="/admin/form.php" class="btn-admin btn-add-green">+ Thêm ứng viên mới</a>
                            <form method="GET" action="/admin/manage.php" class="toolbar-search-group">
                                <input type="text" name="q" class="admin-input" value="{e(kw)}" placeholder="Tìm theo kỹ năng (PHP, React...), tên, mã CV...">
                                <select name="department" class="admin-select" onchange="this.form.submit()"><option value="">-- Tất cả phòng ban --</option>{dp_opts}</select>
                                <button type="submit" class="btn-admin btn-ptit">Tìm kiếm</button>
                            </form>
                        </div>
                        <div class="table-responsive"><table class="admin-table"><thead><tr><th>STT</th><th>Ảnh</th><th>Mã CV</th><th>Họ và tên</th><th>Vị trí / Phòng ban</th><th>Kỹ năng nổi bật</th><th>Kinh nghiệm</th><th>Thao tác</th></tr></thead><tbody>{''.join(trs)}</tbody></table></div>
                        <div class="admin-pagination"><span style="font-size:13.5px;color:#64748b;">Tổng số: <strong>{total}</strong> hồ sơ ứng viên</span>
                        <div class="page-links">{mpages}</div></div>
                    </div>
                </main>
            </div>
        </div><script src="/assets/js/validate.js"></script></body></html>""")

    def render_form(self, qs, error_msg="", override_data=None, override_edit_id=None):
        admin = self.get_admin(qs)
        if not admin:
            return self.redirect("/admin/login.php")
        edit_id = override_edit_id if override_edit_id is not None else int(qs.get("id", ["0"])[0] or 0)
        conn = self.get_db()
        try:
            next_num = (conn.execute("SELECT COUNT(*) FROM candidates").fetchone()[0] or 11) + 1
            while conn.execute("SELECT 1 FROM candidates WHERE candidate_code = ?", (f"CV2026-{next_num:03d}",)).fetchone():
                next_num += 1
            suggested_code = f"CV2026-{next_num:03d}"
            row = conn.execute("SELECT * FROM candidates WHERE id = ?", (edit_id,)).fetchone() if (edit_id and not override_data) else None
        finally:
            conn.close()

        if override_data:
            d = override_data
        elif row:
            d = dict(row)
        elif qs.get("_prefill"):
            d = {
                "candidate_code": suggested_code, "fullname": "Nguyễn Minh Hoàng", "gender": "Nam", "dob": "2005-06-18",
                "position": "Full-stack PHP & VueJS Developer", "department": "Phát triển Phần mềm", "exp_years": "3.0", "level_name": "Mid-level",
                "education": "Kỹ sư CNTT - Học viện Công nghệ Bưu chính Viễn thông (PTIT)",
                "email": "hoangnm.dev@ptit-tech.vn", "phone": "0912888999", "address": "Cầu Giấy, Hà Nội",
                "avatar": "sv1.png",
                "skills": "PHP, MySQL, Laravel, VueJS, RESTful API, Docker",
                "experience_detail": "3 năm phát triển hệ thống Quản trị Nhân sự và Thương mại điện tử phục vụ trên 50.000 người dùng.",
                "bio": "Lập trình viên Full-stack nhiệt huyết, giàu kinh nghiệm tối ưu hiệu năng Web và bảo mật ứng dụng.",
            }
        else:
            d = {
                "candidate_code": suggested_code, "fullname": "", "gender": "Nam", "dob": "", "position": "",
                "department": "Phát triển Phần mềm", "exp_years": "2.0", "level_name": "Junior",
                "education": "Học viện Công nghệ Bưu chính Viễn thông (PTIT)",
                "email": "", "phone": "", "address": "Hà Nội", "avatar": "default-avatar.png", "skills": "", "experience_detail": "", "bio": "",
            }
        universities = [
            "Học viện Công nghệ Bưu chính Viễn thông (PTIT)",
            "Đại học Bách khoa Hà Nội (HUST)",
            "Trường Đại học Công nghệ - ĐHQGHN (UET)",
            "Đại học FPT (FPT University)",
            "Đại học Công nghiệp Hà Nội (HaUI)",
            "Học viện Kỹ thuật Mật mã (ACT)",
            "Đại học Giao thông Vận tải (UTC)",
            "Đại học Kinh tế Quốc dân (NEU)",
            "Đại học Công nghệ Thông tin - ĐHQG TP.HCM (UIT)",
            "Đại học Bách khoa TP.HCM (HCMUT)",
            "Đại học Sư phạm Kỹ thuật TP.HCM (HCMUTE)",
            "Đại học Bách khoa - ĐH Đà Nẵng (DUT)",
        ]
        cur_edu = (d.get("education") or "").strip()
        is_custom_edu = bool(cur_edu and cur_edu not in universities)
        uni_opts = "".join(
            f'<option value="{e(u)}" {"selected" if cur_edu == u else ""}>{e(u)}</option>'
            for u in universities
        )
        uni_opts += f'<option value="__other__" {"selected" if is_custom_edu else ""}>-- Trường khác (Tự nhập tên trường) --</option>'
        custom_style = "" if is_custom_edu else "display:none;"
        custom_val = cur_edu if is_custom_edu else ""
        err_banner = f'<div class="alert alert-error">{e(error_msg)}</div>' if error_msg else ""
        self.send_html(f"""<!DOCTYPE html><html lang="vi"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>{'Chỉnh sửa Hồ sơ Ứng viên' if edit_id else 'Thêm Ứng viên mới'} - PTIT HR Admin</title><link rel="stylesheet" href="/assets/css/admin.css"></head><body>
        <div class="admin-layout">{sidebar_html('form')}
            <div class="admin-main">
                <header class="admin-topbar">
                    <div class="topbar-page-title"><h2>{'Chỉnh sửa Hồ sơ Ứng viên (CV)' if edit_id else 'Thêm Hồ sơ Ứng viên mới'}</h2><p>Nhập thông tin ứng viên, kỹ năng chuyên môn và tải lên ảnh đại diện</p></div>
                    <a href="/admin/manage.php" class="btn-admin btn-secondary">&larr; Quay lại danh sách</a>
                </header>
                <main class="admin-content">
                    {err_banner}
                    <div class="panel-card">
                        <div class="panel-header"><h3>Thông tin Hồ sơ Ứng viên &amp; Kỹ năng Chuyên môn</h3></div>
                        <form id="studentAdminForm" method="POST" action="/admin/form.php" enctype="multipart/form-data" class="form-body" novalidate>
                            <input type="hidden" name="id" value="{edit_id}">
                            <div class="form-grid-layout">
                                <div class="avatar-upload-box">
                                    <img id="avatarPreviewImg" src="/{e(avatar_url(d['avatar']))}" class="avatar-preview-img">
                                    <label for="avatarInput" class="btn-admin btn-secondary" style="width:100%;cursor:pointer;">Chọn ảnh ứng viên...</label>
                                    <input type="file" id="avatarInput" name="avatar" accept="image/*" style="display:none;">
                                    <p class="upload-hint">Hỗ trợ JPG, PNG, WEBP (Tối đa 2MB). Ảnh sẽ tự động hiển thị xem trước.</p>
                                    <div id="err_avatar" class="field-error"></div>
                                </div>
                                <div class="form-fields-grid">
                                    <div class="form-group"><label>Mã hồ sơ ứng viên <span class="req">*</span></label><input type="text" id="student_code" name="candidate_code" class="admin-input" value="{e(d['candidate_code'])}" placeholder="VD: {e(suggested_code)}"><span id="err_student_code" class="field-error"></span></div>
                                    <div class="form-group"><label>Họ và tên ứng viên <span class="req">*</span></label><input type="text" id="fullname" name="fullname" class="admin-input" value="{e(d['fullname'])}" placeholder="VD: Nguyễn Minh Hoàng"><span id="err_fullname" class="field-error"></span></div>
                                    <div class="form-group"><label>Vị trí chuyên môn <span class="req">*</span></label><input type="text" id="class_name" name="position" class="admin-input" value="{e(d['position'])}" placeholder="VD: Full-stack Web Developer"><span id="err_class_name" class="field-error"></span></div>
                                    <div class="form-group"><label>Khối / Phòng ban <span class="req">*</span></label><input type="text" name="department" class="admin-input" value="{e(d['department'])}"></div>
                                    <div class="form-group"><label>Số năm kinh nghiệm <span class="req">*</span></label><input type="number" step="0.5" id="gpa" name="exp_years" class="admin-input" value="{e(d['exp_years'])}"><span id="err_gpa" class="field-error"></span></div>
                                    <div class="form-group"><label>Cấp độ (Level)</label><input type="text" name="level_name" class="admin-input" value="{e(d['level_name'])}"></div>
                                    <div class="form-group"><label>Email liên hệ <span class="req">*</span></label><input type="email" id="email" name="email" class="admin-input" value="{e(d['email'])}"><span id="err_email" class="field-error"></span></div>
                                    <div class="form-group"><label>Số điện thoại</label><input type="text" id="phone" name="phone" class="admin-input" value="{e(d['phone'])}"><span id="err_phone" class="field-error"></span></div>
                                    <div class="form-group">
                                        <label for="education_select">Trường đào tạo / Học vấn <span class="req">*</span></label>
                                        <select id="education_select" name="education_select" class="admin-select" onchange="toggleCustomSchool(this)">{uni_opts}</select>
                                        <input type="text" id="education_custom" name="education_custom" class="admin-input" style="margin-top:8px;{custom_style}" value="{e(custom_val)}" placeholder="Nhập tên trường / trình độ học vấn khác...">
                                    </div>
                                    <div class="form-group"><label>Khu vực làm việc</label><input type="text" name="address" class="admin-input" value="{e(d.get('address',''))}" placeholder="VD: Cầu Giấy, Hà Nội"></div>
                                    <div class="form-group full-width"><label>Kỹ năng chuyên môn (cách nhau bởi dấu phẩy) <span class="req">*</span></label><input type="text" name="skills" class="admin-input" value="{e(d['skills'])}"></div>
                                    <div class="form-group full-width"><label>Kinh nghiệm làm việc &amp; Dự án tiêu biểu</label><textarea name="experience_detail" rows="2" class="admin-textarea">{e(d['experience_detail'])}</textarea></div>
                                </div>
                            </div>
                            <div class="form-actions-bar"><a href="/admin/manage.php" class="btn-admin btn-secondary">Hủy bỏ</a><button type="submit" class="btn-admin btn-ptit">Lưu hồ sơ ứng viên</button></div>
                        </form>
                    </div>
                </main>
            </div>
        </div><script src="/assets/js/validate.js"></script>
        <script>
        function toggleCustomSchool(sel) {{
            var box = document.getElementById('education_custom');
            if (!box) return;
            if (sel.value === '__other__') {{ box.style.display = 'block'; box.focus(); }}
            else {{ box.style.display = 'none'; }}
        }}
        </script></body></html>""")


class ExclusiveThreadingHTTPServer(ThreadingHTTPServer):
    allow_reuse_address = False


if __name__ == "__main__":
    init_db()
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8080
    server = ExclusiveThreadingHTTPServer(("127.0.0.1", port), DemoHandler)
    print(f"Server demo CV Management dang chay tai: http://localhost:{port}")
    print(f"Trang Quan tri HR: http://localhost:{port}/admin/login.php (admin / admin123)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
