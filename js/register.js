const API_URL = window.location.origin;

const token = localStorage.getItem('access_token');
if (token) {
    window.location.href = '/profile.html';
}

document.getElementById('registerForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const username = document.getElementById('username').value.trim();
    const email = document.getElementById('email').value.trim();
    const password = document.getElementById('password').value;
    
    const errorDiv = document.getElementById('errorMessage');
    const successDiv = document.getElementById('successMessage');
    
    errorDiv.style.display = 'none';
    successDiv.style.display = 'none';
    
    if (username.length < 2) {
        errorDiv.textContent = 'Имя должно содержать минимум 2 символа';
        errorDiv.style.display = 'block';
        return;
    }
    
    if (password.length < 6) {
        errorDiv.textContent = 'Пароль должен содержать минимум 6 символов';
        errorDiv.style.display = 'block';
        return;
    }
    
    const submitBtn = document.querySelector('.btn-register');
    submitBtn.disabled = true;
    submitBtn.textContent = 'Регистрация...';
    
    try {
        const response = await fetch(`${API_URL}/api/auth/register`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ username, email, password })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            successDiv.textContent = 'Регистрация успешна! Перенаправляем на вход...';
            successDiv.style.display = 'block';
            
            setTimeout(() => {
                window.location.href = '/login.html';
            }, 2000);
        } else {
            errorDiv.textContent = data.detail || 'Ошибка регистрации';
            errorDiv.style.display = 'block';
        }
    } catch (error) {
        errorDiv.textContent = 'Ошибка соединения с сервером';
        errorDiv.style.display = 'block';
    } finally {
        submitBtn.disabled = false;
        submitBtn.textContent = 'Зарегистрироваться';
    }
});