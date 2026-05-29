const API_URL = window.location.origin;
let currentOpenSection = null;
let sentencesData = [];
let idiomsData = [];
let poemsData = [];

function getAuthHeaders() {
    const token = localStorage.getItem('access_token');
    return {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json'
    };
}

async function loadSentences() {
    try {
        const response = await fetch(`${API_URL}/api/phrases/sentences`, {
            headers: getAuthHeaders()
        });
        if (response.ok) {
            const data = await response.json();
            sentencesData = data.sentences || [];
        } else {
            sentencesData = [];
        }
        renderSentences();
    } catch (error) {
        sentencesData = [];
        renderSentences();
    }
}

async function loadIdioms() {
    try {
        const response = await fetch(`${API_URL}/api/phrases/idioms`, {
            headers: getAuthHeaders()
        });
        if (response.ok) {
            const data = await response.json();
            idiomsData = data.idioms || [];
        } else {
            idiomsData = [];
        }
        renderIdioms();
    } catch (error) {
        idiomsData = [];
        renderIdioms();
    }
}

async function loadPoems() {
    try {
        const response = await fetch(`${API_URL}/api/phrases/poems`, {
            headers: getAuthHeaders()
        });
        if (response.ok) {
            const data = await response.json();
            poemsData = data.poems || [];
        } else {
            poemsData = [];
        }
        renderPoems();
    } catch (error) {
        poemsData = [];
        renderPoems();
    }
}

function renderSentences() {
    const container = document.getElementById('sentencesList');
    if (sentencesData.length === 0) {
        container.innerHTML = '<div class="loading">Нет данных</div>';
        return;
    }
    container.innerHTML = sentencesData.map(item => `
        <div class="content-item">
            <div class="content-german">🇩🇪 ${item.german}</div>
            <div class="content-translation">🇷🇺 ${item.translation}</div>
        </div>
    `).join('');
}

function renderIdioms() {
    const container = document.getElementById('idiomsList');
    if (idiomsData.length === 0) {
        container.innerHTML = '<div class="loading">Нет данных</div>';
        return;
    }
    container.innerHTML = idiomsData.map(item => `
        <div class="content-item">
            <div class="content-german">🇩🇪 ${item.german}</div>
            <div class="content-translation">🇷🇺 ${item.translation}</div>
            <div class="content-meaning">💡 ${item.meaning}</div>
        </div>
    `).join('');
}

function renderPoems() {
    const container = document.getElementById('poemsList');
    if (poemsData.length === 0) {
        container.innerHTML = '<div class="loading">Нет данных</div>';
        return;
    }
    container.innerHTML = poemsData.map(item => `
        <div class="content-item">
            <div class="content-german">📖 ${item.title}</div>
            <div class="content-text">${item.text}</div>
            <div class="content-translation">🇷🇺 ${item.translation}</div>
        </div>
    `).join('');
}

function toggleSection(sectionId, wrapperId) {
    const wrapper = document.getElementById(wrapperId);
    const btn = document.getElementById(sectionId + 'Btn');
    const btnArrow = btn.querySelector('span:last-child');
    
    if (currentOpenSection === sectionId) {
        wrapper.style.display = 'none';
        btnArrow.textContent = '▼';
        btn.classList.remove('active');
        currentOpenSection = null;
    } else {
        if (currentOpenSection) {
            const prevBtn = document.getElementById(currentOpenSection + 'Btn');
            const prevWrapper = document.getElementById(currentOpenSection + 'Wrapper');
            const prevBtnArrow = prevBtn.querySelector('span:last-child');
            prevWrapper.style.display = 'none';
            prevBtnArrow.textContent = '▼';
            prevBtn.classList.remove('active');
        }
        
        wrapper.style.display = 'block';
        btnArrow.textContent = '▲';
        btn.classList.add('active');
        currentOpenSection = sectionId;
    }
}

document.getElementById('sentencesBtn').addEventListener('click', () => {
    toggleSection('sentences', 'sentencesWrapper');
});

document.getElementById('idiomsBtn').addEventListener('click', () => {
    toggleSection('idioms', 'idiomsWrapper');
});

document.getElementById('poemsBtn').addEventListener('click', () => {
    toggleSection('poems', 'poemsWrapper');
});

const token = localStorage.getItem('access_token');
if (!token) {
    window.location.href = '/login.html';
} else {
    loadSentences();
    loadIdioms();
    loadPoems();
}