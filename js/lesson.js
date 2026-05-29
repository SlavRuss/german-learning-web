const API_URL = window.location.origin;
let currentLesson = null;
let currentTaskIndex = 0;
let currentAnswer = null;
let timerInterval = null;
let correctAnswersCount = 0;
let isWaitingForNext = false;
let currentLevel = 'A1';
let currentDay = 1;
let loadingInterval = null;

let matchingSelectedImageIndex = null;
let matchingUserPairs = [];

function getAuthHeaders() {
    const token = localStorage.getItem('access_token');
    return {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json'
    };
}

function formatText(text) {
    if (!text) return '';
    let formatted = text.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
    formatted = formatted.replace(/\*(.*?)\*/g, '<em>$1</em>');
    formatted = formatted.replace(/__(.*?)__/g, '<strong>$1</strong>');
    formatted = formatted.replace(/_(.*?)_/g, '<em>$1</em>');
    formatted = formatted.replace(/`(.*?)`/g, '<code>$1</code>');
    formatted = formatted.replace(/\n/g, '<br>');
    return formatted;
}

function showLoadingScreen(message = 'Загрузка урока') {
    let progress = 0;
    
    const startDay = localStorage.getItem('start_day');
    const startLevel = localStorage.getItem('start_level');
    const displayDay = startDay || currentDay;
    const displayLevel = startLevel || currentLevel;
    
    const loadingHtml = `
        <div class="lesson-card loading-screen">
            <div class="spinner"></div>
            <div class="loading-text">${message}</div>
            <div class="loading-subtext">Подготовка материалов для уровня ${displayLevel}, день ${displayDay}...</div>
            <div class="loading-progress">
                <div class="loading-progress-fill" id="loadingProgressFill"></div>
            </div>
        </div>
    `;
    document.getElementById('lessonContent').innerHTML = loadingHtml;
    
    loadingInterval = setInterval(() => {
        progress += Math.random() * 15;
        if (progress >= 100) {
            progress = 100;
            clearInterval(loadingInterval);
        }
        const fill = document.getElementById('loadingProgressFill');
        if (fill) fill.style.width = progress + '%';
    }, 200);
}

async function loadLesson() {
    showLoadingScreen();
    
    try {
        let startDay = localStorage.getItem('start_day');
        let startLevel = localStorage.getItem('start_level');
        
        if (startDay && startDay !== 'null' && !isNaN(parseInt(startDay))) {
            currentDay = parseInt(startDay);
        } else {
            const profileResponse = await fetch(`${API_URL}/api/auth/me`, {
                headers: getAuthHeaders()
            });
            if (profileResponse.ok) {
                const user = await profileResponse.json();
                currentDay = user.current_day;
                currentLevel = user.current_level;
            } else {
                currentDay = 1;
                currentLevel = 'A1';
            }
        }
        
        if (startLevel && startLevel !== 'null') {
            currentLevel = startLevel;
        }
        
        document.getElementById('levelBadge').textContent = currentLevel;
        document.getElementById('dayBadge').textContent = `День ${currentDay}`;
        
        const url = `${API_URL}/api/lessons/${currentLevel}/${currentDay}`;
        
        const response = await fetch(url, {
            headers: getAuthHeaders()
        });
        
        if (response.status === 401) {
            window.location.href = '/login.html';
            return;
        }
        
        if (response.status === 404) {
            showLoadingScreen('Генерация урока через искусственный интеллект');
            
            const generateResponse = await fetch(`${API_URL}/api/ai/generate-lesson?level=${currentLevel}&day=${currentDay}`, {
                method: 'POST',
                headers: getAuthHeaders()
            });
            
            if (!generateResponse.ok) {
                throw new Error('Не удалось сгенерировать урок');
            }
            
            localStorage.removeItem('start_day');
            localStorage.removeItem('start_level');
            window.location.reload();
            return;
        }
        
        if (!response.ok) {
            throw new Error('Урок не найден');
        }
        
        const data = await response.json();
        currentLesson = data.lesson;
        
        document.getElementById('levelBadge').textContent = currentLesson.level;
        document.getElementById('dayBadge').textContent = `День ${currentLesson.day}`;
        
        currentTaskIndex = 0;
        isWaitingForNext = false;
        correctAnswersCount = 0;
        
        if (loadingInterval) clearInterval(loadingInterval);
        
        setTimeout(() => {
            renderTask();
        }, 500);
        
    } catch (error) {
        console.error('Ошибка загрузки урока:', error);
        if (loadingInterval) clearInterval(loadingInterval);
        showNoLessonMessage();
    }
}

