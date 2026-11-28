<?php
/**
 * Trang Đăng nhập Quản trị viên HR (Session & Cookie Authentication)
 */
require_once __DIR__ . '/auth.php';

if (!empty($_SESSION['admin'])) {
    header("Location: dashboard.php");
    exit;
}

$error = '';
$username = '';

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $username = trim($_POST['username'] ?? '');
    $password = (string)($_POST['password'] ?? '');
    $remember = !empty($_POST['remember']);

    if ($username === '' || $password === '') {
        $error = 'Vui lòng nhập đầy đủ tên đăng nhập và mật khẩu.';
    } else {
        $stmt = $conn->prepare("SELECT id, username, password, fullname, role FROM users WHERE username = ? LIMIT 1");
        $stmt->bind_param("s", $username);
        $stmt->execute();
        $user = $stmt->get_result()->fetch_assoc();
        $stmt->close();

        if ($user && password_verify($password, $user['password'])) {
            session_regenerate_id(true);
            $_SESSION['admin'] = [
                'id'       => (int)$user['id'],
                'username' => $user['username'],
                'fullname' => $user['fullname'],
                'role'     => $user['role'],
            ];

            if ($remember) {
                $sig = hash_hmac('sha256', $user['username'], ADMIN_COOKIE_SECRET);
                setcookie('remember_admin', $user['username'] . '|' . $sig, time() + 7 * 86400, '/', '', false, true);
            }

            set_flash('success', 'Đăng nhập thành công! Chào mừng ' . $user['fullname'] . '.');
            header("Location: dashboard.php");
            exit;
        } else {
            $error = 'Tên đăng nhập hoặc mật khẩu không chính xác.';
        }
    }
}
?>
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Đăng nhập Quản trị HR - PTIT CV Management</title>
    <link rel="stylesheet" href="../assets/css/admin.css">
</head>
<body class="login-page">

    <div class="login-card">
        <div class="login-header">
            <img src="../assets/images/logo.png" alt="Logo PTIT">
            <h1>Đăng nhập Quản trị HR</h1>
            <p>Hệ thống Quản lý Hồ sơ Nhân sự &amp; Ứng viên (CV Management)</p>
        </div>

        <div class="demo-account-box">
            Tài khoản mặc định: <code>admin</code> &bull; Mật khẩu: <code>admin123</code>
        </div>

        <?php if ($error !== ''): ?>
            <div class="alert alert-error"><?php echo e($error); ?></div>
        <?php endif; ?>

        <form method="POST" action="login.php">
            <div class="form-group" style="margin-bottom: 16px;">
                <label for="username">Tên đăng nhập <span class="req">*</span></label>
                <input
                    type="text"
                    id="username"
                    name="username"
                    class="admin-input"
                    value="<?php echo e($username); ?>"
                    placeholder="Nhập username (VD: admin)"
                    required
                    autofocus
                >
            </div>

            <div class="form-group" style="margin-bottom: 16px;">
                <label for="password">Mật khẩu <span class="req">*</span></label>
                <input
                    type="password"
                    id="password"
                    name="password"
                    class="admin-input"
                    placeholder="Nhập mật khẩu"
                    required
                >
            </div>

            <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:22px;font-size:13.5px;">
                <label style="display:inline-flex;align-items:center;gap:8px;cursor:pointer;color:#475569;">
                    <input type="checkbox" name="remember" value="1">
                    <span>Ghi nhớ đăng nhập (7 ngày)</span>
                </label>
                <a href="../index.php" style="color:#2563eb;font-weight:600;">&larr; Trang chủ CV</a>
            </div>

            <button type="submit" class="btn-admin btn-ptit" style="width: 100%; height: 44px; font-size: 15px;">
                Đăng nhập vào Hệ thống
            </button>
        </form>
    </div>

</body>
</html>
