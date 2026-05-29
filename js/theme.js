// frontend/js/theme.js

function initTheme() {
    const savedTheme = localStorage.getItem('darkMode');
    const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
    
    let isDark = false;
    
    if (savedTheme !== null) {
        isDark = savedTheme === 'true';
    } else {
        isDark = prefersDark;
    }
    
    if (isDark) {
        document.body.classList.add('dark-mode');
    } else {
        document.body.classList.remove('dark-mode');
    }
    
    updateThemeToggleButton();
    
    return isDark;
}

function toggleTheme() {
    const isDark = document.body.classList.toggle('dark-mode');
    localStorage.setItem('darkMode', isDark);
    updateThemeToggleButton();
    return isDark;
}

function updateThemeToggleButton() {
    const isDark = document.body.classList.contains('dark-mode');
    const themeBtn = document.getElementById('themeToggleBtn');
    
    if (themeBtn) {
        themeBtn.textContent = isDark ? '☀️ Светлая тема' : '🌙 Тёмная тема';
    }
    
    const settingsDarkMode = document.getElementById('settingsDarkMode');
    if (settingsDarkMode) {
        settingsDarkMode.checked = isDark;
    }
}

function applyThemeToElement(element, darkClass) {
    if (document.body.classList.contains('dark-mode')) {
        element.classList.add(darkClass);
    } else {
        element.classList.remove(darkClass);
    }
}

function watchSystemTheme(callback) {
    const mediaQuery = window.matchMedia('(prefers-color-scheme: dark)');
    const handler = (e) => {
        const savedTheme = localStorage.getItem('darkMode');
        if (savedTheme === null) {
            if (e.matches) {
                document.body.classList.add('dark-mode');
            } else {
                document.body.classList.remove('dark-mode');
            }
            updateThemeToggleButton();
            if (callback) callback(e.matches);
        }
    };
    mediaQuery.addEventListener('change', handler);
    return () => mediaQuery.removeEventListener('change', handler);
}

if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initTheme);
} else {
    initTheme();
}