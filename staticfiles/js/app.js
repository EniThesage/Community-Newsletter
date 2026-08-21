const profileTrigger = document.getElementById('profile-trigger');
const profileDropdown = document.getElementById('profile-dropdown');

if (profileTrigger && profileDropdown) {

    profileTrigger.addEventListener('click', function () {

        const isOpen =
            profileDropdown.classList.toggle('show');

        profileTrigger.setAttribute(
            'aria-expanded',
            isOpen
        );
    });


    document.addEventListener('click', function (event) {

        if (!event.target.closest('.profile-menu')) {

            profileDropdown.classList.remove('show');

            profileTrigger.setAttribute(
                'aria-expanded',
                'false'
            );
        }

    });
}


// Mobile menu toggle
const mobileMenuToggle = document.getElementById('mobile-menu-toggle');
const mobileNav = document.getElementById('mobile-nav');

if (mobileMenuToggle && mobileNav) {

    mobileMenuToggle.addEventListener('click', function () {

        const isOpen =
            mobileNav.classList.toggle('show');

        mobileMenuToggle.classList.toggle('is-open', isOpen);

        mobileMenuToggle.setAttribute(
            'aria-expanded',
            isOpen
        );
    });

    document.addEventListener('click', function (event) {

        if (!event.target.closest('.mobile-nav') &&
            !event.target.closest('.mobile-menu-toggle')) {

            mobileNav.classList.remove('show');
            mobileMenuToggle.classList.remove('is-open');

            mobileMenuToggle.setAttribute(
                'aria-expanded',
                'false'
            );
        }

    });
}


document.addEventListener('DOMContentLoaded', function () {
    const firstField = document.querySelector('#id_first_name');
    if (firstField) {
        firstField.focus();
    }
});

// Home Section Slider

document.addEventListener('DOMContentLoaded', function () {

    const track = document.getElementById('slider-track');
    if (!track) return;

    const slides = track.querySelectorAll('.slide');
    const dots = document.querySelectorAll('.slider-dot');
    const prevBtn = document.getElementById('slider-prev');
    const nextBtn = document.getElementById('slider-next');

    if (slides.length <= 1) return;

    let currentIndex = 0;
    const totalSlides = slides.length;
    const AUTO_ROTATE_MS = 6000;

    let autoRotateTimer = null;

    function goToSlide(index) {
        currentIndex = (index + totalSlides) % totalSlides;
        track.style.transform = `translateX(-${currentIndex * 100}%)`;

        dots.forEach(function (dot, i) {
            dot.classList.toggle('active', i === currentIndex);
        });
    }

    function nextSlide() {
        goToSlide(currentIndex + 1);
    }

    function prevSlide() {
        goToSlide(currentIndex - 1);
    }

    function startAutoRotate() {
        stopAutoRotate();
        autoRotateTimer = setInterval(nextSlide, AUTO_ROTATE_MS);
    }

    function stopAutoRotate() {
        if (autoRotateTimer) {
            clearInterval(autoRotateTimer);
        }
    }

    nextBtn.addEventListener('click', function () {
        nextSlide();
        startAutoRotate(); // reset timer on manual interaction
    });

    prevBtn.addEventListener('click', function () {
        prevSlide();
        startAutoRotate();
    });

    dots.forEach(function (dot) {
        dot.addEventListener('click', function () {
            goToSlide(parseInt(dot.dataset.index, 10));
            startAutoRotate();
        });
    });

    // Pause auto-rotate when the user hovers over the slider
    const sliderEl = document.getElementById('featured-slider');
    sliderEl.addEventListener('mouseenter', stopAutoRotate);
    sliderEl.addEventListener('mouseleave', startAutoRotate);

    startAutoRotate();
});

// dashboard Page Sidebar

const sidebarToggle = document.getElementById('sidebar-mobile-toggle');
const dashboardSidebar = document.getElementById('dashboard-sidebar');

if (sidebarToggle && dashboardSidebar) {

    sidebarToggle.addEventListener('click', function () {
        dashboardSidebar.classList.toggle('show');
    });

    document.addEventListener('click', function (event) {
        if (!event.target.closest('#dashboard-sidebar') &&
            !event.target.closest('#sidebar-mobile-toggle')) {
            dashboardSidebar.classList.remove('show');
        }
    });
}

const modalOverlay = document.getElementById('confirm-modal-overlay');
const modalTitle = document.getElementById('confirm-modal-title');
const modalMessage = document.getElementById('confirm-modal-message');
const modalCancelBtn = document.getElementById('confirm-modal-cancel');
const modalConfirmBtn = document.getElementById('confirm-modal-confirm');

let pendingFormId = null;

