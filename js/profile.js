const API_URL = window.location.origin;
let pendingAdultSetting = null;
let currentAdultState = false;

function getAuthHeaders() {
    const token = localStorage.getItem('access_token');
    return {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json'
    };
}

function showMessage(text, type) {
    const messageDiv = document.getElementById('message');
    if (!messageDiv) return;
    messageDiv.textContent = text;
    messageDiv.className = `message ${type}`;
    messageDiv.style.display = 'block';
    setTimeout(() => {
        messageDiv.style.display = 'none';
    }, 3000);
}

function copyToClipboard(text, successMessage) {
    navigator.clipboard.writeText(text).then(() => {
        showMessage(successMessage, 'success');
    }).catch(() => {
        showMessage('Не удалось скопировать', 'error');
    });
}

function startLesson() {
    const levelElement = document.getElementById('level');
    const dayElement = document.getElementById('currentDay');
    
    if (!levelElement || !dayElement) {
        console.error('Level or day elements not found');
        showMessage('Error: could not determine current lesson', 'error');
        return;
    }
    
    const level = levelElement.textContent;
    const day = dayElement.textContent;
    
    console.log(`Starting lesson from profile: level ${level}, day ${day}`);
    
    localStorage.setItem('start_day', day);
    localStorage.setItem('start_level', level);
    
    window.location.href = '/lesson.html';
}

function goToAllLessons() {
    window.location.href = '/lessons.html';
}

function goToDictionary() {
    window.location.href = '/dictionary.html';
}

function goToDailyWord() {
    window.location.href = '/words.html';
}

function goToTranslator() {
    window.location.href = '/translator.html';
}

function goToPhrases() {
    window.location.href = '/phrases.html';
}

function goToAdult() {
    window.location.href = '/adult.html';
}

function goToBlitz() {
    window.location.href = '/blitz.html';
}

function openSupportModal() {
    document.getElementById('supportModal').style.display = 'flex';
}

function closeSupportModal() {
    document.getElementById('supportModal').style.display = 'none';
}

function syncThemeFromSettings() {
    const darkModeCheckbox = document.getElementById('settingsDarkMode');
    if (darkModeCheckbox) {
        const isDark = document.body.classList.contains('dark-mode');
        darkModeCheckbox.checked = isDark;
    }
}

async function loadProfile() {
    const token = localStorage.getItem('access_token');
    
    if (!token) {
        window.location.href = '/login.html';
        return;
    }
    
    try {
        const response = await fetch(`${API_URL}/api/auth/me`, {
            headers: getAuthHeaders()
        });
        
        if (response.status === 401) {
            localStorage.removeItem('access_token');
            window.location.href = '/login.html';
            return;
        }
        
        if (!response.ok) {
            throw new Error('Failed to load profile');
        }
        
        const user = await response.json();
        
        document.getElementById('username').textContent = user.username;
        document.getElementById('level').textContent = user.current_level;
        document.getElementById('currentDay').textContent = user.current_day;
        document.getElementById('completedTasks').textContent = user.completed_tasks;
        
        const totalTasks = 300;
        const progressPercent = totalTasks > 0 ? (user.completed_tasks / totalTasks * 100).toFixed(0) : 0;
        
        document.getElementById('progressPercent').textContent = `${progressPercent}%`;
        document.getElementById('progressFill').style.width = `${progressPercent}%`;
        document.getElementById('progressFill').textContent = progressPercent > 15 ? `${progressPercent}%` : '';
        
        document.getElementById('settingsUsername').value = user.username;
        document.getElementById('settingsLevel').value = user.current_level;
        document.getElementById('settingsDailyWords').checked = user.daily_words_enabled === 1 || user.daily_words_enabled === true;
        document.getElementById('settingsTranslator').checked = user.translator_enabled === 1 || user.translator_enabled === true;
        document.getElementById('settingsBlitz').checked = user.blitz_enabled === 1 || user.blitz_enabled === true;
        
        currentAdultState = user.adult_content === 1 || user.adult_content === true;
        document.getElementById('settingsAdult').checked = currentAdultState;
        
        const dailyWordBtn = document.getElementById('dailyWordBtn');
        const translatorBtn = document.getElementById('translatorBtn');
        const blitzBtn = document.getElementById('blitzBtn');
        const adultBtn = document.getElementById('adultBtn');
        
        if (user.daily_words_enabled) {
            dailyWordBtn.classList.remove('hidden');
        } else {
            dailyWordBtn.classList.add('hidden');
        }
        
        if (user.translator_enabled) {
            translatorBtn.classList.remove('hidden');
        } else {
            translatorBtn.classList.add('hidden');
        }
        
        if (user.blitz_enabled) {
            blitzBtn.classList.remove('hidden');
        } else {
            blitzBtn.classList.add('hidden');
        }
        
        if (user.adult_content) {
            adultBtn.classList.remove('hidden');
        } else {
            adultBtn.classList.add('hidden');
        }
        
        syncThemeFromSettings();
        
    } catch (error) {
        console.error('Error loading profile:', error);
        showMessage('Error loading profile', 'error');
    }
}

