<?php
/**
 * Cấu hình kết nối Cơ sở dữ liệu MySQL
 * Dự án: Website Quản lý Hồ sơ Nhân sự & Ứng viên (CV Management) - Nhóm N10-N9
 */

$host   = "localhost";
$user   = "root";
$pass   = "";
$dbname = "cv_management_db";

mysqli_report(MYSQLI_REPORT_OFF);
$conn = @new mysqli($host, $user, $pass, $dbname);

if ($conn->connect_error) {
    die(
        "<div style='max-width:620px;margin:60px auto;padding:28px;border-radius:12px;background:#fff5f5;border:1px solid #feb2b2;font-family:system-ui,sans-serif;color:#9b1c1c;'>"
        . "<h2 style='margin-top:0;'>Không thể kết nối Cơ sở dữ liệu MySQL</h2>"
        . "<p><strong>Chi tiết lỗi:</strong> " . htmlspecialchars($conn->connect_error, ENT_QUOTES, 'UTF-8') . "</p>"
        . "<p>Vui lòng kiểm tra đã bật <strong>MySQL</strong> trong XAMPP/Laragon và đã import tệp <code>database.sql</code> tạo CSDL <code>cv_management_db</code> chưa.</p>"
        . "</div>"
    );
}

$conn->set_charset("utf8mb4");

/**
 * Hàm chống tấn công XSS khi hiển thị dữ liệu ra giao diện HTML
 */
function e(?string $value): string {
    return htmlspecialchars((string)$value, ENT_QUOTES, 'UTF-8');
}

/**
 * Định dạng ngày tháng sang chuẩn Việt Nam (dd/mm/yyyy)
 */
function format_date_vn(?string $dateStr, bool $withTime = false): string {
    if (empty($dateStr) || $dateStr === '0000-00-00') {
        return 'Chưa cập nhật';
    }
    $timestamp = strtotime($dateStr);
    if (!$timestamp) {
        return e($dateStr);
    }
    return date($withTime ? 'd/m/Y H:i' : 'd/m/Y', $timestamp);
}

/**
 * Trả về đường dẫn ảnh đại diện hợp lệ (tự động fallback về ảnh mặc định nếu file không tồn tại)
 */
function get_avatar_url(?string $avatar, string $basePrefix = ''): string {
    $rootDir = dirname(__DIR__);
    if (!empty($avatar) && $avatar !== 'default-avatar.png') {
        $safeName = basename($avatar);
        $uploadPath = $rootDir . DIRECTORY_SEPARATOR . 'uploads' . DIRECTORY_SEPARATOR . $safeName;
        if (is_file($uploadPath)) {
            return $basePrefix . 'uploads/' . rawurlencode($safeName);
        }
    }
    return $basePrefix . 'assets/images/default-avatar.png';
}
?>