function showNoLessonMessage() {
    document.getElementById('lessonContent').innerHTML = `
        <div class="lesson-card">
            <div style="text-align: center; padding: 1.5rem;">
                <div style="font-size: 3rem; margin-bottom: 1rem;">📚</div>
                <h3 style="color: #2c3e50; margin-bottom: 0.5rem;">Урок не найден</h3>
                <p style="color: #7f8c8d; margin-bottom: 1rem;">Урок для уровня ${currentLevel} день ${currentDay} не найден</p>
                <button onclick="backToProfile()" class="btn btn-primary" style="display: inline-block;">В профиль</button>
            </div>
        </div>
    `;
}

function stopTimer() {
    if (timerInterval) {
        clearInterval(timerInterval);
        timerInterval = null;
    }
}

function startTimer(seconds, onComplete) {
    stopTimer();
    let timeLeft = seconds;
    const timerFill = document.getElementById('timerFill');
    const timerText = document.getElementById('timerText');
    
    if (timerFill) timerFill.style.width = '100%';
    if (timerText) timerText.textContent = `Следующее задание через ${timeLeft} сек`;
    
    timerInterval = setInterval(() => {
        timeLeft--;
        const percent = (timeLeft / seconds) * 100;
        if (timerFill) timerFill.style.width = `${percent}%`;
        if (timerText) timerText.textContent = `Следующее задание через ${timeLeft} сек`;
        
        if (timeLeft <= 0) {
            stopTimer();
            if (timerText) timerText.textContent = 'Переход...';
            if (onComplete) onComplete();
        }
    }, 1000);
}

function getTaskTypeName(type) {
    const names = {
        'multiple_choice': 'Выбор ответа',
        'grammar': 'Грамматика',
        'text_input': 'Ввод ответа',
        'image_choice': 'Выбор изображения',
        'image_matching': 'Сопоставление'
    };
    return names[type] || 'Задание';
}

