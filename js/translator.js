const API_URL = window.location.origin;
let currentFrom = 'auto';
let currentTo = 'ru';
let historyOpen = false;

function getAuthHeaders() {
    const token = localStorage.getItem('access_token');
    return {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json'
    };
}

function showToast(message) {
    const toast = document.createElement('div');
    toast.className = 'toast';
    toast.textContent = message;
    document.body.appendChild(toast);
    setTimeout(() => toast.remove(), 3000);
}

function updateLanguageButtons() {
    const autoBtn = document.getElementById('autoLangBtn');
    const fromBtn = document.getElementById('fromGermanBtn');
    const toBtn = document.getElementById('toRussianBtn');
    
    if (autoBtn) autoBtn.classList.toggle('active', currentFrom === 'auto');
    fromBtn.classList.toggle('active', currentFrom === 'de');
    toBtn.classList.toggle('active', currentTo === 'ru');
}

function swapLanguages() {
    if (currentFrom === 'auto') {
        currentFrom = 'ru';
        currentTo = 'de';
    } else {
        const temp = currentFrom;
        currentFrom = currentTo;
        currentTo = temp;
    }
    updateLanguageButtons();
    
    const sourceText = document.getElementById('sourceText').value;
    const resultText = document.getElementById('resultText').innerHTML;
    
    if (sourceText && resultText !== 'Здесь появится перевод...' && !resultText.includes('Ошибка')) {
        const cleanResult = resultText.replace(/<span class="cached-badge">из кэша<\/span>/, '');
        document.getElementById('sourceText').value = cleanResult;
        document.getElementById('resultText').innerHTML = sourceText;
        document.getElementById('copyBtn').style.display = 'inline-block';
    } else {
        document.getElementById('resultText').innerHTML = 'Здесь появится перевод...';
        document.getElementById('copyBtn').style.display = 'none';
    }
}

