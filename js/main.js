const API_URL = window.location.origin;

function logout() {
    localStorage.removeItem('access_token');
    window.location.href = '/';
}

function updateAuthButtons() {
    const token = localStorage.getItem('access_token');
    const authButtons = document.getElementById('auth-buttons');
    
    if (token) {
        authButtons.innerHTML = `
            <a href="/profile.html" class="btn btn-primary">Мой профиль</a>
            <button onclick="logout()" class="btn btn-secondary">Выйти</button>
        `;
    }
}

updateAuthButtons();