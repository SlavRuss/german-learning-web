const API_URL = window.location.origin;
let historyOpen = false;
let isLoading = false;

function getAuthHeaders() {
    const token = localStorage.getItem('access_token');
    return {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json'
    };
}

function showToast(message, duration = 3000) {
    const toast = document.getElementById('toast');
    toast.textContent = message;
    toast.classList.add('show');
    setTimeout(() => {
        toast.classList.remove('show');
    }, duration);
}

async function loadDailyWord(showLoadingToast = true) {
    if (isLoading) return;
    isLoading = true;
    
    if (showLoadingToast) {
        showToast('📖 Загрузка нового слова...', 2000);
    }
    
    try {
        const response = await fetch(`${API_URL}/api/words/daily`, {
            headers: getAuthHeaders()
        });
        
        if (response.status === 401) {
            window.location.href = '/login.html';
            return;
        }
        
        if (!response.ok) {
            throw new Error('Failed to load word');
        }
        
        const word = await response.json();
        renderWord(word);
        loadStats();
        loadHistory();
        
    } catch (error) {
        document.getElementById('wordContent').innerHTML = `
            <div class="word-card">
                <div style="text-align: center; padding: 2rem;">
                    <div style="font-size: 3rem; margin-bottom: 1rem;">📖</div>
                    <h2>Не удалось загрузить слово</h2>
                    <p>Попробуйте позже</p>
                    <button class="btn btn-primary" onclick="loadDailyWord()">Обновить</button>
                </div>
            </div>
        `;
    } finally {
        isLoading = false;
    }
}

function renderWord(word) {
    document.getElementById('wordContent').innerHTML = `
        <div class="word-card">
            <div class="german-word">${word.german}</div>
            <div class="transcription">${word.transcription}</div>
            <div class="translation">${word.translation}</div>
            <div class="example">
                <strong>📝 Пример:</strong><br>
                ${word.example}
            </div>
            <div>
                <span class="level-badge">Уровень: ${word.level}</span>
                <span class="type-badge">📖 ${word.type}</span>
            </div>
            <div class="counter">
                📊 Сегодня изучено: ${word.learned_today_count} слов
            </div>
            <button class="btn btn-primary" id="nextWordBtn" onclick="loadDailyWord(true)">🔄 Следующее слово</button>
            <button class="btn btn-secondary" onclick="window.location.href='/profile.html'">↩️ В профиль</button>
        </div>
    `;
}

async function loadStats() {
    try {
        const response = await fetch(`${API_URL}/api/words/stats`, {
            headers: getAuthHeaders()
        });
        
        if (response.ok) {
            const stats = await response.json();
            document.getElementById('todayCount').textContent = `Сегодня: ${stats.today_words}`;
        }
    } catch (error) {
        console.error('Failed to load stats:', error);
    }
}

async function loadHistory() {
    try {
        const response = await fetch(`${API_URL}/api/words/history?limit=30`, {
            headers: getAuthHeaders()
        });
        
        if (!response.ok) {
            throw new Error('Failed to load history');
        }
        
        const history = await response.json();
        
        if (history.length === 0) {
            document.getElementById('historyContent').innerHTML = `
                <div style="text-align: center; padding: 1rem; color: #7f8c8d;">
                    Сегодня ещё нет изученных слов. Начните с ежедневного слова!
                </div>
            `;
            return;
        }
        
        let historyHtml = '';
        
        for (const item of history) {
            const word = item.word_data;
            historyHtml += `
                <div class="history-item">
                    <div class="history-word">${word.german}</div>
                    <div class="history-transcription">${word.transcription || ''}</div>
                    <div class="history-translation">${word.translation}</div>
                    <div class="history-example">${word.example || ''}</div>
                </div>
            `;
        }
        
        document.getElementById('historyContent').innerHTML = historyHtml;
        
    } catch (error) {
        document.getElementById('historyContent').innerHTML = `
            <div style="text-align: center; padding: 1rem; color: #e74c3c;">
                Ошибка загрузки истории
            </div>
        `;
    }
}

function toggleHistory() {
    const content = document.getElementById('historyContent');
    const icon = document.getElementById('toggleIcon');
    
    if (historyOpen) {
        content.classList.remove('open');
        icon.classList.remove('open');
        icon.textContent = '▼';
        historyOpen = false;
    } else {
        content.classList.add('open');
        icon.classList.add('open');
        icon.textContent = '▲';
        historyOpen = true;
    }
}

const token = localStorage.getItem('access_token');
if (!token) {
    window.location.href = '/login.html';
} else {
    loadDailyWord(false);
    loadStats();
    loadHistory();
}