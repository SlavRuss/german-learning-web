const API_URL = window.location.origin;
let currentTask = null;
let currentAnswer = null;
let score = 0;
let attempts = 0;
let isLoading = false;

function getAuthHeaders() {
    const token = localStorage.getItem('access_token');
    return {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json'
    };
}

function showLoading() {
    document.getElementById('blitzContent').innerHTML = `
        <div class="blitz-card" style="text-align: center; padding: 3rem;">
            <div class="loading-spinner" style="width: 40px; height: 40px; border-width: 3px;"></div>
            <p style="margin-top: 1rem;">Генерация задания...</p>
        </div>
    `;
}

async function loadTask() {
    if (isLoading) return;
    isLoading = true;
    showLoading();
    
    try {
        const response = await fetch(`${API_URL}/api/blitz/task`, {
            headers: getAuthHeaders()
        });
        
        if (response.status === 401) {
            window.location.href = '/login.html';
            return;
        }
        
        const data = await response.json();
        currentTask = data.task;
        currentAnswer = null;
        
        renderTask(data.ai_generated);
        
    } catch (error) {
        console.error('Error loading task:', error);
        document.getElementById('blitzContent').innerHTML = `
            <div class="blitz-card" style="text-align: center;">
                <p style="color: #e74c3c;">Ошибка загрузки задания</p>
                <button class="btn btn-primary" onclick="loadTask()" style="margin-top: 1rem;">🔄 Повторить</button>
            </div>
        `;
    } finally {
        isLoading = false;
    }
}

function renderTask(aiGenerated = false) {
    if (!currentTask) return;
    
    let taskHtml = `
        <div class="blitz-card">
            <div class="blitz-title">
                <h2>⚡ Быстрый вызов!</h2>
                <p>Правильных ответов: ${score} / ${attempts}</p>
            </div>
            <div class="task-question">${escapeHtml(currentTask.question)}</div>
    `;
    
    if (currentTask.word) {
        taskHtml += `<div class="task-word">${escapeHtml(currentTask.word)}</div>`;
    }
    
    if (currentTask.type === 'multiple_choice' || currentTask.type === 'grammar') {
        taskHtml += `<div class="options">`;
        currentTask.options.forEach((option, idx) => {
            taskHtml += `
                <button class="option-btn" data-answer="${idx}">
                    ${String.fromCharCode(65+idx)}. ${escapeHtml(option)}
                </button>
            `;
        });
        taskHtml += `</div>`;
    } else if (currentTask.type === 'text_input') {
        taskHtml += `
            <input type="text" class="text-input" id="textInputAnswer" placeholder="Введите ответ на русском языке...">
        `;
    }
    
    taskHtml += `
            <div id="resultMessage" class="result-message"></div>
            <button class="btn btn-primary" id="checkBtn">✅ Проверить</button>
        </div>
    `;
    
    document.getElementById('blitzContent').innerHTML = taskHtml;
    
    if (currentTask.type === 'multiple_choice' || currentTask.type === 'grammar') {
        document.querySelectorAll('.option-btn').forEach(btn => {
            btn.addEventListener('click', () => {
                const answer = parseInt(btn.dataset.answer);
                selectAnswer(answer);
            });
        });
    } else if (currentTask.type === 'text_input') {
        const input = document.getElementById('textInputAnswer');
        if (input) {
            input.addEventListener('keypress', (e) => {
                if (e.key === 'Enter') {
                    checkAnswer();
                }
            });
        }
    }
    
    document.getElementById('checkBtn').addEventListener('click', () => checkAnswer());
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

function selectAnswer(idx) {
    currentAnswer = idx;
    document.querySelectorAll('.option-btn').forEach((btn, i) => {
        if (i === idx) {
            btn.classList.add('selected');
        } else {
            btn.classList.remove('selected');
        }
    });
}

async function checkAnswer() {
    const checkBtn = document.getElementById('checkBtn');
    let answerToSend = currentAnswer;
    
    if (currentTask.type === 'text_input') {
        const input = document.getElementById('textInputAnswer');
        if (!input || !input.value.trim()) {
            showResult('Введите ответ!', false);
            return;
        }
        answerToSend = input.value.trim();
    } else {
        if (currentAnswer === null) {
            showResult('Выберите ответ!', false);
            return;
        }
    }
    
    checkBtn.disabled = true;
    checkBtn.innerHTML = '<span class="loading-spinner"></span> Проверка...';
    
    try {
        const response = await fetch(`${API_URL}/api/blitz/check`, {
            method: 'POST',
            headers: getAuthHeaders(),
            body: JSON.stringify({
                task: currentTask,
                answer: answerToSend
            })
        });
        
        const result = await response.json();
        attempts++;
        
        if (result.is_correct) {
            score++;
            showResult(`✅ Правильно! ${result.explanation}`, true);
        } else {
            showResult(`❌ Неправильно!\n\n${result.explanation}\n\nПравильный ответ: ${result.correct_answer}`, false);
        }
        
        checkBtn.style.display = 'none';
        
        const nextHtml = `
            <button class="btn next-btn" id="nextBtn">⚡ Следующее задание</button>
        `;
        document.querySelector('.blitz-card').insertAdjacentHTML('beforeend', nextHtml);
        document.getElementById('nextBtn').addEventListener('click', () => {
            loadTask();
        });
        
    } catch (error) {
        console.error('Check error:', error);
        showResult('Ошибка проверки ответа', false);
        checkBtn.disabled = false;
        checkBtn.innerHTML = '✅ Проверить';
    }
}

function showResult(message, isCorrect) {
    const resultDiv = document.getElementById('resultMessage');
    resultDiv.textContent = message;
    resultDiv.className = `result-message ${isCorrect ? 'result-correct' : 'result-incorrect'}`;
    resultDiv.style.display = 'block';
}

initTheme();

const token = localStorage.getItem('access_token');
if (!token) {
    window.location.href = '/login.html';
} else {
    loadTask();
}