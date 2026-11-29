<?php
/**
 * Trang Quản lý Danh sách Hồ sơ Ứng viên (Bảng dữ liệu + Tìm kiếm theo kỹ năng + Lọc + Xóa hồ sơ)
 */
require_once __DIR__ . '/auth.php';
require_admin();

if ($_SERVER['REQUEST_METHOD'] === 'POST' && ($_POST['action'] ?? '') === 'delete') {
    if (!verify_csrf_token($_POST['csrf_token'] ?? '')) {
        set_flash('error', 'Phiên làm việc không hợp lệ, vui lòng thử lại.');
    } else {
        $deleteId = (int)($_POST['id'] ?? 0);
        if ($deleteId > 0) {
            $findStmt = $conn->prepare("SELECT fullname, avatar FROM candidates WHERE id = ? LIMIT 1");
            $findStmt->bind_param("i", $deleteId);
            $findStmt->execute();
            $target = $findStmt->get_result()->fetch_assoc();
            $findStmt->close();

            if ($target) {
                $delStmt = $conn->prepare("DELETE FROM candidates WHERE id = ?");
                $delStmt->bind_param("i", $deleteId);
                if ($delStmt->execute()) {
                    $oldAvatar = basename((string)$target['avatar']);
                    if ($oldAvatar !== '' && $oldAvatar !== 'default-avatar.png' && !preg_match('/^sv([1-9]|[1-9][0-9]|100)\.png$/', $oldAvatar)) {
                        $oldPath = dirname(__DIR__) . DIRECTORY_SEPARATOR . 'uploads' . DIRECTORY_SEPARATOR . $oldAvatar;
                        if (is_file($oldPath)) {
                            @unlink($oldPath);
                        }
                    }
                    set_flash('success', 'Đã xóa hồ sơ ứng viên "' . $target['fullname'] . '" thành công.');
                } else {
                    set_flash('error', 'Không thể xóa hồ sơ ứng viên này.');
                }
                $delStmt->close();
            }
        }
    }
    header("Location: manage.php");
    exit;
}

$flash      = get_flash();
$keyword    = trim($_GET['q'] ?? '');
$department = trim($_GET['department'] ?? '');
$page       = max(1, (int)($_GET['page'] ?? 1));
$perPage    = 8;

$depts = [];
$dpRes = $conn->query("SELECT DISTINCT department FROM candidates ORDER BY department ASC");
while ($r = $dpRes->fetch_assoc()) {
    $depts[] = $r['department'];
}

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

if ($department !== '') {
    $conditions[] = "department = ?";
    $params[] = $department;
    $types .= 's';
}

$whereSql = $conditions ? ('WHERE ' . implode(' AND ', $conditions)) : '';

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

$listStmt = $conn->prepare("SELECT * FROM candidates $whereSql ORDER BY id DESC LIMIT ? OFFSET ?");
$bindTypes = $types . 'ii';
$bindParams = array_merge($params, [$perPage, $offset]);
$listStmt->bind_param($bindTypes, ...$bindParams);
$listStmt->execute();
$candidatesResult = $listStmt->get_result();
?>
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Quản lý Hồ sơ Ứng viên (CV) - PTIT HR Admin</title>
    <link rel="stylesheet" href="../assets/css/admin.css">
</head>
<body>