function renderTask() {
    if (isWaitingForNext) return;
    
    if (!currentLesson || currentTaskIndex >= currentLesson.tasks.length) {
        renderCompletion();
        return;
    }
    
    const task = currentLesson.tasks[currentTaskIndex];
    currentAnswer = null;
    matchingSelectedImageIndex = null;
    matchingUserPairs = [];
    
    let taskHtml = `
        <div class="lesson-card">
            <div class="task-header">
                <span class="task-counter">Задание ${currentTaskIndex + 1} / ${currentLesson.tasks.length}</span>
                <span class="task-type">${getTaskTypeName(task.type)}</span>
            </div>
            <div class="task-question">${formatText(task.question)}</div>
    `;
    
    if (task.word) {
        taskHtml += `<div class="task-word">${formatText(task.word)}</div>`;
    }
    
    if (task.type === 'multiple_choice' || task.type === 'grammar') {
        taskHtml += `<div class="options">`;
        task.options.forEach((option, idx) => {
            taskHtml += `
                <button class="option-btn" data-answer="${idx}">
                    ${String.fromCharCode(65+idx)}. ${formatText(option)}
                </button>
            `;
        });
        taskHtml += `</div>`;
    } else if (task.type === 'text_input') {
        taskHtml += `
            <input type="text" class="text-input" id="textInputAnswer" placeholder="Введите ответ на русском языке...">
        `;
    } else if (task.type === 'image_choice') {
        taskHtml += `<div class="image-choice-container">`;
        task.options.forEach((emoji, idx) => {
            let description = task.options_text ? task.options_text[idx] : '';
            taskHtml += `
                <div class="image-choice-option" data-answer="${idx}">
                    <span class="image-choice-emoji">${emoji}</span>
                    <span class="image-choice-description">${description}</span>
                </div>
            `;
        });
        taskHtml += `</div>`;
    } else if (task.type === 'image_matching') {
        taskHtml += `
            <div class="matching-container">
                <div class="matching-images">
                    <div class="matching-images-title">Изображения:</div>
        `;
        task.images.forEach((image, idx) => {
            taskHtml += `
                <div class="matching-image-card" data-image-index="${idx}">
                    <span class="matching-image-emoji">${image.emoji}</span>
                    <span class="matching-image-desc">${image.description}</span>
                </div>
            `;
        });
        taskHtml += `
                </div>
                <div class="matching-words">
                    <div class="matching-words-title">Слова:</div>
        `;
        task.words.forEach((word) => {
            taskHtml += `
                <div class="matching-word-card" data-word="${word}">
                    ${word}
                </div>
            `;
        });
        taskHtml += `
                </div>
            </div>
            <div class="matching-pairs-list" id="matchingPairsList">
                <strong>Ваши пары:</strong>
            </div>
        `;
    }
    
    taskHtml += `
            <div id="resultMessage" class="result-message"></div>
            <div class="next-button-container" id="nextButtonContainer"></div>
            <div class="timer-container">
                <div class="timer-text" id="timerText"></div>
                <div class="timer-bar">
                    <div class="timer-fill" id="timerFill" style="width: 0%"></div>
                </div>
            </div>
            <div class="nav-buttons">
                <button class="btn btn-secondary" id="exitBtn">↩️ Выйти</button>
                <button class="btn btn-primary" id="checkBtn">✅ Проверить</button>
            </div>
        </div>
    `;
    
    document.getElementById('lessonContent').innerHTML = taskHtml;
    
    if (task.type === 'multiple_choice' || task.type === 'grammar') {
        document.querySelectorAll('.option-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                e.preventDefault();
                e.stopPropagation();
                const answer = parseInt(btn.dataset.answer);
                selectAnswer(answer);
            });
        });
    } else if (task.type === 'text_input') {
        const input = document.getElementById('textInputAnswer');
        if (input) {
            input.addEventListener('keypress', (e) => {
                if (e.key === 'Enter') {
                    e.preventDefault();
                    checkCurrentAnswer();
                }
            });
        }
    } else if (task.type === 'image_choice') {
        document.querySelectorAll('.image-choice-option').forEach(opt => {
            opt.addEventListener('click', () => {
                document.querySelectorAll('.image-choice-option').forEach(o => o.classList.remove('selected'));
                const answer = parseInt(opt.dataset.answer);
                selectAnswer(answer);
                opt.classList.add('selected');
            });
        });
    } else if (task.type === 'image_matching') {
        let selectedImageIndex = null;
        
        document.querySelectorAll('.matching-image-card').forEach(card => {
            card.addEventListener('click', () => {
                document.querySelectorAll('.matching-image-card').forEach(c => c.classList.remove('selected'));
                card.classList.add('selected');
                selectedImageIndex = parseInt(card.dataset.imageIndex);
            });
        });
        
        document.querySelectorAll('.matching-word-card').forEach(card => {
            card.addEventListener('click', () => {
                if (selectedImageIndex !== null) {
                    const word = card.dataset.word;
                    const existingPair = matchingUserPairs.find(p => p.image_index === selectedImageIndex);
                    if (existingPair) {
                        matchingUserPairs = matchingUserPairs.filter(p => p.image_index !== selectedImageIndex);
                    }
                    matchingUserPairs.push({ image_index: selectedImageIndex, word: word });
                    
                    const pairsList = document.getElementById('matchingPairsList');
                    if (pairsList) {
                        let pairsHtml = '<strong>Ваши пары:</strong><br>';
                        matchingUserPairs.forEach(pair => {
                            const image = task.images[pair.image_index];
                            pairsHtml += `<span class="matching-pair">${image.emoji} → ${pair.word}</span> `;
                        });
                        pairsList.innerHTML = pairsHtml;
                    }
                    
                    document.querySelectorAll('.matching-image-card').forEach(c => c.classList.remove('selected'));
                    selectedImageIndex = null;
                }
            });
        });
    }
    
    const exitBtn = document.getElementById('exitBtn');
    const checkBtn = document.getElementById('checkBtn');
    
    if (exitBtn) {
        exitBtn.addEventListener('click', (e) => {
            e.preventDefault();
            backToProfile();
        });
    }
    
    if (checkBtn) {
        checkBtn.addEventListener('click', (e) => {
            e.preventDefault();
            checkCurrentAnswer();
        });
    }
}

