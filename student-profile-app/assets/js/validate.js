/**
 * Xử lý Validation phía Client, Xem trước ảnh đại diện (Live Preview)
 * và xác nhận xóa hồ sơ ứng viên trong trang Quản trị HR Admin
 */

document.addEventListener('DOMContentLoaded', () => {
    const avatarInput = document.getElementById('avatarInput');
    const avatarPreview = document.getElementById('avatarPreviewImg');
    const avatarError = document.getElementById('err_avatar');
    const studentForm = document.getElementById('studentAdminForm');

    if (avatarInput && avatarPreview) {
        avatarInput.addEventListener('change', (e) => {
            if (avatarError) avatarError.textContent = '';
            const file = e.target.files[0];
            if (!file) return;

            const allowedTypes = ['image/jpeg', 'image/png', 'image/webp', 'image/gif'];
            const maxSize = 2 * 1024 * 1024; // 2MB

            if (!allowedTypes.includes(file.type)) {
                if (avatarError) {
                    avatarError.textContent = 'Chỉ chấp nhận tệp ảnh định dạng JPG, PNG, WEBP hoặc GIF.';
                }
                avatarInput.value = '';
                return;
            }

            if (file.size > maxSize) {
                if (avatarError) {
                    avatarError.textContent = 'Dung lượng ảnh không được vượt quá 2MB.';
                }
                avatarInput.value = '';
                return;
            }

            const reader = new FileReader();
            reader.onload = (ev) => {
                avatarPreview.src = ev.target.result;
            };
            reader.readAsDataURL(file);
        });
    }

    if (studentForm) {
        studentForm.addEventListener('submit', (e) => {
            let isValid = true;

            const setFieldError = (fieldId, errId, message) => {
                const input = document.getElementById(fieldId);
                const errEl = document.getElementById(errId);
                if (input) {
                    input.classList.toggle('is-invalid', Boolean(message));
                }
                if (errEl) {
                    errEl.textContent = message || '';
                }
                if (message) {
                    isValid = false;
                }
            };

            const codeVal = (document.getElementById('student_code')?.value || '').trim();
            const nameVal = (document.getElementById('fullname')?.value || '').trim();
            const posVal = (document.getElementById('class_name')?.value || '').trim();
            const emailVal = (document.getElementById('email')?.value || '').trim();
            const phoneVal = (document.getElementById('phone')?.value || '').trim();
            const expVal = (document.getElementById('gpa')?.value || '').trim();

            if (!/^[A-Za-z0-9_-]{4,20}$/.test(codeVal)) {
                setFieldError('student_code', 'err_student_code', 'Mã CV gồm 4-20 ký tự chữ/số (VD: CV2026-011).');
            } else {
                setFieldError('student_code', 'err_student_code', '');
            }

            if (nameVal.length < 3) {
                setFieldError('fullname', 'err_fullname', 'Vui lòng nhập đầy đủ họ và tên ứng viên.');
            } else {
                setFieldError('fullname', 'err_fullname', '');
            }

            if (posVal.length < 3) {
                setFieldError('class_name', 'err_class_name', 'Vui lòng nhập vị trí chuyên môn (VD: Full-stack Developer).');
            } else {
                setFieldError('class_name', 'err_class_name', '');
            }

            if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(emailVal)) {
                setFieldError('email', 'err_email', 'Địa chỉ Email không đúng định dạng.');
            } else {
                setFieldError('email', 'err_email', '');
            }

            if (phoneVal !== '' && !/^0[0-9]{9,10}$/.test(phoneVal)) {
                setFieldError('phone', 'err_phone', 'Số điện thoại phải bắt đầu bằng số 0 và gồm 10-11 chữ số.');
            } else {
                setFieldError('phone', 'err_phone', '');
            }

            if (expVal !== '') {
                const numExp = parseFloat(expVal);
                if (Number.isNaN(numExp) || numExp < 0 || numExp > 40) {
                    setFieldError('gpa', 'err_gpa', 'Số năm kinh nghiệm phải từ 0 đến 40 năm.');
                } else {
                    setFieldError('gpa', 'err_gpa', '');
                }
            } else {
                setFieldError('gpa', 'err_gpa', '');
            }

            if (!isValid) {
                e.preventDefault();
            }
        });
    }
});

function confirmDeleteStudent(candidateName, candidateCode) {
    return window.confirm(
        `Bạn có chắc chắn muốn xóa hồ sơ ứng viên "${candidateName}" (${candidateCode}) không?\nThao tác này không thể hoàn tác.`
    );
}