<div class="admin-layout">
    <?php render_admin_sidebar('manage'); ?>

    <div class="admin-main">
        <header class="admin-topbar">
            <div class="topbar-page-title">
                <h2>Quản lý Hồ sơ Nhân sự &amp; Ứng viên (CV)</h2>
                <p>Tìm kiếm theo kỹ năng, thêm ứng viên mới, chỉnh sửa và xóa hồ sơ</p>
            </div>
            <div class="admin-user-pill">
                <span class="admin-user-dot"></span>
                <strong><?php echo e($_SESSION['admin']['fullname'] ?? $_SESSION['admin']['username']); ?></strong>
            </div>
        </header>

        <main class="admin-content">
            <?php if ($flash): ?>
                <div class="alert alert-<?php echo e($flash['type']); ?>">
                    <span><?php echo e($flash['message']); ?></span>
                </div>
            <?php endif; ?>

            <div class="panel-card">
                <div class="manage-toolbar">
                    <a href="form.php" class="btn-admin btn-add-green">
                        <span>+ Thêm ứng viên mới</span>
                    </a>

                    <form method="GET" action="manage.php" class="toolbar-search-group">
                        <input
                            type="text"
                            name="q"
                            class="admin-input"
                            value="<?php echo e($keyword); ?>"
                            placeholder="Tìm theo kỹ năng (PHP, React...), tên, mã CV..."
                        >
                        <select name="department" class="admin-select" onchange="this.form.submit()">
                            <option value="">-- Tất cả phòng ban --</option>
                            <?php foreach ($depts as $dp): ?>
                                <option value="<?php echo e($dp); ?>" <?php echo $department === $dp ? 'selected' : ''; ?>>
                                    <?php echo e($dp); ?>
                                </option>
                            <?php endforeach; ?>
                        </select>
                        <button type="submit" class="btn-admin btn-ptit">Tìm kiếm</button>
                        <?php if ($keyword !== '' || $department !== ''): ?>
                            <a href="manage.php" class="btn-admin btn-secondary">Xóa lọc</a>
                        <?php endif; ?>
                    </form>
                </div>

                <div class="table-responsive">
                    <table class="admin-table">
                        <thead>
                            <tr>
                                <th>STT</th>
                                <th>Ảnh</th>
                                <th>Mã CV</th>
                                <th>Họ và tên</th>
                                <th>Vị trí / Phòng ban</th>
                                <th>Kỹ năng nổi bật</th>
                                <th>Kinh nghiệm</th>
                                <th>Thao tác</th>
                            </tr>
                        </thead>
                        <tbody>
                            <?php if ($candidatesResult->num_rows > 0): ?>
                                <?php $stt = $offset + 1; ?>
                                <?php while ($row = $candidatesResult->fetch_assoc()): ?>
                                    <tr>
                                        <td><?php echo $stt++; ?></td>
                                        <td>
                                            <img src="<?php echo e(get_avatar_url($row['avatar'], '../')); ?>" alt="Avatar" class="table-avatar">
                                        </td>
                                        <td><span class="code-pill"><?php echo e($row['candidate_code']); ?></span></td>
                                        <td>
                                            <div class="table-student-info">
                                                <strong><?php echo e($row['fullname']); ?></strong>
                                                <span><?php echo e($row['email']); ?></span>
                                            </div>
                                        </td>
                                        <td>
                                            <span class="class-pill"><?php echo e($row['position']); ?></span>
                                            <div style="font-size:12.5px;color:#64748b;margin-top:3px;"><?php echo e($row['department']); ?></div>
                                        </td>
                                        <td style="max-width:220px;">
                                            <div style="font-size:12.5px;color:#334155;font-weight:600;"><?php echo e($row['skills']); ?></div>
                                        </td>
                                        <td><strong><?php echo number_format((float)$row['exp_years'], 1); ?> năm</strong><br><span style="font-size:12px;color:#64748b;"><?php echo e($row['level_name']); ?></span></td>
                                        <td>
                                            <div class="action-btns">
                                                <a href="../detail.php?id=<?php echo (int)$row['id']; ?>" class="btn-admin btn-sm btn-view">Xem</a>
                                                <a href="form.php?id=<?php echo (int)$row['id']; ?>" class="btn-admin btn-sm btn-edit">Sửa</a>
                                                <form
                                                    method="POST"
                                                    action="manage.php"
                                                    style="display:inline;"
                                                    onsubmit="return confirmDeleteStudent('<?php echo e(addslashes($row['fullname'])); ?>', '<?php echo e(addslashes($row['candidate_code'])); ?>');"
                                                >
                                                    <input type="hidden" name="action" value="delete">
                                                    <input type="hidden" name="id" value="<?php echo (int)$row['id']; ?>">
                                                    <input type="hidden" name="csrf_token" value="<?php echo e(csrf_token()); ?>">
                                                    <button type="submit" class="btn-admin btn-sm btn-delete">Xóa</button>
                                                </form>
                                            </div>
                                        </td>
                                    </tr>
                                <?php endwhile; ?>
                            <?php else: ?>
                                <tr>
                                    <td colspan="8" style="text-align:center;padding:36px;color:#64748b;">
                                        Không tìm thấy hồ sơ ứng viên nào phù hợp.
                                    </td>
                                </tr>
                            <?php endif; ?>
                        </tbody>
                    </table>
                </div>

                <div class="admin-pagination">
                    <span style="font-size:13.5px;color:#64748b;">Tổng số: <strong><?php echo $totalRecords; ?></strong> hồ sơ ứng viên</span>
                    <?php if ($totalPages > 1): ?>
                        <div class="page-links">
                            <?php for ($p = 1; $p <= $totalPages; $p++): ?>
                                <?php
                                $qParams = array_filter([
                                    'q'          => $keyword,
                                    'department' => $department,
                                    'page'       => $p,
                                ]);
                                ?>
                                <a href="?<?php echo e(http_build_query($qParams)); ?>" class="<?php echo $p === $page ? 'active' : ''; ?>">
                                    <?php echo $p; ?>
                                </a>
                            <?php endfor; ?>
                        </div>
                    <?php endif; ?>
                </div>
            </div>
        </main>
    </div>
</div>

<script src="../assets/js/validate.js"></script>
</body>
</html>
<?php $listStmt->close(); ?>