function selectAnswer(index) {
    currentAnswer = index;
    if (currentLesson.tasks[currentTaskIndex].type !== 'image_choice') {
        document.querySelectorAll('.option-btn').forEach((btn, i) => {
            if (i === index) {
                btn.classList.add('selected');
            } else {
                btn.classList.remove('selected');
            }
        });
    }
}

async function checkCurrentAnswer() {
    const task = currentLesson.tasks[currentTaskIndex];
    const checkBtn = document.getElementById('checkBtn');
    
    let answerToSend = currentAnswer;
    
    if (task.type === 'text_input') {
        const input = document.getElementById('textInputAnswer');
        if (!input || !input.value.trim()) {
            showResultMessage('Введите ответ!', false);
            return;
        }
        answerToSend = input.value.trim();
    } else if (task.type === 'multiple_choice' || task.type === 'grammar') {
        if (currentAnswer === null) {
            showResultMessage('Выберите ответ!', false);
            return;
        }
    } else if (task.type === 'image_choice') {
        if (currentAnswer === null) {
            showResultMessage('Выберите изображение!', false);
            return;
        }
        answerToSend = currentAnswer;
    } else if (task.type === 'image_matching') {
        if (matchingUserPairs.length !== task.images.length) {
            showResultMessage(`Сопоставьте все ${task.images.length} пары!`, false);
            return;
        }
        answerToSend = matchingUserPairs;
    }
    
    if (checkBtn) {
        checkBtn.disabled = true;
        checkBtn.textContent = 'Проверка...';
    }
    
    try {
        const response = await fetch(`${API_URL}/api/lessons/check-answer`, {
            method: 'POST',
            headers: getAuthHeaders(),
            body: JSON.stringify({
                task_id: task.id,
                answer: answerToSend
            })
        });
        
        const result = await response.json();
        
        if (result.is_correct) {
            correctAnswersCount++;
            showResultMessage(formatText(`✅ Правильно! ${result.explanation}`), true);
            isWaitingForNext = true;
            
            if (checkBtn) checkBtn.style.display = 'none';
            
            const nextButtonHtml = `
                <button class="next-btn btn-success" id="nextTaskBtn">➡️ Следующее задание</button>
            `;
            document.getElementById('nextButtonContainer').innerHTML = nextButtonHtml;
            
            const nextTaskBtn = document.getElementById('nextTaskBtn');
            if (nextTaskBtn) {
                nextTaskBtn.addEventListener('click', (e) => {
                    e.preventDefault();
                    goToNextTask();
                });
            }
            
            startTimer(5, () => {
                goToNextTask();
            });
            
        } else {
            let correctAnswer = result.correct_answer;
            if (task.type === 'image_matching' && result.correct_answer) {
                correctAnswer = result.correct_answer;
            }
            showResultMessage(formatText(`❌ Неправильно!\n\n${result.explanation}\n\nПравильный ответ: ${correctAnswer}`), false);
            if (checkBtn) {
                checkBtn.disabled = false;
                checkBtn.textContent = '✅ Проверить';
            }
        }
        
    } catch (error) {
        console.error('Ошибка проверки ответа:', error);
        showResultMessage('Ошибка проверки ответа', false);
        if (checkBtn) {
            checkBtn.disabled = false;
            checkBtn.textContent = '✅ Проверить';
        }
    }
}