function showAdultConfirm(callback) {
    const modal = document.getElementById('confirmModal');
    modal.style.display = 'flex';
    
    const confirmYes = document.getElementById('confirmYes');
    const confirmNo = document.getElementById('confirmNo');
    
    const handleYes = () => {
        modal.style.display = 'none';
        confirmYes.removeEventListener('click', handleYes);
        confirmNo.removeEventListener('click', handleNo);
        if (callback) callback(true);
    };
    
    const handleNo = () => {
        modal.style.display = 'none';
        confirmYes.removeEventListener('click', handleYes);
        confirmNo.removeEventListener('click', handleNo);
        if (callback) callback(false);
    };
    
    confirmYes.addEventListener('click', handleYes);
    confirmNo.addEventListener('click', handleNo);
}

async function saveSettings() {
    const adultCheckbox = document.getElementById('settingsAdult');
    const newAdultState = adultCheckbox.checked;
    
    if (newAdultState && !currentAdultState) {
        let confirmed = false;
        await new Promise((resolve) => {
            showAdultConfirm((result) => {
                confirmed = result;
                resolve();
            });
        });
        
        if (!confirmed) {
            adultCheckbox.checked = false;
            return;
        }
    }
    
    const darkModeCheckbox = document.getElementById('settingsDarkMode');
    if (darkModeCheckbox && typeof toggleTheme === 'function') {
        const isDarkNow = document.body.classList.contains('dark-mode');
        if (darkModeCheckbox.checked !== isDarkNow) {
            toggleTheme();
        }
    }
    
    const settings = {
        username: document.getElementById('settingsUsername').value,
        current_level: document.getElementById('settingsLevel').value,
        daily_words_enabled: document.getElementById('settingsDailyWords').checked,
        translator_enabled: document.getElementById('settingsTranslator').checked,
        blitz_enabled: document.getElementById('settingsBlitz').checked,
        adult_content: adultCheckbox.checked
    };
    
    try {
        const response = await fetch(`${API_URL}/api/auth/me`, {
            method: 'PUT',
            headers: getAuthHeaders(),
            body: JSON.stringify(settings)
        });
        
        if (response.status === 401) {
            localStorage.removeItem('access_token');
            window.location.href = '/login.html';
            return;
        }
        
        if (response.ok) {
            showMessage('Settings saved', 'success');
            await loadProfile();
            document.getElementById('settingsModal').style.display = 'none';
        } else {
            const error = await response.json();
            showMessage(error.detail || 'Error saving settings', 'error');
        }
    } catch (error) {
        showMessage('Connection error', 'error');
    }
}

function logout() {
    localStorage.removeItem('access_token');
    window.location.href = '/';
}

function openSettingsModal() {
    syncThemeFromSettings();
    document.getElementById('settingsModal').style.display = 'flex';
}

function closeSettingsModal() {
    document.getElementById('settingsModal').style.display = 'none';
}

initTheme();
loadProfile();

document.getElementById('startLessonBtn').addEventListener('click', startLesson);
document.getElementById('allLessonsBtn').addEventListener('click', goToAllLessons);
document.getElementById('dictionaryBtn').addEventListener('click', goToDictionary);
document.getElementById('dailyWordBtn').addEventListener('click', goToDailyWord);
document.getElementById('translatorBtn').addEventListener('click', goToTranslator);
document.getElementById('phrasesBtn').addEventListener('click', goToPhrases);
document.getElementById('adultBtn').addEventListener('click', goToAdult);
document.getElementById('blitzBtn').addEventListener('click', goToBlitz);
document.getElementById('modalSupportBtn').addEventListener('click', openSupportModal);
document.getElementById('openSettingsBtn').addEventListener('click', openSettingsModal);
document.getElementById('closeSettingsBtn').addEventListener('click', closeSettingsModal);
document.getElementById('closeSupportBtn').addEventListener('click', closeSupportModal);

window.addEventListener('click', (e) => {
    const settingsModal = document.getElementById('settingsModal');
    if (e.target === settingsModal) {
        settingsModal.style.display = 'none';
    }
    const supportModal = document.getElementById('supportModal');
    if (e.target === supportModal) {
        supportModal.style.display = 'none';
    }
    const confirmModal = document.getElementById('confirmModal');
    if (e.target === confirmModal) {
        confirmModal.style.display = 'none';
    }
});