// Form validation and interaction
document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('studyForm');
    if (form) {
        form.addEventListener('submit', function(e) {
            const subject = document.getElementById('subject').value;
            const hours = document.getElementById('hours').value;
            const goal = document.getElementById('goal').value;
            
            if (!subject || !hours || !goal) {
                e.preventDefault();
                showAlert('Please fill in all fields', 'danger');
            } else if (hours <= 0 || hours > 168) {
                e.preventDefault();
                showAlert('Please enter valid study hours (1-168)', 'danger');
            }
        });
    }
    
    // Interactive quiz functionality
    initializeQuiz();
    
    // Smooth scrolling
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            document.querySelector(this.getAttribute('href')).scrollIntoView({
                behavior: 'smooth'
            });
        });
    });
    
    // Tooltips
    initializeTooltips();
});

function initializeQuiz() {
    const quizContainer = document.getElementById('quizContainer');
    if (quizContainer) {
        const questions = quizContainer.querySelectorAll('.quiz-question');
        questions.forEach((question, index) => {
            const options = question.querySelectorAll('input[type="radio"]');
            options.forEach(option => {
                option.addEventListener('change', function() {
                    checkQuizAnswer(index, this.value);
                });
            });
        });
    }
}

function checkQuizAnswer(questionIndex, selectedAnswer) {
    // This would be expanded with actual answer checking
    console.log(`Question ${questionIndex + 1}: Selected ${selectedAnswer}`);
    showAlert('Answer recorded! Keep going!', 'success');
}

function showAlert(message, type) {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type}`;
    alertDiv.textContent = message;
    alertDiv.style.position = 'fixed';
    alertDiv.style.top = '20px';
    alertDiv.style.right = '20px';
    alertDiv.style.zIndex = '1000';
    
    document.body.appendChild(alertDiv);
    
    setTimeout(() => {
        alertDiv.remove();
    }, 3000);
}

function initializeTooltips() {
    const tooltips = document.querySelectorAll('[data-tooltip]');
    tooltips.forEach(element => {
        element.addEventListener('mouseenter', showTooltip);
        element.addEventListener('mouseleave', hideTooltip);
    });
}

function showTooltip(e) {
    const tooltip = document.createElement('div');
    tooltip.className = 'tooltip';
    tooltip.textContent = e.target.dataset.tooltip;
    tooltip.style.position = 'absolute';
    tooltip.style.backgroundColor = '#333';
    tooltip.style.color = '#fff';
    tooltip.style.padding = '5px 10px';
    tooltip.style.borderRadius = '4px';
    tooltip.style.fontSize = '14px';
    tooltip.style.zIndex = '1000';
    
    const rect = e.target.getBoundingClientRect();
    tooltip.style.top = rect.top - 30 + 'px';
    tooltip.style.left = rect.left + 'px';
    
    document.body.appendChild(tooltip);
    e.target._tooltip = tooltip;
}

function hideTooltip(e) {
    if (e.target._tooltip) {
        e.target._tooltip.remove();
        e.target._tooltip = null;
    }
}

// Study timer functionality
class StudyTimer {
    constructor() {
        this.time = 0;
        this.interval = null;
        this.isRunning = false;
    }
    
    start() {
        if (!this.isRunning) {
            this.isRunning = true;
            this.interval = setInterval(() => {
                this.time++;
                this.updateDisplay();
            }, 1000);
        }
    }
    
    pause() {
        if (this.isRunning) {
            clearInterval(this.interval);
            this.isRunning = false;
        }
    }
    
    reset() {
        this.pause();
        this.time = 0;
        this.updateDisplay();
    }
    
    updateDisplay() {
        const hours = Math.floor(this.time / 3600);
        const minutes = Math.floor((this.time % 3600) / 60);
        const seconds = this.time % 60;
        
        const display = document.getElementById('timerDisplay');
        if (display) {
            display.textContent = `${hours.toString().padStart(2, '0')}:${minutes.toString().padStart(2, '0')}:${seconds.toString().padStart(2, '0')}`;
        }
    }
}

// Initialize timer if on study page
if (document.getElementById('timerDisplay')) {
    const timer = new StudyTimer();
    
    document.getElementById('startTimer')?.addEventListener('click', () => timer.start());
    document.getElementById('pauseTimer')?.addEventListener('click', () => timer.pause());
    document.getElementById('resetTimer')?.addEventListener('click', () => timer.reset());
}

// Progress tracking
function updateProgress(completed, total) {
    const progressBar = document.getElementById('progressBar');
    if (progressBar) {
        const percentage = (completed / total) * 100;
        progressBar.style.width = percentage + '%';
        progressBar.setAttribute('aria-valuenow', percentage);
        progressBar.textContent = Math.round(percentage) + '%';
    }
}

// Save preferences to localStorage
function savePreferences(subject, hours) {
    const preferences = {
        subject: subject,
        hours: hours,
        lastVisit: new Date().toISOString()
    };
    
    localStorage.setItem('studyPreferences', JSON.stringify(preferences));
}

// Load preferences from localStorage
function loadPreferences() {
    const saved = localStorage.getItem('studyPreferences');
    if (saved) {
        const preferences = JSON.parse(saved);
        
        const subjectSelect = document.getElementById('subject');
        const hoursInput = document.getElementById('hours');
        
        if (subjectSelect && hoursInput) {
            subjectSelect.value = preferences.subject || '';
            hoursInput.value = preferences.hours || '';
        }
    }
}

// Call loadPreferences on page load
document.addEventListener('DOMContentLoaded', loadPreferences);

// Keyboard shortcuts
document.addEventListener('keydown', function(e) {
    // Ctrl+S to save current study plan
    if (e.ctrlKey && e.key === 's') {
        e.preventDefault();
        const downloadBtn = document.querySelector('.download-section a');
        if (downloadBtn) {
            downloadBtn.click();
        }
    }
    
    // Escape to close modals
    if (e.key === 'Escape') {
        const modals = document.querySelectorAll('.modal.show');
        modals.forEach(modal => {
            modal.classList.remove('show');
        });
    }
});

// Print functionality
function printStudyPlan() {
    window.print();
}

// Share functionality
async function shareStudyPlan() {
    if (navigator.share) {
        try {
            await navigator.share({
                title: 'AI Study Pal - My Study Plan',
                text: 'Check out my personalized study plan!',
                url: window.location.href
            });
        } catch (error) {
            console.log('Sharing failed:', error);
        }
    } else {
        // Fallback - copy to clipboard
        const url = window.location.href;
        await navigator.clipboard.writeText(url);
        showAlert('Link copied to clipboard!', 'success');
    }
}