function goToNextTask() {
    stopTimer();
    isWaitingForNext = false;
    currentTaskIndex++;
    renderTask();
}

function showResultMessage(message, isCorrect) {
    const resultDiv = document.getElementById('resultMessage');
    if (resultDiv) {
        resultDiv.innerHTML = message;
        resultDiv.className = `result-message ${isCorrect ? 'result-correct' : 'result-incorrect'}`;
        resultDiv.style.display = 'block';
    }
}

function renderCompletion() {
    stopTimer();
    
    const percent = Math.round((correctAnswersCount / currentLesson.tasks.length) * 100);
    
    document.getElementById('lessonContent').innerHTML = `
        <div class="lesson-card completion-card">
            <div class="completion-icon">🎉</div>
            <h3 style="color: #2c3e50; margin-bottom: 0.5rem;">Урок завершён!</h3>
            <p style="color: #7f8c8d; margin-bottom: 1rem;">${correctAnswersCount} из ${currentLesson.tasks.length}</p>
            <div style="margin: 1.5rem 0;">
                <div style="background: #ecf0f1; border-radius: 12px; height: 30px; overflow: hidden;">
                    <div style="background: #27ae60; width: ${percent}%; height: 100%; display: flex; align-items: center; justify-content: center; color: white; font-size: 0.85rem;">
                        ${percent}%
                    </div>
                </div>
            </div>
            <button class="btn btn-primary" id="continueBtn" style="padding: 0.8rem 1.5rem; width: auto;">Продолжить →</button>
        </div>
    `;
    
    const continueBtn = document.getElementById('continueBtn');
    if (continueBtn) {
        continueBtn.addEventListener('click', (e) => {
            e.preventDefault();
            continueToNextDay();
        });
    }
}

async function continueToNextDay() {
    const continueBtn = document.getElementById('continueBtn');
    if (continueBtn) {
        continueBtn.textContent = 'Загрузка...';
        continueBtn.disabled = true;
    }
    
    try {
        const response = await fetch(`${API_URL}/api/lessons/complete-day`, {
            method: 'POST',
            headers: getAuthHeaders()
        });
        
        const result = await response.json();
        
        const nextDay = currentDay + 1;
        
        showTransitionToNextLesson(nextDay, result.message);
        
    } catch (error) {
        console.error('Ошибка завершения дня:', error);
        alert('Ошибка завершения дня');
        window.location.href = '/profile.html';
    }
}

function showTransitionToNextLesson(nextDay, message) {
    let progress = 0;
    
    const transitionHtml = `
        <div class="lesson-card loading-screen">
            <div class="spinner" style="border-top-color: #27ae60;"></div>
            <div class="loading-text">✨ ${message}</div>
            <div class="loading-subtext">Подготовка дня ${nextDay}...</div>
            <div class="loading-progress">
                <div class="loading-progress-fill" id="transitionProgressFill" style="background: #27ae60;"></div>
            </div>
        </div>
    `;
    
    document.getElementById('lessonContent').innerHTML = transitionHtml;
    
    const transitionInterval = setInterval(() => {
        progress += Math.random() * 15;
        if (progress >= 100) {
            progress = 100;
            clearInterval(transitionInterval);
            
            setTimeout(() => {
                localStorage.setItem('start_day', nextDay);
                localStorage.setItem('start_level', currentLevel);
                window.location.reload();
            }, 500);
        }
        const fill = document.getElementById('transitionProgressFill');
        if (fill) fill.style.width = progress + '%';
    }, 150);
}

function backToProfile() {
    stopTimer();
    if (loadingInterval) clearInterval(loadingInterval);
    
    localStorage.removeItem('start_day');
    localStorage.removeItem('start_level');
    
    window.location.href = '/profile.html';
}

initTheme();

const token = localStorage.getItem('access_token');
if (!token) {
    window.location.href = '/login.html';
} else {
    loadLesson();
}