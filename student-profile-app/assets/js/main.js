/**
 * Xử lý tương tác Front-end bằng JavaScript (Fetch API & DOM Manipulation)
 * Dự án: Website Quản lý Hồ sơ Nhân sự & Ứng viên (CV Management) - Nhóm N10-N9
 */

document.addEventListener('DOMContentLoaded', () => {
    const filterForm = document.getElementById('studentFilterForm');
    const headerSearchInput = document.getElementById('headerSearchInput');
    const keywordInput = document.getElementById('filterKeyword');
    const positionSelect = document.getElementById('filterPosition');
    const deptSelect = document.getElementById('filterDepartment');
    const sortSelect = document.getElementById('filterSort');
    const gridContainer = document.getElementById('studentGridContainer');
    const totalCountLabel = document.getElementById('resultCountNumber');
    const paginationContainer = document.getElementById('paginationContainer');

    if (headerSearchInput && keywordInput) {
        headerSearchInput.addEventListener('input', () => {
            keywordInput.value = headerSearchInput.value;
            triggerLiveSearch(1);
        });
        keywordInput.addEventListener('input', () => {
            headerSearchInput.value = keywordInput.value;
            triggerLiveSearch(1);
        });
    }

    let debounceTimer = null;
    function triggerLiveSearch(page = 1) {
        clearTimeout(debounceTimer);
        debounceTimer = setTimeout(() => {
            fetchCandidates(page);
        }, 250);
    }

    if (positionSelect) positionSelect.addEventListener('change', () => fetchCandidates(1));
    if (deptSelect) deptSelect.addEventListener('change', () => fetchCandidates(1));
    if (sortSelect) sortSelect.addEventListener('change', () => fetchCandidates(1));

    async function fetchCandidates(page = 1) {
        if (!gridContainer || !filterForm) return;

        const params = new URLSearchParams({
            q: keywordInput ? keywordInput.value.trim() : '',
            position: positionSelect ? positionSelect.value : '',
            department: deptSelect ? deptSelect.value : '',
            sort: sortSelect ? sortSelect.value : 'newest',
            page: String(page)
        });

        try {
            const response = await fetch(`api/students.php?${params.toString()}`, {
                headers: { 'Accept': 'application/json' }
            });
            if (!response.ok) return;

            const payload = await response.json();
            if (!payload.success) return;

            renderCandidateCards(payload.data);
            renderPagination(payload.pagination, params);
            if (totalCountLabel) {
                totalCountLabel.textContent = payload.pagination.total_records;
            }

            const cleanParams = new URLSearchParams();
            for (const [k, v] of params.entries()) {
                if (v && !(k === 'sort' && v === 'newest') && !(k === 'page' && v === '1')) {
                    cleanParams.set(k, v);
                }
            }
            const queryStr = cleanParams.toString();
            const newUrl = window.location.pathname + (queryStr ? `?${queryStr}` : '');
            window.history.replaceState({}, '', newUrl);
        } catch (err) {
            console.warn('Fetch API fallback:', err);
        }
    }

    function escapeHtml(str) {
        const div = document.createElement('div');
        div.textContent = str ?? '';
        return div.innerHTML;
    }

    function renderCandidateCards(candidates) {
        if (!candidates || candidates.length === 0) {
            gridContainer.innerHTML = `
                <div class="empty-state" style="grid-column: 1 / -1;">
                    <h3>Không tìm thấy hồ sơ ứng viên phù hợp</h3>
                    <p>Hãy thử nhập kỹ năng khác (VD: PHP, ReactJS, Python, SQL) hoặc chọn lại bộ lọc.</p>
                    <a href="index.php" class="btn btn-primary">Xem toàn bộ hồ sơ</a>
                </div>
            `;
            return;
        }

        gridContainer.innerHTML = candidates.map(cv => {
            const skillsArr = (cv.skills || '')
                .split(',')
                .map(s => s.trim())
                .filter(Boolean);
            const visibleSkills = skillsArr.slice(0, 3)
                .map(s => `<span class="skill-chip">${escapeHtml(s)}</span>`)
                .join('');
            const moreChip = skillsArr.length > 3
                ? `<span class="skill-chip">+${skillsArr.length - 3}</span>`
                : '';

            const expDisplay = `${Number(cv.exp_years || 0).toFixed(1)} năm KN`;

            return `
                <article class="student-card">
                    <div class="card-banner">
                        <span class="card-gpa-badge">${escapeHtml(expDisplay)}</span>
                    </div>
                    <div class="card-avatar-wrap">
                        <img src="${escapeHtml(cv.avatar_url)}" alt="${escapeHtml(cv.fullname)}" loading="lazy">
                    </div>
                    <div class="card-body">
                        <span class="card-code">${escapeHtml(cv.candidate_code)}</span>
                        <h3 class="card-name">${escapeHtml(cv.fullname)}</h3>
                        <span class="card-class">${escapeHtml(cv.position)}</span>
                        <p class="card-major">${escapeHtml(cv.department)}</p>
                        <div class="card-skills">${visibleSkills}${moreChip}</div>
                        <a href="detail.php?id=${Number(cv.id)}" class="card-footer-btn">
                            <span>Xem Hồ sơ CV</span>
                            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3"><path d="M5 12h14M13 5l7 7-7 7"/></svg>
                        </a>
                    </div>
                </article>
            `;
        }).join('');
    }

    function renderPagination(meta, params) {
        if (!paginationContainer) return;
        if (!meta || meta.total_pages <= 1) {
            paginationContainer.innerHTML = '';
            return;
        }

        let html = '';
        for (let p = 1; p <= meta.total_pages; p++) {
            const linkParams = new URLSearchParams(params);
            linkParams.set('page', String(p));
            const activeClass = p === meta.current_page ? 'active' : '';
            html += `<a href="?${linkParams.toString()}" data-page="${p}" class="page-link ${activeClass}">${p}</a>`;
        }
        paginationContainer.innerHTML = html;

        paginationContainer.querySelectorAll('.page-link').forEach(link => {
            link.addEventListener('click', (e) => {
                e.preventDefault();
                const targetPage = parseInt(link.getAttribute('data-page'), 10) || 1;
                fetchCandidates(targetPage);
                window.scrollTo({ top: 240, behavior: 'smooth' });
            });
        });
    }
});
