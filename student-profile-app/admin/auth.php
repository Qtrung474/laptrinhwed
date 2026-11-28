<?php
/**
 * Bộ hàm dùng chung cho phân hệ Quản trị HR (Session, Cookie, Phân quyền, CSRF, Sidebar)
 */
if (session_status() === PHP_SESSION_NONE) {
    session_start();
}

require_once __DIR__ . '/../config/db.php';

define('ADMIN_COOKIE_SECRET', 'ptit_cv_management_secret_2026');

if (empty($_SESSION['admin']) && !empty($_COOKIE['remember_admin'])) {
    $parts = explode('|', $_COOKIE['remember_admin'], 2);
    if (count($parts) === 2) {
        [$username, $sig] = $parts;
        $expectedSig = hash_hmac('sha256', $username, ADMIN_COOKIE_SECRET);
        if (hash_equals($expectedSig, $sig)) {
            $stmt = $conn->prepare("SELECT id, username, fullname, role FROM users WHERE username = ? LIMIT 1");
            $stmt->bind_param("s", $username);
            $stmt->execute();
            $user = $stmt->get_result()->fetch_assoc();
            $stmt->close();
            if ($user) {
                $_SESSION['admin'] = $user;
            }
        }
    }
}

function require_admin(): void {
    if (empty($_SESSION['admin'])) {
        header("Location: login.php");
        exit;
    }
}

function csrf_token(): string {
    if (empty($_SESSION['csrf_token'])) {
        $_SESSION['csrf_token'] = bin2hex(random_bytes(32));
    }
    return $_SESSION['csrf_token'];
}

function verify_csrf_token(?string $token): bool {
    return !empty($_SESSION['csrf_token']) && !empty($token) && hash_equals($_SESSION['csrf_token'], $token);
}

function set_flash(string $type, string $message): void {
    $_SESSION['flash'] = ['type' => $type, 'message' => $message];
}

function get_flash(): ?array {
    if (!empty($_SESSION['flash'])) {
        $f = $_SESSION['flash'];
        unset($_SESSION['flash']);
        return $f;
    }
    return null;
}

function render_admin_sidebar(string $activePage = 'dashboard'): void {
    ?>
    <aside class="admin-sidebar">
        <a href="dashboard.php" class="sidebar-brand">
            <img src="../assets/images/logo.png" alt="Logo PTIT">
            <div>
                <strong>PTIT HR ADMIN</strong>
                <span>Quản trị Hồ sơ CV</span>
            </div>
        </a>

        <nav class="sidebar-menu">
            <span class="sidebar-section-label">Bảng điều khiển</span>
            <a href="dashboard.php" class="sidebar-link <?php echo $activePage === 'dashboard' ? 'active' : ''; ?>">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/></svg>
                <span>Dashboard Nhân sự</span>
            </a>

            <a href="manage.php" class="sidebar-link <?php echo $activePage === 'manage' ? 'active' : ''; ?>">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>
                <span>Quản lý Ứng viên (CV)</span>
            </a>

            <a href="form.php" class="sidebar-link <?php echo $activePage === 'form' ? 'active' : ''; ?>">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="16"/><line x1="8" y1="12" x2="16" y2="12"/></svg>
                <span>Thêm Ứng viên mới</span>
            </a>

            <a href="dashboard.php#dept-stats" class="sidebar-link">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 10v6M2 10l10-5 10 5-10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/></svg>
                <span>Thống kê theo Phòng ban</span>
            </a>

            <span class="sidebar-section-label" style="margin-top: 12px;">Liên kết ngoài</span>
            <a href="../index.php" class="sidebar-link">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/></svg>
                <span>Xem Cổng Tuyển dụng</span>
            </a>

            <a href="logout.php" class="sidebar-link logout-link">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/><polyline points="16 17 21 12 16 7"/><line x1="21" y1="12" x2="9" y2="12"/></svg>
                <span>Đăng xuất hệ thống</span>
            </a>
        </nav>
    </aside>
    <?php
}
?>
