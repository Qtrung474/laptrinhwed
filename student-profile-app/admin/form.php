<?php
/**
 * Form Thêm mới & Chỉnh sửa Hồ sơ Ứng viên (CV Management) + Upload Ảnh Đại diện an toàn
 */
require_once __DIR__ . '/auth.php';
require_admin();

$editId = isset($_GET['id']) ? (int)$_GET['id'] : (int)($_POST['id'] ?? 0);
$isEdit = $editId > 0;

$data = [
    'candidate_code'    => '',
    'fullname'          => '',
    'gender'            => 'Nam',
    'dob'               => '',
    'position'          => '',
    'department'        => 'Phát triển Phần mềm',
    'exp_years'         => '2.0',
    'level_name'        => 'Junior',
    'education'         => 'Kỹ sư CNTT - Học viện Công nghệ Bưu chính Viễn thông (PTIT)',
    'email'             => '',
    'phone'             => '',
    'address'           => '',
    'avatar'            => 'default-avatar.png',
    'skills'            => '',
    'experience_detail' => '',
    'bio'               => '',
    'facebook_url'      => '',
    'github_url'        => '',
];

if ($isEdit) {
    $stmt = $conn->prepare("SELECT * FROM candidates WHERE id = ? LIMIT 1");
    $stmt->bind_param("i", $editId);
    $stmt->execute();
    $existing = $stmt->get_result()->fetch_assoc();
    $stmt->close();

    if (!$existing) {
        set_flash('error', 'Không tìm thấy hồ sơ ứng viên cần chỉnh sửa.');
        header("Location: manage.php");
        exit;
    }
    $data = array_merge($data, $existing);
}

