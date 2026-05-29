const API_URL = window.location.origin;
let currentLevel = 'A1';
let userData = null;

function getAuthHeaders() {
    const token = localStorage.getItem('access_token');
    return {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json'
    };
}

function showLoading(text) {
    const overlay = document.getElementById('loadingOverlay');
    const textEl = document.getElementById('loadingText');
    if (textEl) textEl.textContent = text;
    if (overlay) overlay.classList.add('active');
}

function hideLoading() {
    const overlay = document.getElementById('loadingOverlay');
    if (overlay) overlay.classList.remove('active');
}

async function generateLesson(level, day) {
    const url = `${API_URL}/api/ai/generate-lesson?level=${level}&day=${day}`;
    const response = await fetch(url, {
        method: 'POST',
        headers: getAuthHeaders()
    });
    if (!response.ok) {
        throw new Error('Failed to generate lesson');
    }
    return await response.json();
}

async function startLesson(day) {
    const lessonCard = document.querySelector(`.lesson-card[data-day='${day}']`);
    if (lessonCard && lessonCard.classList.contains('generating')) {
        return;
    }
    
    showLoading('Checking lesson...');
    
    try {
        const checkResponse = await fetch(`${API_URL}/api/lessons/${currentLevel}/${day}`, {
            headers: getAuthHeaders()
        });
        
        if (checkResponse.status === 404) {
            if (lessonCard) {
                lessonCard.classList.add('generating');
            }
            
            showLoading(`Generating lesson ${day} via AI...`);
            await generateLesson(currentLevel, day);
            hideLoading();
            
            if (lessonCard) {
                lessonCard.classList.remove('generating');
            }
        }
        
        localStorage.setItem('start_day', day);
        localStorage.setItem('start_level', currentLevel);
        window.location.href = '/lesson.html';
        
    } catch (error) {
        hideLoading();
        alert('Error: ' + error.message);
        if (lessonCard) {
            lessonCard.classList.remove('generating');
        }
    }
}

async function loadUserProfile() {
    try {
        const response = await fetch(`${API_URL}/api/auth/me`, {
            headers: getAuthHeaders()
        });
        
        if (response.status === 401) {
            window.location.href = '/login.html';
            return null;
        }
        
        userData = await response.json();
        document.getElementById('levelBadge').textContent = userData.current_level;
        document.getElementById('completedBadge').textContent = `Completed: ${userData.completed_tasks}`;
        return userData;
    } catch (error) {
        console.error('Profile load error:', error);
        return null;
    }
}

function updateActiveLevelButton() {
    document.querySelectorAll('.level-btn').forEach(btn => {
        if (btn.dataset.level === currentLevel) {
            btn.classList.add('active');
        } else {
            btn.classList.remove('active');
        }
    });
}

async function loadLessonsForLevel(level) {
    const lessonsGrid = document.getElementById('lessonsGrid');
    lessonsGrid.innerHTML = '<div class="loading">Loading lessons...</div>';
    
    try {
        const response = await fetch(`${API_URL}/api/lessons/all-progress/${level}`, {
            headers: getAuthHeaders()
        });
        
        if (!response.ok) {
            throw new Error('Failed to load progress');
        }
        
        const progressMap = await response.json();
        renderLessonsGrid(level, progressMap);
    } catch (error) {
        console.error('Error loading lessons:', error);
        lessonsGrid.innerHTML = '<div class="loading">Error loading. Check server connection.</div>';
    }
}

function renderLessonsGrid(level, progressMap) {
    const lessonsGrid = document.getElementById('lessonsGrid');
    let currentDay = userData ? (level === userData.current_level ? userData.current_day : 1) : 1;
    
    let completedCount = 0;
    for (let day = 1; day <= 60; day++) {
        if (progressMap[day]?.is_completed) completedCount++;
    }
    
    document.getElementById('progressInfo').textContent = `Day ${currentDay} of 60 | Completed: ${completedCount}`;
    
    let html = '';
    
    for (let day = 1; day <= 60; day++) {
        const isCompleted = progressMap[day]?.is_completed || false;
        let statusClass = 'locked';
        let statusText = '🔒';
        let canStart = false;
        
        if (isCompleted) {
            statusClass = 'completed';
            statusText = '✅';
            canStart = true;
        } else if (day === currentDay && level === userData?.current_level) {
            statusClass = 'current';
            statusText = '🎯';
            canStart = true;
        } else if (day === 1 && level !== userData?.current_level) {
            statusClass = 'available';
            statusText = '📖';
            canStart = true;
        } else if (level !== userData?.current_level && progressMap[day-1]?.is_completed) {
            statusClass = 'available';
            statusText = '📖';
            canStart = true;
        } else if (day < currentDay && level === userData?.current_level) {
            statusClass = 'completed';
            statusText = '✅';
            canStart = true;
        }
        
        const onClick = canStart ? `onclick="startLesson(${day})"` : '';
        
        html += `
            <div class="lesson-card ${statusClass}" data-day="${day}" ${onClick}>
                <div class="lesson-number">${day}</div>
                <div class="lesson-status">${statusText}</div>
                ${isCompleted ? '<div class="badge">✓</div>' : ''}
            </div>
        `;
    }
    
    lessonsGrid.innerHTML = html;
}

async function changeLevel(level) {
    if (!userData) return;
    currentLevel = level;
    updateActiveLevelButton();
    await loadLessonsForLevel(level);
}

async function init() {
    const token = localStorage.getItem('access_token');
    if (!token) {
        window.location.href = '/login.html';
        return;
    }
    
    const user = await loadUserProfile();
    if (user) {
        currentLevel = user.current_level;
        updateActiveLevelButton();
        await loadLessonsForLevel(currentLevel);
    }
}

document.querySelectorAll('.level-btn').forEach(btn => {
    btn.addEventListener('click', async () => {
        await changeLevel(btn.dataset.level);
    });
});

initTheme();
init();