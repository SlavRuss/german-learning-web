const API_URL = window.location.origin;
let currentOpenType = null;

function getAuthHeaders() {
    const token = localStorage.getItem('access_token');
    return {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json'
    };
}

document.getElementById('alphabetBtn').addEventListener('click', () => {
    window.location.href = '/alphabet.html';
});

let wordsSubmenuOpen = false;
const wordsBtn = document.getElementById('wordsBtn');
const wordsSubmenu = document.getElementById('wordsSubmenu');
const wordsArrow = document.getElementById('wordsArrow');

function hideWordList() {
    const wordList = document.getElementById('wordListContainer');
    wordList.classList.remove('show');
    currentOpenType = null;
}

function showWordList() {
    const wordList = document.getElementById('wordListContainer');
    if (currentOpenType) {
        wordList.classList.add('show');
    }
}

wordsBtn.addEventListener('click', () => {
    if (currentOpenType) {
        hideWordList();
        currentOpenType = null;
    }
    
    if (wordsSubmenuOpen) {
        wordsSubmenu.classList.remove('show');
        wordsArrow.textContent = '▼';
        wordsBtn.classList.remove('active');
        wordsSubmenuOpen = false;
    } else {
        wordsSubmenu.classList.add('show');
        wordsArrow.textContent = '▲';
        wordsBtn.classList.add('active');
        wordsSubmenuOpen = true;
    }
});

async function loadWordsByType(type) {
    const container = document.getElementById('wordListContainer');
    const typeNames = {
        'noun': 'Существительные',
        'adjective': 'Прилагательные',
        'adverb': 'Наречия',
        'verb': 'Глаголы',
        'particle': 'Частицы',
        'pronoun': 'Местоимения',
        'conjunction': 'Союзы',
        'preposition': 'Предлоги'
    };
    
    if (currentOpenType === type) {
        container.classList.remove('show');
        currentOpenType = null;
        return;
    }
    
    if (wordsSubmenuOpen) {
        wordsSubmenu.classList.remove('show');
        wordsArrow.textContent = '▼';
        wordsBtn.classList.remove('active');
        wordsSubmenuOpen = false;
    }
    
    container.innerHTML = '<div class="loading">Загрузка слов...</div>';
    container.classList.add('show');
    
    try {
        const response = await fetch(`${API_URL}/api/words/by-type/${type}`, {
            headers: getAuthHeaders()
        });
        
        if (response.status === 401) {
            window.location.href = '/login.html';
            return;
        }
        
        const words = await response.json();
        
        if (words.length === 0) {
            container.innerHTML = `
                <div style="text-align: center; padding: 2rem; color: #7f8c8d;">
                    📖 Слова типа "${typeNames[type]}" пока не изучены.<br>
                    Изучайте ежедневные слова, чтобы пополнять словарь!
                </div>
            `;
        } else {
            container.innerHTML = `
                <div style="margin-bottom: 1rem;">
                    <span class="current-section-title">📖 ${typeNames[type]} (${words.length} слов)</span>
                </div>
                ${words.map(word => `
                    <div class="word-item">
                        <div>
                            <span class="word-german">${word.german}</span>
                            <span class="word-transcription">${word.transcription || ''}</span>
                        </div>
                        <div class="word-translation">${word.translation}</div>
                        <div class="word-example">📝 ${word.example || 'Пример отсутствует'}</div>
                        <div class="word-learned">✅ изучено</div>
                    </div>
                `).join('')}
            `;
        }
        
        currentOpenType = type;
        
    } catch (error) {
        container.innerHTML = '<div class="loading">Ошибка загрузки слов</div>';
    }
}

document.querySelectorAll('.submenu-btn').forEach(btn => {
    btn.addEventListener('click', (e) => {
        e.stopPropagation();
        const type = btn.dataset.type;
        loadWordsByType(type);
    });
});

const token = localStorage.getItem('access_token');
if (!token) {
    window.location.href = '/login.html';
}