$errors = [];

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    if (!verify_csrf_token($_POST['csrf_token'] ?? '')) {
        $errors[] = 'Phiên làm việc không hợp lệ, vui lòng tải lại trang.';
    } else {
        $data['candidate_code']    = strtoupper(trim($_POST['candidate_code'] ?? ''));
        $data['fullname']          = trim($_POST['fullname'] ?? '');
        $data['gender']            = in_array($_POST['gender'] ?? 'Nam', ['Nam', 'Nữ', 'Khác'], true) ? $_POST['gender'] : 'Nam';
        $data['dob']               = trim($_POST['dob'] ?? '');
        $data['position']          = trim($_POST['position'] ?? '');
        $data['department']        = trim($_POST['department'] ?? 'Phát triển Phần mềm');
        $data['exp_years']         = trim($_POST['exp_years'] ?? '2.0');
        $data['level_name']        = trim($_POST['level_name'] ?? 'Junior');
        $eduSelect                 = trim($_POST['education_select'] ?? '');
        $eduCustom                 = trim($_POST['education_custom'] ?? '');
        if ($eduSelect === '__other__') {
            $data['education'] = $eduCustom !== '' ? $eduCustom : 'Chưa cập nhật';
        } elseif ($eduSelect !== '') {
            $data['education'] = $eduSelect;
        } else {
            $data['education'] = trim($_POST['education'] ?? '');
        }
        $data['email']             = trim($_POST['email'] ?? '');
        $data['phone']             = trim($_POST['phone'] ?? '');
        $data['address']           = trim($_POST['address'] ?? '');
        $data['skills']            = trim($_POST['skills'] ?? '');
        $data['experience_detail'] = trim($_POST['experience_detail'] ?? '');
        $data['bio']               = trim($_POST['bio'] ?? '');
        $data['facebook_url']      = trim($_POST['facebook_url'] ?? '');
        $data['github_url']        = trim($_POST['github_url'] ?? '');

        if (!preg_match('/^[A-Z0-9_-]{4,20}$/', $data['candidate_code'])) {
            $errors[] = 'Mã hồ sơ ứng viên phải gồm 4-20 ký tự chữ hoặc số (VD: CV2026-011).';
        }
        if (mb_strlen($data['fullname']) < 3) {
            $errors[] = 'Họ và tên ứng viên phải có ít nhất 3 ký tự.';
        }
        if ($data['position'] === '') {
            $errors[] = 'Vui lòng nhập vị trí chuyên môn ứng tuyển.';
        }
        if ($data['skills'] === '') {
            $errors[] = 'Vui lòng nhập ít nhất 1 kỹ năng chuyên môn.';
        }
        if (!filter_var($data['email'], FILTER_VALIDATE_EMAIL)) {
            $errors[] = 'Địa chỉ Email không hợp lệ.';
        }

        $expFloat = 1.0;
        if (!is_numeric($data['exp_years']) || (float)$data['exp_years'] < 0 || (float)$data['exp_years'] > 40) {
            $errors[] = 'Số năm kinh nghiệm phải nằm trong khoảng từ 0 đến 40 năm.';
        } else {
            $expFloat = round((float)$data['exp_years'], 1);
        }

        if (!$errors) {
            $dupStmt = $conn->prepare("SELECT id FROM candidates WHERE candidate_code = ? AND id != ? LIMIT 1");
            $dupStmt->bind_param("si", $data['candidate_code'], $editId);
            $dupStmt->execute();
            if ($dupStmt->get_result()->fetch_assoc()) {
                $errors[] = 'Mã hồ sơ "' . $data['candidate_code'] . '" đã tồn tại trong hệ thống.';
            }
            $dupStmt->close();
        }

        $avatarFileName = $data['avatar'] ?: 'default-avatar.png';
        if (!empty($_FILES['avatar']['name'])) {
            $uploadErr = $_FILES['avatar']['error'];
            if ($uploadErr !== UPLOAD_ERR_OK) {
                $errors[] = 'Tải ảnh lên thất bại (dung lượng tối đa cho phép là 2MB).';
            } elseif ($_FILES['avatar']['size'] > 2 * 1024 * 1024) {
                $errors[] = 'Dung lượng file ảnh vượt quá giới hạn 2MB.';
            } else {
                $imgInfo = @getimagesize($_FILES['avatar']['tmp_name']);
                $mimeMap = [
                    'image/jpeg' => 'jpg',
                    'image/png'  => 'png',
                    'image/webp' => 'webp',
                    'image/gif'  => 'gif',
                ];
                if (!$imgInfo || !isset($mimeMap[$imgInfo['mime']])) {
                    $errors[] = 'Tệp tải lên không phải là hình ảnh hợp lệ (chỉ hỗ trợ JPG, PNG, WEBP, GIF).';
                } elseif (!$errors) {
                    $ext = $mimeMap[$imgInfo['mime']];
                    $newFileName = 'cv_' . strtolower(preg_replace('/[^a-zA-Z0-9]/', '', $data['candidate_code'])) . '_' . time() . '.' . $ext;
                    $uploadDir = dirname(__DIR__) . DIRECTORY_SEPARATOR . 'uploads' . DIRECTORY_SEPARATOR;
                    if (!is_dir($uploadDir)) {
                        mkdir($uploadDir, 0755, true);
                    }
                    if (move_uploaded_file($_FILES['avatar']['tmp_name'], $uploadDir . $newFileName)) {
                        $avatarFileName = $newFileName;
                    } else {
                        $errors[] = 'Không thể lưu file ảnh vào thư mục uploads.';
                    }
                }
            }
        }

        if (!$errors) {
            $dobDb = $data['dob'] !== '' ? $data['dob'] : null;
            $adminId = (int)($_SESSION['admin']['id'] ?? 1);

            if ($isEdit) {
                $sql = "UPDATE candidates SET
                            candidate_code = ?, fullname = ?, gender = ?, dob = ?,
                            position = ?, department = ?, exp_years = ?, level_name = ?,
                            education = ?, email = ?, phone = ?, address = ?, avatar = ?,
                            skills = ?, experience_detail = ?, bio = ?, facebook_url = ?, github_url = ?
                        WHERE id = ?";
                $stmt = $conn->prepare($sql);
                $stmt->bind_param(
                    "ssssssdsssssssssssi",
                    $data['candidate_code'], $data['fullname'], $data['gender'], $dobDb,
                    $data['position'], $data['department'], $expFloat, $data['level_name'],
                    $data['education'], $data['email'], $data['phone'], $data['address'], $avatarFileName,
                    $data['skills'], $data['experience_detail'], $data['bio'], $data['facebook_url'], $data['github_url'], $editId
                );
                $stmt->execute();
                $stmt->close();
                set_flash('success', 'Cập nhật hồ sơ ứng viên "' . $data['fullname'] . '" thành công!');
            } else {
                $sql = "INSERT INTO candidates (
                            candidate_code, fullname, gender, dob, position, department,
                            exp_years, level_name, education, email, phone, address, avatar,
                            skills, experience_detail, bio, facebook_url, github_url, created_by
                        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)";
                $stmt = $conn->prepare($sql);
                $stmt->bind_param(
                    "ssssssdsssssssssssi",
                    $data['candidate_code'], $data['fullname'], $data['gender'], $dobDb,
                    $data['position'], $data['department'], $expFloat, $data['level_name'],
                    $data['education'], $data['email'], $data['phone'], $data['address'], $avatarFileName,
                    $data['skills'], $data['experience_detail'], $data['bio'], $data['facebook_url'], $data['github_url'], $adminId
                );
                $stmt->execute();
                $stmt->close();
                set_flash('success', 'Thêm mới hồ sơ ứng viên "' . $data['fullname'] . '" thành công!');
            }

            header("Location: manage.php");
            exit;
        }
    }
}
?>
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title><?php echo $isEdit ? 'Chỉnh sửa Hồ sơ Ứng viên' : 'Thêm Ứng viên mới'; ?> - PTIT HR Admin</title>
    <link rel="stylesheet" href="../assets/css/admin.css">
