const API_URL = window.location.origin;
let adultWords = [];
let adultSentences = [];

function getAuthHeaders() {
    const token = localStorage.getItem('access_token');
    return {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json'
    };
}

async function loadAdultWords() {
    try {
        const response = await fetch(`${API_URL}/api/adult/words`, {
            headers: getAuthHeaders()
        });
        
        if (response.ok) {
            const data = await response.json();
            adultWords = data.words || [];
            renderWords();
        } else {
            useFallbackWords();
        }
    } catch (error) {
        useFallbackWords();
    }
}

async function loadAdultSentences() {
    try {
        const response = await fetch(`${API_URL}/api/adult/sentences`, {
            headers: getAuthHeaders()
        });
        
        if (response.ok) {
            const data = await response.json();
            adultSentences = data.sentences || [];
            renderSentences();
        } else {
            useFallbackSentences();
        }
    } catch (error) {
        useFallbackSentences();
    }
}

function useFallbackWords() {
    adultWords = [
        { german: "Scheiße", transcription: "[шайсе]", translation: "дерьмо", russianAnalog: "бля, твою мать", example: "Das ist mir Scheißegal!" },
        { german: "Arschloch", transcription: "[аршлох]", translation: "мудак", russianAnalog: "уёбок", example: "Du bist ein Arschloch!" },
        { german: "Fick dich", transcription: "[фик дих]", translation: "пошёл нахуй", russianAnalog: "ебись", example: "Fick dich, Alter!" }
    ];
    renderWords();
}

function useFallbackSentences() {
    adultSentences = [
        { german: "Du bist so ein Arschloch!", translation: "Ты такой мудак!", russianAnalog: "Ты ёбаный уёбок!" },
        { german: "Fick dich, Alter!", translation: "Пошёл нахуй, приятель!", russianAnalog: "Иди нахуй!" }
    ];
    renderSentences();
}

function renderWords() {
    const container = document.getElementById('wordsPanel');
    if (adultWords.length === 0) {
        container.innerHTML = '<div class="loading">Нет данных</div>';
        return;
    }
    
    container.innerHTML = adultWords.map(word => `
        <div class="word-card">
            <div>
                <span class="word-german">🇩🇪 ${word.german}</span>
                <span class="word-transcription">${word.transcription || ''}</span>
            </div>
            <div class="word-translation">🇷🇺 ${word.translation}</div>
            <div class="word-example">📝 ${word.example || 'Пример отсутствует'}</div>
            <div class="word-russian-analog">💬 Русский аналог: ${word.russianAnalog}</div>
        </div>
    `).join('');
}

function renderSentences() {
    const container = document.getElementById('sentencesPanel');
    if (adultSentences.length === 0) {
        container.innerHTML = '<div class="loading">Нет данных</div>';
        return;
    }
    
    container.innerHTML = adultSentences.map(sentence => `
        <div class="sentence-card">
            <div class="sentence-german">🇩🇪 ${sentence.german}</div>
            <div class="sentence-translation">🇷🇺 ${sentence.translation}</div>
            <div class="sentence-analog">💬 Русский аналог: ${sentence.russianAnalog}</div>
        </div>
    `).join('');
}

function initTabs() {
    const tabs = document.querySelectorAll('.tab-btn');
    tabs.forEach(tab => {
        tab.addEventListener('click', () => {
            tabs.forEach(t => t.classList.remove('active'));
            tab.classList.add('active');
            
            document.getElementById('wordsPanel').classList.remove('active');
            document.getElementById('sentencesPanel').classList.remove('active');
            
            const tabName = tab.dataset.tab;
            if (tabName === 'words') {
                document.getElementById('wordsPanel').classList.add('active');
            } else if (tabName === 'sentences') {
                document.getElementById('sentencesPanel').classList.add('active');
            }
        });
    });
}

function checkAuth() {
    const token = localStorage.getItem('access_token');
    if (!token) {
        window.location.href = '/login.html';
        return false;
    }
    return true;
}

async function checkAdultAccess() {
    try {
        const response = await fetch(`${API_URL}/api/auth/me`, {
            headers: {
                'Authorization': `Bearer ${localStorage.getItem('access_token')}`,
                'Content-Type': 'application/json'
            }
        });
        
        if (response.status === 401) {
            window.location.href = '/login.html';
            return false;
        }
        
        const user = await response.json();
        if (!user.adult_content) {
            window.location.href = '/profile.html';
            return false;
        }
        return true;
    } catch (error) {
        window.location.href = '/profile.html';
        return false;
    }
}

if (checkAuth()) {
    checkAdultAccess().then(hasAccess => {
        if (hasAccess) {
            loadAdultWords();
            loadAdultSentences();
            initTabs();
        }
    });
}