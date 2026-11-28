<?php
/**
 * Trang chủ (User): Hiển thị danh sách Hồ sơ Nhân sự & Ứng viên (CV Management) dạng lưới (Grid/Card),
 * tích hợp Tìm kiếm theo Kỹ năng / Họ tên / Mã CV, Lọc theo Vị trí / Phòng ban và Phân trang.
 */
session_start();
require_once __DIR__ . '/config/db.php';

$keyword    = trim($_GET['q'] ?? '');
$position   = trim($_GET['position'] ?? '');
$department = trim($_GET['department'] ?? '');
$sort       = trim($_GET['sort'] ?? 'newest');
$page       = max(1, (int)($_GET['page'] ?? 1));
$perPage    = 8;

// Thống kê nhanh cho Hero Banner
$statsRow = $conn->query("
    SELECT
        COUNT(*) AS total_candidates,
        COUNT(DISTINCT position) AS total_positions,
        COUNT(DISTINCT department) AS total_departments
    FROM candidates
")->fetch_assoc();

// Danh sách Vị trí và Phòng ban phục vụ Dropdown Filter
$positionList = [];
$resPos = $conn->query("SELECT DISTINCT position FROM candidates ORDER BY position ASC");
while ($r = $resPos->fetch_assoc()) {
    $positionList[] = $r['position'];
}

$deptList = [];
$resDept = $conn->query("SELECT DISTINCT department FROM candidates ORDER BY department ASC");
while ($r = $resDept->fetch_assoc()) {
    $deptList[] = $r['department'];
}

// Xây dựng điều kiện truy vấn an toàn với Prepared Statement
$conditions = [];
$params     = [];
$types      = '';

if ($keyword !== '') {
    $conditions[] = "(skills LIKE ? OR fullname LIKE ? OR candidate_code LIKE ? OR position LIKE ?)";
    $like = '%' . $keyword . '%';
    $params[] = $like;
    $params[] = $like;
    $params[] = $like;
    $params[] = $like;
    $types .= 'ssss';
}

if ($position !== '') {
    $conditions[] = "position = ?";
    $params[] = $position;
    $types .= 's';
}

if ($department !== '') {
    $conditions[] = "department = ?";
    $params[] = $department;
    $types .= 's';
}

$whereSql = $conditions ? ('WHERE ' . implode(' AND ', $conditions)) : '';

$orderMap = [
    'newest'   => 'id DESC',
    'exp_desc' => 'exp_years DESC, id DESC',
    'code_asc' => 'candidate_code ASC',
    'name_asc' => 'fullname ASC',
];
$orderBy = $orderMap[$sort] ?? 'id DESC';

$countStmt = $conn->prepare("SELECT COUNT(*) AS total FROM candidates $whereSql");
if ($types !== '') {
    $countStmt->bind_param($types, ...$params);
}
$countStmt->execute();
$totalRecords = (int)($countStmt->get_result()->fetch_assoc()['total'] ?? 0);
$countStmt->close();

$totalPages = max(1, (int)ceil($totalRecords / $perPage));
if ($page > $totalPages) {
    $page = $totalPages;
}
$offset = ($page - 1) * $perPage;

$sql = "SELECT * FROM candidates $whereSql ORDER BY $orderBy LIMIT ? OFFSET ?";
$stmt = $conn->prepare($sql);
$bindTypes = $types . 'ii';
$bindParams = array_merge($params, [$perPage, $offset]);
$stmt->bind_param($bindTypes, ...$bindParams);
$stmt->execute();
$candidatesResult = $stmt->get_result();
?>
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Hệ thống Quản lý Hồ sơ Nhân sự &amp; Ứng viên (CV Management) - PTIT</title>
    <link rel="stylesheet" href="assets/css/style.css">
</head>
<body>

    <!-- HEADER -->
    <header class="site-header">
        <div class="header-topbar">
            <div class="container topbar-inner">
                <span class="topbar-badge">
                    Học viện Công nghệ Bưu chính Viễn thông (PTIT) &bull; Nhóm N10-N9 (Lớp D25TXCN09-B)
                </span>
                <?php if (!empty($_SESSION['admin'])): ?>
                    <a href="admin/dashboard.php" class="topbar-admin-link">
                        <span>Bảng điều khiển HR Admin (<?php echo e($_SESSION['admin']['username']); ?>)</span> &rarr;
                    </a>
                <?php else: ?>
                    <a href="admin/login.php" class="topbar-admin-link">
                        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/></svg>
                        <span>Đăng nhập Quản trị HR</span>
                    </a>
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
                <h1>WEBSITE QUẢN LÝ HỒ SƠ NHÂN SỰ &amp; ỨNG VIÊN (CV MANAGEMENT)</h1>
                <p>Tra cứu hồ sơ năng lực, tìm kiếm ứng viên theo kỹ năng chuyên môn &amp; kinh nghiệm làm việc</p>
            </div>

            <form action="index.php" method="GET" class="header-search-form">
                <input
                    type="text"
                    name="q"
                    id="headerSearchInput"
                    value="<?php echo e($keyword); ?>"
                    placeholder="Tìm theo kỹ năng (PHP, React, SQL)..."
                    aria-label="Tìm kiếm ứng viên theo kỹ năng"
                >
                <button type="submit" class="header-search-btn" title="Tìm kiếm">
                    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>
                </button>
            </form>
        </div>
    </header>

    <!-- HERO BANNER -->
    <section class="hero-banner">
        <div class="container hero-content">
            <div class="hero-text">
                <span class="hero-kicker">Cổng Hồ sơ Nhân sự &amp; Tuyển dụng CNTT</span>
                <h2>Kết nối Nhân sự Công nghệ chất lượng cao &amp; Hồ sơ Năng lực số</h2>
                <p>Hệ thống lưu trữ, phân loại và tìm kiếm thông minh hồ sơ ứng viên (CV) theo kỹ năng lập trình, vị trí chuyên môn, cấp bậc và số năm kinh nghiệm thực tế.</p>
            </div>
            <div class="hero-stats">
                <div class="stat-pill">
                    <strong><?php echo (int)($statsRow['total_candidates'] ?? 0); ?></strong>
                    <span>Hồ sơ Ứng viên</span>
                </div>
                <div class="stat-pill">
                    <strong><?php echo (int)($statsRow['total_positions'] ?? 0); ?></strong>
                    <span>Vị trí Chuyên môn</span>
                </div>
                <div class="stat-pill">
                    <strong><?php echo (int)($statsRow['total_departments'] ?? 0); ?></strong>
                    <span>Khối / Phòng ban</span>
                </div>
            </div>
        </div>
    </section>

    <!-- MAIN CONTENT -->
    <main class="container">
        <!-- BỘ LỌC & TÌM KIẾM THEO KỸ NĂNG -->
        <section class="filter-section">
            <form action="index.php" method="GET" id="studentFilterForm" class="filter-bar">
                <div class="filter-group">
                    <label for="filterKeyword">Tìm kiếm theo Kỹ năng / Tên ứng viên / Mã CV</label>
                    <input
                        type="text"
                        id="filterKeyword"
                        name="q"
                        class="filter-control"
                        value="<?php echo e($keyword); ?>"
                        placeholder="Nhập kỹ năng (PHP, MySQL, ReactJS, Python, Docker...) hoặc tên"
                    >
                </div>

                <div class="filter-group">
                    <label for="filterPosition">Vị trí chuyên môn</label>
                    <select id="filterPosition" name="position" class="filter-control">
                        <option value="">-- Tất cả vị trí --</option>
                        <?php foreach ($positionList as $pos): ?>
                            <option value="<?php echo e($pos); ?>" <?php echo $position === $pos ? 'selected' : ''; ?>>
                                <?php echo e($pos); ?>
                            </option>
                        <?php endforeach; ?>
                    </select>
                </div>

                <div class="filter-group">
                    <label for="filterDepartment">Khối / Phòng ban</label>
                    <select id="filterDepartment" name="department" class="filter-control">
                        <option value="">-- Tất cả phòng ban --</option>
                        <?php foreach ($deptList as $dp): ?>
                            <option value="<?php echo e($dp); ?>" <?php echo $department === $dp ? 'selected' : ''; ?>>
                                <?php echo e($dp); ?>
                            </option>
                        <?php endforeach; ?>
                    </select>
                </div>

                <div class="filter-group">
                    <label for="filterSort">Sắp xếp hồ sơ</label>
                    <select id="filterSort" name="sort" class="filter-control">
                        <option value="newest" <?php echo $sort === 'newest' ? 'selected' : ''; ?>>Hồ sơ mới nhất</option>
                        <option value="exp_desc" <?php echo $sort === 'exp_desc' ? 'selected' : ''; ?>>Kinh nghiệm cao nhất</option>
                        <option value="code_asc" <?php echo $sort === 'code_asc' ? 'selected' : ''; ?>>Mã CV tăng dần</option>
                        <option value="name_asc" <?php echo $sort === 'name_asc' ? 'selected' : ''; ?>>Họ tên (A - Z)</option>
                    </select>
                </div>

                <div class="filter-actions">
                    <button type="submit" class="btn btn-primary">Lọc hồ sơ</button>
                    <a href="index.php" class="btn btn-outline">Đặt lại</a>
                </div>
            </form>
        </section>

        <div class="result-summary">
            <span>Hiển thị <strong id="resultCountNumber"><?php echo $totalRecords; ?></strong> hồ sơ ứng viên phù hợp</span>
            <span>Trang <?php echo $page; ?> / <?php echo $totalPages; ?></span>
        </div>

        <!-- DANH SÁCH LƯỚI ỨNG VIÊN (GRID / CARD) -->
        <section id="studentGridContainer" class="student-grid">
            <?php if ($candidatesResult->num_rows > 0): ?>
                <?php while ($row = $candidatesResult->fetch_assoc()): ?>
                    <?php
                    $skillsArr = array_values(array_filter(array_map('trim', explode(',', (string)$row['skills']))));
                    $visibleSkills = array_slice($skillsArr, 0, 3);
                    $extraCount = count($skillsArr) - count($visibleSkills);
                    ?>
                    <article class="student-card">
                        <div class="card-banner">
                            <span class="card-gpa-badge">
                                <?php echo number_format((float)$row['exp_years'], 1); ?> năm KN
                            </span>
                        </div>
                        <div class="card-avatar-wrap">
                            <img src="<?php echo e(get_avatar_url($row['avatar'])); ?>" alt="<?php echo e($row['fullname']); ?>">
                        </div>
                        <div class="card-body">
                            <span class="card-code"><?php echo e($row['candidate_code']); ?></span>
                            <h3 class="card-name"><?php echo e($row['fullname']); ?></h3>
                            <span class="card-class"><?php echo e($row['position']); ?></span>
                            <p class="card-major"><?php echo e($row['department']); ?></p>

                            <div class="card-skills">
                                <?php foreach ($visibleSkills as $sk): ?>
                                    <span class="skill-chip"><?php echo e($sk); ?></span>
                                <?php endforeach; ?>
                                <?php if ($extraCount > 0): ?>
                                    <span class="skill-chip">+<?php echo $extraCount; ?></span>
                                <?php endif; ?>
                            </div>

                            <a href="detail.php?id=<?php echo (int)$row['id']; ?>" class="card-footer-btn">
                                <span>Xem Hồ sơ CV</span>
                                <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3"><path d="M5 12h14M13 5l7 7-7 7"/></svg>
                            </a>
                        </div>
                    </article>
                <?php endwhile; ?>
            <?php else: ?>
                <div class="empty-state" style="grid-column: 1 / -1;">
                    <h3>Không tìm thấy hồ sơ ứng viên phù hợp</h3>
                    <p>Hãy thử tìm với kỹ năng khác (VD: PHP, ReactJS, Python, SQL) hoặc đặt lại bộ lọc.</p>
                    <a href="index.php" class="btn btn-primary">Xem toàn bộ hồ sơ</a>
                </div>
            <?php endif; ?>
        </section>

        <!-- PHÂN TRANG -->
        <nav id="paginationContainer" class="pagination" aria-label="Phân trang danh sách">
            <?php if ($totalPages > 1): ?>
                <?php for ($p = 1; $p <= $totalPages; $p++): ?>
                    <?php
                    $queryParams = array_filter([
                        'q'          => $keyword,
                        'position'   => $position,
                        'department' => $department,
                        'sort'       => $sort !== 'newest' ? $sort : '',
                        'page'       => $p,
                    ]);
                    ?>
                    <a href="?<?php echo e(http_build_query($queryParams)); ?>" class="page-link <?php echo $p === $page ? 'active' : ''; ?>">
                        <?php echo $p; ?>
                    </a>
                <?php endfor; ?>
            <?php endif; ?>
        </nav>
    </main>

    <!-- FOOTER -->
    <footer class="site-footer">
        <div class="container footer-inner">
            <div>
                <strong>Học viện Công nghệ Bưu chính Viễn thông (PTIT) &bull; Nhóm N10-N9</strong><br>
                <span>Bài tập thực hành Lập trình Web (INT1434) &bull; Đề tài: Website Hồ sơ Nhân sự (CV Management)</span>
            </div>
            <div>
                <span>&copy; <?php echo date('Y'); ?> PTIT Talent CV Management.</span>
            </div>
        </div>
    </footer>

    <script src="assets/js/main.js"></script>
</body>
</html>
<?php $stmt->close(); ?>