</head>
<body>

<div class="admin-layout">
    <?php render_admin_sidebar('form'); ?>

    <div class="admin-main">
        <header class="admin-topbar">
            <div class="topbar-page-title">
                <h2><?php echo $isEdit ? 'Chỉnh sửa Hồ sơ Ứng viên (CV)' : 'Thêm Hồ sơ Ứng viên mới'; ?></h2>
                <p><?php echo $isEdit ? 'Cập nhật thông tin năng lực cho mã CV: ' . e($data['candidate_code']) : 'Nhập thông tin ứng viên, kỹ năng chuyên môn và tải lên ảnh đại diện'; ?></p>
            </div>
            <a href="manage.php" class="btn-admin btn-secondary">&larr; Quay lại danh sách</a>
        </header>

        <main class="admin-content">
            <?php if ($errors): ?>
                <div class="alert alert-error" style="display:block;">
                    <strong>Vui lòng kiểm tra lại các thông tin sau:</strong>
                    <ul style="margin:6px 0 0 20px;font-weight:500;">
                        <?php foreach ($errors as $err): ?>
                            <li><?php echo e($err); ?></li>
                        <?php endforeach; ?>
                    </ul>
                </div>
            <?php endif; ?>

            <div class="panel-card">
                <div class="panel-header">
                    <h3>Thông tin Hồ sơ Ứng viên &amp; Kỹ năng Chuyên môn</h3>
                </div>

                <form id="studentAdminForm" method="POST" action="form.php<?php echo $isEdit ? '?id=' . (int)$editId : ''; ?>" enctype="multipart/form-data" class="form-body" novalidate>
                    <input type="hidden" name="csrf_token" value="<?php echo e(csrf_token()); ?>">
                    <input type="hidden" name="id" value="<?php echo (int)$editId; ?>">

                    <div class="form-grid-layout">
                        <div class="avatar-upload-box">
                            <img
                                id="avatarPreviewImg"
                                src="<?php echo e(get_avatar_url($data['avatar'], '../')); ?>"
                                alt="Xem trước ảnh đại diện"
                                class="avatar-preview-img"
                            >
                            <label for="avatarInput" class="btn-admin btn-secondary" style="width:100%;cursor:pointer;">
                                Chọn ảnh ứng viên...
                            </label>
                            <input
                                type="file"
                                id="avatarInput"
                                name="avatar"
                                accept="image/jpeg,image/png,image/webp,image/gif"
                                style="display:none;"
                            >
                            <p class="upload-hint">Hỗ trợ JPG, PNG, WEBP (Tối đa 2MB). Ảnh sẽ tự động hiển thị xem trước.</p>
                            <div id="err_avatar" class="field-error"></div>
                        </div>

                        <div class="form-fields-grid">
                            <div class="form-group">
                                <label for="student_code">Mã hồ sơ ứng viên <span class="req">*</span></label>
                                <input type="text" id="student_code" name="candidate_code" class="admin-input" value="<?php echo e($data['candidate_code']); ?>" placeholder="VD: CV2026-011" required>
                                <span id="err_student_code" class="field-error"></span>
                            </div>

                            <div class="form-group">
                                <label for="fullname">Họ và tên ứng viên <span class="req">*</span></label>
                                <input type="text" id="fullname" name="fullname" class="admin-input" value="<?php echo e($data['fullname']); ?>" placeholder="VD: Nguyễn Văn An" required>
                                <span id="err_fullname" class="field-error"></span>
                            </div>

                            <div class="form-group">
                                <label for="class_name">Vị trí chuyên môn <span class="req">*</span></label>
                                <input type="text" id="class_name" name="position" class="admin-input" value="<?php echo e($data['position']); ?>" placeholder="VD: Full-stack Web Developer" required>
                                <span id="err_class_name" class="field-error"></span>
                            </div>

                            <div class="form-group">
                                <label for="department">Khối / Phòng ban <span class="req">*</span></label>
                                <select id="department" name="department" class="admin-select">
                                    <?php
                                    $depts = [
                                        'Phát triển Phần mềm',
                                        'An toàn Thông tin',
                                        'Trí tuệ Nhân tạo & Dữ liệu',
                                        'Hạ tầng & Đám mây',
                                        'Thiết kế Sản phẩm',
                                        'Phân tích Nghiệp vụ',
                                        'Đảm bảo Chất lượng',
                                    ];
                                    foreach ($depts as $d):
                                    ?>
                                        <option value="<?php echo e($d); ?>" <?php echo $data['department'] === $d ? 'selected' : ''; ?>>
                                            <?php echo e($d); ?>
                                        </option>
                                    <?php endforeach; ?>
                                </select>
                            </div>

                            <div class="form-group">
                                <label for="gpa">Số năm kinh nghiệm <span class="req">*</span></label>
                                <input type="number" step="0.5" min="0" max="40" id="gpa" name="exp_years" class="admin-input" value="<?php echo e((string)$data['exp_years']); ?>" placeholder="2.5">
                                <span id="err_gpa" class="field-error"></span>
                            </div>

                            <div class="form-group">
                                <label for="level_name">Cấp độ (Level)</label>
                                <select id="level_name" name="level_name" class="admin-select">
                                    <?php foreach (['Fresher', 'Junior', 'Mid-level', 'Senior', 'Tech Lead'] as $lv): ?>
                                        <option value="<?php echo e($lv); ?>" <?php echo $data['level_name'] === $lv ? 'selected' : ''; ?>><?php echo e($lv); ?></option>
                                    <?php endforeach; ?>
                                </select>
                            </div>

                            <div class="form-group">
                                <label for="email">Email liên hệ <span class="req">*</span></label>
                                <input type="email" id="email" name="email" class="admin-input" value="<?php echo e($data['email']); ?>" placeholder="ungvien@ptit-tech.vn" required>
                                <span id="err_email" class="field-error"></span>
                            </div>

                            <div class="form-group">
                                <label for="phone">Số điện thoại</label>
                                <input type="text" id="phone" name="phone" class="admin-input" value="<?php echo e($data['phone']); ?>" placeholder="0912345678">
                                <span id="err_phone" class="field-error"></span>
                            </div>

                            <div class="form-group full-width">
                                <label for="skills">Kỹ năng chuyên môn (cách nhau bởi dấu phẩy) <span class="req">*</span></label>
                                <input type="text" id="skills" name="skills" class="admin-input" value="<?php echo e($data['skills']); ?>" placeholder="VD: PHP, MySQL, Laravel, JavaScript, ReactJS, Docker" required>
                            </div>

                            <div class="form-group">
                                <label for="education_select">Trường đào tạo / Học vấn <span class="req">*</span></label>
                                <?php
                                $universities = [
                                    'Học viện Công nghệ Bưu chính Viễn thông (PTIT)',
                                    'Đại học Bách khoa Hà Nội (HUST)',
                                    'Trường Đại học Công nghệ - ĐHQGHN (UET)',
                                    'Đại học FPT (FPT University)',
                                    'Đại học Công nghiệp Hà Nội (HaUI)',
                                    'Học viện Kỹ thuật Mật mã (ACT)',
                                    'Đại học Giao thông Vận tải (UTC)',
                                    'Đại học Kinh tế Quốc dân (NEU)',
                                    'Đại học Công nghệ Thông tin - ĐHQG TP.HCM (UIT)',
                                    'Đại học Bách khoa TP.HCM (HCMUT)',
                                    'Đại học Sư phạm Kỹ thuật TP.HCM (HCMUTE)',
                                    'Đại học Bách khoa - ĐH Đà Nẵng (DUT)',
                                ];
                                $curEdu = (string)$data['education'];
                                $isCustomEdu = ($curEdu !== '' && !in_array($curEdu, $universities, true));
                                ?>
                                <select id="education_select" name="education_select" class="admin-select" onchange="toggleCustomSchool(this)">
                                    <?php foreach ($universities as $uni): ?>
                                        <option value="<?php echo e($uni); ?>" <?php echo $curEdu === $uni ? 'selected' : ''; ?>>
                                            <?php echo e($uni); ?>
                                        </option>
                                    <?php endforeach; ?>
                                    <option value="__other__" <?php echo $isCustomEdu ? 'selected' : ''; ?>>-- Trường khác (Tự nhập tên trường) --</option>
                                </select>
                                <input
                                    type="text"
                                    id="education_custom"
                                    name="education_custom"
                                    class="admin-input"
                                    style="margin-top:8px;<?php echo $isCustomEdu ? '' : 'display:none;'; ?>"
                                    value="<?php echo $isCustomEdu ? e($curEdu) : ''; ?>"
                                    placeholder="Nhập tên trường / trình độ học vấn khác..."
                                >
                            </div>

                            <div class="form-group">
                                <label for="address">Khu vực làm việc</label>
                                <input type="text" id="address" name="address" class="admin-input" value="<?php echo e($data['address']); ?>" placeholder="VD: Cầu Giấy, Hà Nội">
                            </div>

                            <div class="form-group full-width">
                                <label for="bio">Tóm tắt hồ sơ năng lực &amp; Mục tiêu nghề nghiệp</label>
                                <textarea id="bio" name="bio" rows="2" class="admin-textarea" placeholder="Mô tả thế mạnh chuyên môn và định hướng phát triển..."><?php echo e($data['bio']); ?></textarea>
                            </div>

                            <div class="form-group full-width">
                                <label for="experience_detail">Kinh nghiệm làm việc &amp; Dự án tiêu biểu</label>
                                <textarea id="experience_detail" name="experience_detail" rows="2" class="admin-textarea" placeholder="Mô tả các dự án thực tế đã tham gia..."><?php echo e($data['experience_detail']); ?></textarea>
                            </div>
                        </div>
                    </div>

                    <div class="form-actions-bar">
                        <a href="manage.php" class="btn-admin btn-secondary">Hủy bỏ</a>
                        <button type="submit" class="btn-admin btn-ptit">
                            <?php echo $isEdit ? 'Lưu thay đổi hồ sơ CV' : 'Lưu hồ sơ ứng viên'; ?>
                        </button>
                    </div>
                </form>
            </div>
        </main>
    </div>
</div>

<script src="../assets/js/validate.js"></script>
<script>
function toggleCustomSchool(sel) {
    var box = document.getElementById('education_custom');
    if (!box) return;
    if (sel.value === '__other__') {
        box.style.display = 'block';
        box.focus();
    } else {
        box.style.display = 'none';
    }
}
</script>
</body>
</html>