if (modalOverlay) {

    document.querySelectorAll('[data-modal-trigger]').forEach(function (trigger) {
        trigger.addEventListener('click', function () {
            pendingFormId = trigger.dataset.formId;
            modalTitle.textContent = trigger.dataset.modalTitle || 'Are you sure?';
            modalMessage.textContent = trigger.dataset.modalMessage || 'This action cannot be undone.';
            modalOverlay.classList.add('show');
        });
    });

    modalCancelBtn.addEventListener('click', function () {
        modalOverlay.classList.remove('show');
        pendingFormId = null;
    });

    modalOverlay.addEventListener('click', function (event) {
        if (event.target === modalOverlay) {
            modalOverlay.classList.remove('show');
            pendingFormId = null;
        }
    });

    modalConfirmBtn.addEventListener('click', function () {
        if (pendingFormId) {
            const form = document.getElementById(pendingFormId);
            if (form) form.submit();
        }
    });
}

// Create Post: rich text editor toolbar
const contentEditable = document.getElementById('content-editable');
const contentRaw = document.getElementById('content-raw');
const createPostForm = document.getElementById('create-post-form');

if (contentEditable && contentRaw) {

    document.querySelectorAll('.editor-toolbar [data-command]').forEach(function (btn) {
        btn.addEventListener('click', function () {
            contentEditable.focus();
            const command = btn.dataset.command;
            const value = btn.dataset.value || null;
            document.execCommand(command, false, value);
        });
    });

    document.getElementById('insert-image-btn').addEventListener('click', function () {
        const url = window.prompt('Paste an image URL:');
        if (url) {
            contentEditable.focus();
            document.execCommand('insertImage', false, url);
        }
    });

    createPostForm.addEventListener('submit', function (event) {
        contentRaw.value = contentEditable.innerHTML;

        const plainText = contentEditable.innerText.trim();

        if (!plainText) {
            event.preventDefault();
            alert('Please write some content before publishing.');
            contentEditable.focus();
            return;
        }

        const excerptField = document.getElementById('id_excerpt');
        if (excerptField && !excerptField.value) {
            excerptField.value = plainText.substring(0, 280);
        }
});
}

// Create Post: cover image preview
const coverImageInput = document.getElementById('id_cover_image');
const uploadPreview = document.getElementById('upload-preview');

if (coverImageInput && uploadPreview) {
    coverImageInput.addEventListener('change', function () {
        const file = coverImageInput.files[0];
        if (file) {
            const reader = new FileReader();
            reader.onload = function (e) {
                uploadPreview.innerHTML = `<img src="${e.target.result}" alt="Cover preview">`;
            };
            reader.readAsDataURL(file);
        }
    });
}

// Theme toggle (header moon icon) — quick light/dark flip
const themeToggleBtn = document.getElementById('theme-toggle');

if (themeToggleBtn) {
    themeToggleBtn.addEventListener('click', function () {
        const html = document.documentElement;
        const current = html.getAttribute('data-theme');
        const next = current === 'dark' ? 'light' : 'dark';
        html.setAttribute('data-theme', next);

        fetch('/accounts/settings/theme/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/x-www-form-urlencoded',
                'X-CSRFToken': getCookie('csrftoken'),
            },
            body: `theme=${next}`,
        })
        .then(function (response) {
            if (!response.ok) {
                console.error('Theme save failed:', response.status);
            }
            return response.json();
        })
        .then(function (data) {
            console.log('Theme saved:', data);
        })
        .catch(function (error) {
            console.error('Theme save error:', error);
        });
    });
}

function getCookie(name) {
    const value = `; ${document.cookie}`;
    const parts = value.split(`; ${name}=`);
    if (parts.length === 2) return parts.pop().split(';').shift();
    return '';
}

// Post detail: reply toggle
document.querySelectorAll('.reply-toggle-btn').forEach(function (btn) {
    btn.addEventListener('click', function () {
        const commentId = btn.dataset.commentId;
        const form = document.getElementById(`reply-form-${commentId}`);
        if (form) {
            form.style.display = form.style.display === 'none' ? 'flex' : 'none';
        }
    });
});

// Post detail: share button
const shareBtn = document.getElementById('share-btn');
if (shareBtn) {
    shareBtn.addEventListener('click', function () {
        const url = shareBtn.dataset.url;
        if (navigator.share) {
            navigator.share({ title: document.title, url: url });
        } else {
            navigator.clipboard.writeText(url).then(function () {
                const original = shareBtn.innerHTML;
                shareBtn.innerHTML = '<i class="fa-solid fa-check"></i> Copied!';
                setTimeout(function () {
                    shareBtn.innerHTML = original;
                }, 2000);
            });
        }
    });
}

const previewBtn = document.getElementById('preview-btn');
if (previewBtn) {
    previewBtn.addEventListener('click', function () {
        const title = document.getElementById('id_title').value || 'Untitled';
        const content = contentEditable ? contentEditable.innerHTML : '';
        const previewWindow = window.open('', '_blank');
        previewWindow.document.write(`
            <html>
            <head>
                <title>Preview: ${title}</title>
                <link rel="stylesheet" href="${window.location.origin}/static/css/post_detail.css">
                <style>body{max-width:760px;margin:40px auto;font-family:Georgia,serif;padding:0 20px;}</style>
            </head>
            <body>
                <h1 style="font-size:38px;">${title}</h1>
                <div class="post-detail-content">${content}</div>
            </body>
            </html>
        `);
        previewWindow.document.close();
    });
}