async function translate() {
    const sourceText = document.getElementById('sourceText').value.trim();
    
    if (!sourceText) {
        showToast('Введите текст для перевода');
        return;
    }
    
    const translateBtn = document.getElementById('translateBtn');
    translateBtn.disabled = true;
    translateBtn.innerHTML = '<span class="loading-spinner"></span> Перевод...';
    document.getElementById('resultText').innerHTML = '⏳ Переводим...';
    document.getElementById('copyBtn').style.display = 'none';
    
    try {
        const response = await fetch(`${API_URL}/api/translator/translate`, {
            method: 'POST',
            headers: getAuthHeaders(),
            body: JSON.stringify({
                text: sourceText,
                from_lang: currentFrom,
                to_lang: currentTo
            })
        });
        
        if (response.status === 401) {
            window.location.href = '/login.html';
            return;
        }
        
        const data = await response.json();
        
        if (response.ok) {
            let resultHtml = escapeHtml(data.translation);
            if (data.cached) {
                resultHtml += ' <span class="cached-badge">из кэша</span>';
            }
            document.getElementById('resultText').innerHTML = resultHtml;
            document.getElementById('copyBtn').style.display = 'inline-block';
            loadHistory();
            
            if (data.cached && data.matched_original && data.matched_original !== sourceText) {
                showToast(`🔍 Найден в кэше: "${data.matched_original}"`);
            }
        } else {
            document.getElementById('resultText').innerHTML = data.detail || 'Ошибка перевода';
            showToast(data.detail || 'Ошибка перевода');
        }
        
    } catch (error) {
        console.error('Translation error:', error);
        document.getElementById('resultText').innerHTML = 'Ошибка соединения. Попробуйте позже.';
        showToast('Ошибка соединения с сервером');
    } finally {
        translateBtn.disabled = false;
        translateBtn.innerHTML = '🌐 Перевести';
    }
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

async function loadHistory() {
    try {
        const response = await fetch(`${API_URL}/api/translator/history?limit=30`, {
            headers: getAuthHeaders()
        });
        
        if (response.ok) {
            const data = await response.json();
            renderHistory(data.history);
        } else if (response.status === 401) {
            window.location.href = '/login.html';
        }
    } catch (error) {
        console.error('Failed to load history:', error);
        document.getElementById('historyContent').innerHTML = '<div style="text-align: center; padding: 1rem; color: #e74c3c;">Ошибка загрузки истории</div>';
    }
}

function renderHistory(history) {
    const container = document.getElementById('historyContent');
    
    if (!history || history.length === 0) {
        container.innerHTML = '<div style="text-align: center; padding: 1rem; color: #7f8c8d;">История переводов пуста</div>';
        return;
    }
    
    const langNames = {
        'de': '🇩🇪 Немецкий → 🇷🇺 Русский',
        'ru': '🇷🇺 Русский → 🇩🇪 Немецкий',
        'auto': '🤖 Авто → 🇷🇺 Русский'
    };
    
    container.innerHTML = history.map(item => `
        <div class="history-item" data-original="${escapeHtml(item.original_text).replace(/"/g, '&quot;')}" data-translation="${escapeHtml(item.translation).replace(/"/g, '&quot;')}" data-from="${item.from_lang}" data-to="${item.to_lang}">
            <div class="history-original">${escapeHtml(item.original_text)}</div>
            <div class="history-translation">${escapeHtml(item.translation)}</div>
            <div class="history-lang">${langNames[item.from_lang] || 'Перевод'}</div>
        </div>
    `).join('');
    
    document.querySelectorAll('.history-item').forEach(item => {
        item.addEventListener('click', () => {
            const original = item.dataset.original;
            const translation = item.dataset.translation;
            const fromLang = item.dataset.from;
            
            document.getElementById('sourceText').value = original;
            document.getElementById('resultText').innerHTML = translation;
            document.getElementById('copyBtn').style.display = 'inline-block';
            
            if (fromLang === 'de') {
                currentFrom = 'de';
                currentTo = 'ru';
            } else if (fromLang === 'ru') {
                currentFrom = 'ru';
                currentTo = 'de';
            } else {
                currentFrom = 'auto';
                currentTo = 'ru';
            }
            updateLanguageButtons();
            
            showToast('📋 Текст вставлен из истории');
        });
    });
}

async function clearHistory() {
    if (confirm('Вы уверены? Вся история переводов будет удалена без возможности восстановления.')) {
        try {
            const response = await fetch(`${API_URL}/api/translator/history`, {
                method: 'DELETE',
                headers: getAuthHeaders()
            });
            
            if (response.ok) {
                loadHistory();
                showToast('✅ История переводов очищена');
            } else {
                showToast('❌ Ошибка при очистке истории');
            }
        } catch (error) {
            showToast('❌ Ошибка соединения');
        }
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

function copyToClipboard() {
    const resultText = document.getElementById('resultText').innerHTML;
    const cleanText = resultText.replace(/<span class="cached-badge">из кэша<\/span>/, '');
    
    if (cleanText && cleanText !== 'Здесь появится перевод...' && !cleanText.includes('Ошибка') && !cleanText.includes('Переводим')) {
        navigator.clipboard.writeText(cleanText);
        const copyBtn = document.getElementById('copyBtn');
        const originalText = copyBtn.textContent;
        copyBtn.textContent = '✅ Скопировано!';
        setTimeout(() => {
            copyBtn.textContent = originalText;
        }, 2000);
    }
}

document.getElementById('autoLangBtn').addEventListener('click', () => {
    currentFrom = 'auto';
    currentTo = 'ru';
    updateLanguageButtons();
});

document.getElementById('fromGermanBtn').addEventListener('click', () => {
    currentFrom = 'de';
    currentTo = 'ru';
    updateLanguageButtons();
});

document.getElementById('toRussianBtn').addEventListener('click', () => {
    currentFrom = 'ru';
    currentTo = 'de';
    updateLanguageButtons();
});

document.getElementById('swapBtn').addEventListener('click', swapLanguages);
document.getElementById('translateBtn').addEventListener('click', translate);
document.getElementById('copyBtn').addEventListener('click', copyToClipboard);
document.getElementById('clearHistoryBtn').addEventListener('click', (e) => {
    e.stopPropagation();
    clearHistory();
});
document.getElementById('historyHeader').addEventListener('click', (e) => {
    if (e.target !== document.getElementById('clearHistoryBtn')) {
        toggleHistory();
    }
});

const token = localStorage.getItem('access_token');
if (!token) {
    window.location.href = '/login.html';
}

updateLanguageButtons();
loadHistory();

document.getElementById('sourceText').addEventListener('keydown', (e) => {
    if (e.ctrlKey && e.key === 'Enter') {
        translate();
    }
});