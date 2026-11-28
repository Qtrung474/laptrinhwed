<?php
/**
 * REST JSON API phục vụ tìm kiếm ứng viên theo Kỹ năng/Tên/Mã CV, lọc theo Vị trí/Cấp bậc và Phân trang (Fetch API)
 */
header('Content-Type: application/json; charset=utf-8');
require_once __DIR__ . '/../config/db.php';

$keyword    = trim($_GET['q'] ?? '');
$position   = trim($_GET['position'] ?? '');
$department = trim($_GET['department'] ?? '');
$sort       = trim($_GET['sort'] ?? 'newest');
$page       = max(1, (int)($_GET['page'] ?? 1));
$perPage    = 8;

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
    'name_asc' => 'fullname ASC',
    'code_asc' => 'candidate_code ASC',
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

$dataSql = "SELECT id, candidate_code, fullname, position, department, exp_years, level_name, avatar, skills
            FROM candidates
            $whereSql
            ORDER BY $orderBy
            LIMIT ? OFFSET ?";

$dataStmt = $conn->prepare($dataSql);
$dataTypes = $types . 'ii';
$dataParams = array_merge($params, [$perPage, $offset]);
$dataStmt->bind_param($dataTypes, ...$dataParams);
$dataStmt->execute();
$result = $dataStmt->get_result();

$candidates = [];
while ($row = $result->fetch_assoc()) {
    $row['avatar_url'] = get_avatar_url($row['avatar'], '');
    $candidates[] = $row;
}
$dataStmt->close();

echo json_encode([
    'success' => true,
    'data' => $candidates,
    'pagination' => [
        'current_page'  => $page,
        'per_page'      => $perPage,
        'total_records' => $totalRecords,
        'total_pages'   => $totalPages,
    ],
], JSON_UNESCAPED_UNICODE);
?>
