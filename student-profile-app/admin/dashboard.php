<?php
/**
 * Bảng điều khiển Quản trị Nhân sự (Dashboard): Thống kê tổng quan & số lượng ứng viên theo Phòng ban
 */
require_once __DIR__ . '/auth.php';
require_admin();

$flash = get_flash();

$overview = $conn->query("
    SELECT
        COUNT(*) AS total_candidates,
        COUNT(DISTINCT position) AS total_positions,
        COUNT(DISTINCT department) AS total_departments,
        ROUND(AVG(exp_years), 1) AS avg_exp
    FROM candidates
")->fetch_assoc();

$totalCandidates = (int)($overview['total_candidates'] ?? 0);

// Thống kê số lượng ứng viên & kinh nghiệm trung bình theo Phòng ban
$deptStats = [];
$resDept = $conn->query("
    SELECT
        department,
        COUNT(*) AS candidate_count,
        ROUND(AVG(exp_years), 1) AS avg_exp
    FROM candidates
    GROUP BY department
    ORDER BY candidate_count DESC, department ASC
");
while ($row = $resDept->fetch_assoc()) {
    $deptStats[] = $row;
}

// 5 hồ sơ ứng viên mới thêm gần nhất
$recentCandidates = [];
$resRecent = $conn->query("SELECT id, candidate_code, fullname, position, department, avatar, created_at FROM candidates ORDER BY id DESC LIMIT 5");
while ($row = $resRecent->fetch_assoc()) {
    $recentCandidates[] = $row;
}
?>
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Dashboard Nhân sự - PTIT HR Admin</title>
    <link rel="stylesheet" href="../assets/css/admin.css">
</head>
<body>

<div class="admin-layout">
    <?php render_admin_sidebar('dashboard'); ?>

    <div class="admin-main">
        <header class="admin-topbar">
            <div class="topbar-page-title">
                <h2>Bảng điều khiển Thống kê Hồ sơ Nhân sự</h2>
                <p>Tổng quan dữ liệu ứng viên, vị trí chuyên môn và kinh nghiệm trong toàn hệ thống</p>
            </div>
            <div style="display:flex;align-items:center;gap:12px;">
                <a href="form.php" class="btn-admin btn-add-green">+ Thêm ứng viên mới</a>
                <div class="admin-user-pill">
                    <span class="admin-user-dot"></span>
                    <strong><?php echo e($_SESSION['admin']['fullname'] ?? $_SESSION['admin']['username']); ?></strong>
                </div>
            </div>
        </header>

        <main class="admin-content">
            <?php if ($flash): ?>
                <div class="alert alert-<?php echo e($flash['type']); ?>">
                    <span><?php echo e($flash['message']); ?></span>
                </div>
            <?php endif; ?>

            <!-- 4 THẺ CHỈ SỐ KPI -->
            <section class="stats-grid">
                <div class="kpi-card">
                    <div class="kpi-info">
                        <span>Tổng Hồ sơ Ứng viên</span>
                        <strong><?php echo $totalCandidates; ?></strong>
                    </div>
                    <div class="kpi-icon red">CV</div>
                </div>

                <div class="kpi-card">
                    <div class="kpi-info">
                        <span>Vị trí Chuyên môn</span>
                        <strong><?php echo (int)($overview['total_positions'] ?? 0); ?></strong>
                    </div>
                    <div class="kpi-icon blue">VT</div>
                </div>

                <div class="kpi-card">
                    <div class="kpi-info">
                        <span>Khối / Phòng ban</span>
                        <strong><?php echo (int)($overview['total_departments'] ?? 0); ?></strong>
                    </div>
                    <div class="kpi-icon green">PB</div>
                </div>

                <div class="kpi-card">
                    <div class="kpi-info">
                        <span>Kinh nghiệm TB</span>
                        <strong><?php echo number_format((float)($overview['avg_exp'] ?? 0), 1); ?> năm</strong>
                    </div>
                    <div class="kpi-icon amber">★</div>
                </div>
            </section>

            <section class="dashboard-two-cols">
                <!-- THỐNG KÊ THEO PHÒNG BAN -->
                <div id="dept-stats" class="panel-card">
                    <div class="panel-header">
                        <h3>Phân bố Ứng viên theo Khối / Phòng ban</h3>
                        <a href="manage.php" class="btn-admin btn-sm btn-secondary">Quản lý chi tiết</a>
                    </div>
                    <div class="table-responsive">
                        <table class="admin-table">
                            <thead>
                                <tr>
                                    <th>Khối / Phòng ban</th>
                                    <th>Số lượng CV</th>
                                    <th>KN Trung bình</th>
                                    <th>Tỷ trọng</th>
                                </tr>
                            </thead>
                            <tbody>
                                <?php foreach ($deptStats as $ds): ?>
                                    <?php $pct = $totalCandidates > 0 ? round(((int)$ds['candidate_count'] / $totalCandidates) * 100) : 0; ?>
                                    <tr>
                                        <td>
                                            <a href="manage.php?department=<?php echo urlencode($ds['department']); ?>" class="class-pill">
                                                <?php echo e($ds['department']); ?>
                                            </a>
                                        </td>
                                        <td><strong><?php echo (int)$ds['candidate_count']; ?> CV</strong></td>
                                        <td><?php echo number_format((float)$ds['avg_exp'], 1); ?> năm</td>
                                        <td style="min-width:110px;">
                                            <span style="font-size:12px;color:#64748b;"><?php echo $pct; ?>%</span>
                                            <div class="progress-track">
                                                <div class="progress-fill" style="width: <?php echo $pct; ?>%;"></div>
                                            </div>
                                        </td>
                                    </tr>
                                <?php endforeach; ?>
                            </tbody>
                        </table>
                    </div>
                </div>

                <!-- HỒ SƠ MỚI CẬP NHẬT -->
                <div class="panel-card">
                    <div class="panel-header">
                        <h3>Hồ sơ Ứng viên mới cập nhật</h3>
                        <a href="manage.php" class="btn-admin btn-sm btn-ptit">Xem tất cả</a>
                    </div>
                    <div class="table-responsive">
                        <table class="admin-table">
                            <thead>
                                <tr>
                                    <th>Ứng viên</th>
                                    <th>Mã CV</th>
                                    <th>Vị trí</th>
                                    <th>Thao tác</th>
                                </tr>
                            </thead>
                            <tbody>
                                <?php foreach ($recentCandidates as $cv): ?>
                                    <tr>
                                        <td>
                                            <div style="display:flex;align-items:center;gap:10px;">
                                                <img src="<?php echo e(get_avatar_url($cv['avatar'], '../')); ?>" alt="" class="table-avatar">
                                                <div class="table-student-info">
                                                    <strong><?php echo e($cv['fullname']); ?></strong>
                                                    <span><?php echo e($cv['department']); ?></span>
                                                </div>
                                            </div>
                                        </td>
                                        <td><span class="code-pill"><?php echo e($cv['candidate_code']); ?></span></td>
                                        <td><?php echo e($cv['position']); ?></td>
                                        <td>
                                            <div class="action-btns">
                                                <a href="../detail.php?id=<?php echo (int)$cv['id']; ?>" class="btn-admin btn-sm btn-view">Xem</a>
                                                <a href="form.php?id=<?php echo (int)$cv['id']; ?>" class="btn-admin btn-sm btn-edit">Sửa</a>
                                            </div>
                                        </td>
                                    </tr>
                                <?php endforeach; ?>
                            </tbody>
                        </table>
                    </div>
                </div>
            </section>
        </main>
    </div>
</div>

</body>
</html>
