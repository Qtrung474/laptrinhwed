<?php
/**
 * Trang Chi tiết Hồ sơ Ứng viên (User): Hiển thị đầy đủ CV cá nhân theo bố cục Flexbox 2 cột
 * - Cột trái (1/3): Ảnh đại diện lớn (hover zoom), tên, mã CV, vị trí, kinh nghiệm, liên kết MXH/GitHub
 * - Cột phải (2/3): Tóm tắt năng lực, thông tin chi tiết có icon, Kỹ năng chuyên môn và Kinh nghiệm dự án
 */
session_start();
require_once __DIR__ . '/config/db.php';

$id = isset($_GET['id']) ? (int)$_GET['id'] : 0;
$candidate = null;

if ($id > 0) {
    $stmt = $conn->prepare("
        SELECT c.*, u.fullname AS creator_name
        FROM candidates c
        LEFT JOIN users u ON c.created_by = u.id
        WHERE c.id = ?
        LIMIT 1
    ");
    $stmt->bind_param("i", $id);
    $stmt->execute();
    $candidate = $stmt->get_result()->fetch_assoc();
    $stmt->close();
}

// Lấy danh sách ứng viên cùng Khối/Phòng ban
$relatedCandidates = [];
if ($candidate) {
    $relStmt = $conn->prepare("
        SELECT id, candidate_code, fullname, position, department, exp_years, level_name, avatar
        FROM candidates
        WHERE department = ? AND id != ?
        ORDER BY id DESC
        LIMIT 4
    ");
    $relStmt->bind_param("si", $candidate['department'], $id);
    $relStmt->execute();
    $relRes = $relStmt->get_result();
    while ($r = $relRes->fetch_assoc()) {
        $relatedCandidates[] = $r;
    }
    $relStmt->close();
}
?>
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title><?php echo $candidate ? e($candidate['fullname'] . ' - ' . $candidate['candidate_code']) : 'Không tìm thấy CV'; ?> | PTIT Talent CV</title>
    <link rel="stylesheet" href="assets/css/style.css">
</head>
<body>

    <header class="site-header">
        <div class="header-topbar">
            <div class="container topbar-inner">
                <span class="topbar-badge">Học viện Công nghệ Bưu chính Viễn thông (PTIT) &bull; Chi tiết Hồ sơ Ứng viên (CV)</span>
                <?php if (!empty($_SESSION['admin'])): ?>
                    <a href="admin/form.php?id=<?php echo (int)$id; ?>" class="topbar-admin-link">Chỉnh sửa CV này &rarr;</a>
                <?php else: ?>
                    <a href="admin/login.php" class="topbar-admin-link">Đăng nhập Quản trị HR</a>
                <?php endif; ?>
            </div>
        </div>

        <div class="container header-main">
            <a href="index.php" class="brand-logo">
                <img src="assets/images/logo.png" alt="Logo PTIT">
                <div class="brand-short">
                    <strong>PTIT TALENT CV</strong>
                    <span>CV Management Portal</span>
                </div>
            </a>

            <div class="header-center-title">
                <h1>HỒ SƠ NĂNG LỰC ỨNG VIÊN (CURRICULUM VITAE)</h1>
                <p>Thông tin chuyên môn, kỹ năng công nghệ &amp; kinh nghiệm dự án thực tế</p>
            </div>

            <form action="index.php" method="GET" class="header-search-form">
                <input type="text" name="q" placeholder="Tìm ứng viên theo kỹ năng...">
                <button type="submit" class="header-search-btn" title="Tìm kiếm">
                    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>
                </button>
            </form>
        </div>
    </header>

    <main class="container">
        <div class="breadcrumb-bar">
            <nav class="breadcrumb">
                <a href="index.php">Danh sách Hồ sơ CV</a>
                <span>/</span>
                <?php if ($candidate): ?>
                    <a href="index.php?department=<?php echo urlencode($candidate['department']); ?>"><?php echo e($candidate['department']); ?></a>
                    <span>/</span>
                    <span><?php echo e($candidate['fullname']); ?></span>
                <?php else: ?>
                    <span>Không tìm thấy</span>
                <?php endif; ?>
            </nav>
            <a href="index.php" class="btn btn-outline">&larr; Quay lại danh sách CV</a>
        </div>

        <?php if (!$candidate): ?>
            <div class="empty-state">
                <h3>Hồ sơ ứng viên không tồn tại hoặc đã bị xóa</h3>
                <p>Vui lòng kiểm tra lại đường dẫn hoặc quay về trang chủ để tra cứu hồ sơ khác.</p>
                <a href="index.php" class="btn btn-primary">Về Trang chủ</a>
            </div>
        <?php else: ?>
            <?php
            $skillsList = array_values(array_filter(array_map('trim', explode(',', (string)$candidate['skills']))));
            ?>
            <!-- BỐ CỤC 2 CỘT FLEXBOX (1/3 Trái - 2/3 Phải) -->
            <section class="profile-detail-wrapper">
                <!-- CỘT TRÁI (1/3): Ảnh đại diện lớn + Vị trí + Liên kết MXH -->
                <aside class="profile-left-col">
                    <div class="profile-avatar-box">
                        <img src="<?php echo e(get_avatar_url($candidate['avatar'])); ?>" alt="<?php echo e($candidate['fullname']); ?>">
                    </div>
                    <h2 class="profile-left-name"><?php echo e($candidate['fullname']); ?></h2>
                    <span class="profile-left-code">Mã hồ sơ: <?php echo e($candidate['candidate_code']); ?></span>

                    <div class="profile-quick-badges">
                        <span class="badge-class"><?php echo e($candidate['position']); ?></span>
                        <span class="badge-gpa"><?php echo number_format((float)$candidate['exp_years'], 1); ?> năm KN (<?php echo e($candidate['level_name']); ?>)</span>
                    </div>

                    <p class="social-links-title">Hồ sơ trực tuyến &amp; Liên hệ</p>
                    <div class="social-links">
                        <?php if (!empty($candidate['facebook_url'])): ?>
                            <a href="<?php echo e($candidate['facebook_url']); ?>" target="_blank" rel="noopener noreferrer" class="social-btn fb">
                                <span>Trang cá nhân / LinkedIn</span>
                            </a>
                        <?php endif; ?>

                        <?php if (!empty($candidate['github_url'])): ?>
                            <a href="<?php echo e($candidate['github_url']); ?>" target="_blank" rel="noopener noreferrer" class="social-btn gh">
                                <span>GitHub Portfolio</span>
                            </a>
                        <?php endif; ?>

                        <a href="mailto:<?php echo e($candidate['email']); ?>" class="social-btn mail">
                            <span>Gửi Email mời phỏng vấn</span>
                        </a>
                    </div>
                </aside>

                <!-- CỘT PHẢI (2/3): Thông tin chi tiết có icon + Kỹ năng + Kinh nghiệm -->
                <div class="profile-right-col">
                    <div class="detail-card">
                        <h3 class="detail-card-title">
                            <span>Thông tin Hồ sơ Nhân sự / Ứng viên</span>
                        </h3>

                        <?php if (!empty($candidate['bio'])): ?>
                            <div class="bio-quote"><?php echo nl2br(e($candidate['bio'])); ?></div>
                        <?php endif; ?>

                        <div class="info-list-grid">
                            <div class="info-item">
                                <div class="info-icon">#</div>
                                <div class="info-meta">
                                    <span>Mã hồ sơ CV</span>
                                    <strong><?php echo e($candidate['candidate_code']); ?></strong>
                                </div>
                            </div>

                            <div class="info-item">
                                <div class="info-icon">UV</div>
                                <div class="info-meta">
                                    <span>Họ và tên &bull; Giới tính</span>
                                    <strong><?php echo e($candidate['fullname']); ?> (<?php echo e($candidate['gender']); ?>)</strong>
                                </div>
                            </div>

                            <div class="info-item">
                                <div class="info-icon">VT</div>
                                <div class="info-meta">
                                    <span>Vị trí chuyên môn</span>
                                    <strong><?php echo e($candidate['position']); ?></strong>
                                </div>
                            </div>

                            <div class="info-item">
                                <div class="info-icon">PB</div>
                                <div class="info-meta">
                                    <span>Khối / Phòng ban</span>
                                    <strong><?php echo e($candidate['department']); ?></strong>
                                </div>
                            </div>

                            <div class="info-item">
                                <div class="info-icon">KN</div>
                                <div class="info-meta">
                                    <span>Kinh nghiệm &amp; Cấp bậc</span>
                                    <strong><?php echo number_format((float)$candidate['exp_years'], 1); ?> năm (<?php echo e($candidate['level_name']); ?>)</strong>
                                </div>
                            </div>

                            <div class="info-item">
                                <div class="info-icon">HV</div>
                                <div class="info-meta">
                                    <span>Trình độ học vấn</span>
                                    <strong><?php echo e($candidate['education']); ?></strong>
                                </div>
                            </div>

                            <div class="info-item">
                                <div class="info-icon">@</div>
                                <div class="info-meta">
                                    <span>Email liên hệ</span>
                                    <strong><?php echo e($candidate['email']); ?></strong>
                                </div>
                            </div>

                            <div class="info-item">
                                <div class="info-icon">ĐT</div>
                                <div class="info-meta">
                                    <span>Số điện thoại &bull; Khu vực</span>
                                    <strong><?php echo e($candidate['phone'] ?: 'Chưa cập nhật'); ?> &bull; <?php echo e($candidate['address'] ?: 'Hà Nội'); ?></strong>
                                </div>
                            </div>
                        </div>
                    </div>

                    <!-- KHỐI KỸ NĂNG CHUYÊN MÔN -->
                    <div class="detail-card">
                        <h3 class="detail-card-title">
                            <span>Kỹ năng Chuyên môn &amp; Công nghệ (Skills)</span>
                        </h3>
                        <?php if ($skillsList): ?>
                            <div class="skills-tag-cloud">
                                <?php foreach ($skillsList as $sk): ?>
                                    <a href="index.php?q=<?php echo urlencode($sk); ?>" class="skill-badge-lg" title="Tìm các ứng viên có kỹ năng <?php echo e($sk); ?>">
                                        <?php echo e($sk); ?>
                                    </a>
                                <?php endforeach; ?>
                            </div>
                        <?php else: ?>
                            <p class="hobbies-text">Đang cập nhật kỹ năng chuyên môn.</p>
                        <?php endif; ?>
                    </div>

                    <!-- KHỐI KINH NGHIỆM LÀM VIỆC & DỰ ÁN -->
                    <div class="detail-card">
                        <h3 class="detail-card-title">
                            <span>Kinh nghiệm Làm việc &amp; Dự án Tiêu biểu</span>
                        </h3>
                        <p class="hobbies-text"><?php echo nl2br(e($candidate['experience_detail'] ?: 'Tham gia phát triển các dự án phần mềm và hệ thống Web doanh nghiệp.')); ?></p>
                    </div>
                </div>
            </section>

            <?php if ($relatedCandidates): ?>
                <section class="related-section">
                    <h3>Ứng viên cùng khối <?php echo e($candidate['department']); ?></h3>
                    <div class="student-grid">
                        <?php foreach ($relatedCandidates as $rc): ?>
                            <article class="student-card">
                                <div class="card-banner">
                                    <span class="card-gpa-badge"><?php echo number_format((float)$rc['exp_years'], 1); ?> năm KN</span>
                                </div>
                                <div class="card-avatar-wrap">
                                    <img src="<?php echo e(get_avatar_url($rc['avatar'])); ?>" alt="<?php echo e($rc['fullname']); ?>">
                                </div>
                                <div class="card-body">
                                    <span class="card-code"><?php echo e($rc['candidate_code']); ?></span>
                                    <h3 class="card-name"><?php echo e($rc['fullname']); ?></h3>
                                    <span class="card-class"><?php echo e($rc['position']); ?></span>
                                    <p class="card-major"><?php echo e($rc['department']); ?></p>
                                    <a href="detail.php?id=<?php echo (int)$rc['id']; ?>" class="card-footer-btn">Xem Hồ sơ CV &rarr;</a>
                                </div>
                            </article>
                        <?php endforeach; ?>
                    </div>
                </section>
            <?php endif; ?>
        <?php endif; ?>
    </main>

    <footer class="site-footer">
        <div class="container footer-inner">
            <div>
                <strong>Học viện Công nghệ Bưu chính Viễn thông (PTIT) &bull; Nhóm N10-N9</strong><br>
                <span>Bài tập thực hành Lập trình Web (INT1434) &bull; Website Hồ sơ Nhân sự (CV Management)</span>
            </div>
            <div>
                <span>&copy; <?php echo date('Y'); ?> PTIT Talent CV Management.</span>
            </div>
        </div>
    </footer>

</body>
</html>
