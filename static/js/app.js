// AI Assistant - Main JavaScript

// State Management
const state = {
    authenticated: false,
    username: '',
    currentMode: 'home',
    currentChatMode: 'general',
    messages: {
        general: [],
        interview: [],
        code: [],
        resume: []
    },
    history: [],
    theme: localStorage.getItem('theme') || 'light',
    attachedFile: null
};

// Mode Configuration
const modeConfig = {
    general: { title: 'General Chat', icon: '💬' },
    interview: { title: 'Mock Interview', icon: '🎯' },
    code: { title: 'Code Laboratory', icon: '💻' },
    resume: { title: 'Resume Assistant', icon: '📄' }
};

// DOM Elements
const authModal = document.getElementById('authModal');
const appContainer = document.getElementById('appContainer');
const loginForm = document.getElementById('loginForm');
const registerForm = document.getElementById('registerForm');
const homeView = document.getElementById('homeView');
const chatView = document.getElementById('chatView');
const chatMessages = document.getElementById('chatMessages');
const chatForm = document.getElementById('chatForm');
const chatInput = document.getElementById('chatInput');
const chatTitle = document.getElementById('chatTitle');
const historyList = document.getElementById('historyList');
const fileInput = document.getElementById('fileInput');
const attachBtn = document.getElementById('attachBtn');
const micBtn = document.getElementById('micBtn');
const attachedFileDiv = document.getElementById('attachedFile');
const fileName = document.getElementById('fileName');
const removeFileBtn = document.getElementById('removeFileBtn');
const themeBadge = document.getElementById('themeBadge');

// Initialize App
document.addEventListener('DOMContentLoaded', () => {
    applyTheme();
    // Always show auth modal - no auto-login
    showAuthModal();
    setupEventListeners();
});

// Check Authentication Status (called after login)
async function checkAuth() {
    console.log('Checking authentication status...');
    try {
        const response = await fetch('/api/auth/check');
        const data = await response.json();
        console.log('Auth check response:', data);

        if (data.authenticated) {
            state.authenticated = true;
            state.username = data.username;
            console.log('User authenticated:', data.username);
            showApp();
        } else {
            console.log('User not authenticated, showing login');
            showAuthModal();
        }
    } catch (error) {
        console.error('Auth check failed:', error);
        showAuthModal();
    }
}

// Setup Event Listeners
function setupEventListeners() {
    // Auth Tabs
    document.querySelectorAll('.auth-tab').forEach(tab => {
        tab.addEventListener('click', () => switchAuthTab(tab.dataset.tab));
    });

    // Login Form
    loginForm.addEventListener('submit', handleLogin);

    // Register Form
    registerForm.addEventListener('submit', handleRegister);

    // Navigation Items
    document.querySelectorAll('.nav-item[data-mode]').forEach(item => {
        item.addEventListener('click', () => switchMode(item.dataset.mode));
    });

    // Quick Start Cards
    document.querySelectorAll('.quick-start-card').forEach(card => {
        card.addEventListener('click', () => switchMode(card.dataset.mode));
    });

    // Action Buttons
    document.querySelector('[data-action="new-chat"]')?.addEventListener('click', startNewChat);
    document.querySelector('[data-action="clear-session"]')?.addEventListener('click', clearSession);
    document.querySelector('[data-action="theme-toggle"]')?.addEventListener('click', toggleTheme);
    document.querySelector('[data-action="feedback"]')?.addEventListener('click', showFeedback);

    // File Attachment
    attachBtn?.addEventListener('click', () => fileInput.click());
    fileInput?.addEventListener('change', handleFileSelect);
    removeFileBtn?.addEventListener('click', removeFile);

    // Microphone
    micBtn?.addEventListener('click', handleVoiceInput);

    // Chat Form
    chatForm.addEventListener('submit', handleChatSubmit);
}

// Switch Auth Tab
function switchAuthTab(tab) {
    document.querySelectorAll('.auth-tab').forEach(t => t.classList.remove('active'));
    document.querySelector(`[data-tab="${tab}"]`).classList.add('active');

    if (tab === 'login') {
        loginForm.style.display = 'flex';
        registerForm.style.display = 'none';
    } else {
        loginForm.style.display = 'none';
        registerForm.style.display = 'flex';
    }

    // Clear error messages
    document.getElementById('loginError').classList.remove('show');
    document.getElementById('registerError').classList.remove('show');
}

// Handle Login
async function handleLogin(e) {
    e.preventDefault();

    const username = document.getElementById('loginUsername').value.trim();
    const password = document.getElementById('loginPassword').value;
    const errorEl = document.getElementById('loginError');

    try {
        const response = await fetch('/api/auth/login', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ username, password })
        });

        const data = await response.json();

        if (data.success) {
            state.authenticated = true;
            state.username = username;
            showApp();
        } else {
            errorEl.textContent = data.message;
            errorEl.classList.add('show');
        }
    } catch (error) {
        errorEl.textContent = 'An error occurred. Please try again.';
        errorEl.classList.add('show');
    }
}

// Handle Register
async function handleRegister(e) {
    e.preventDefault();

    const username = document.getElementById('registerUsername').value.trim();
    const password = document.getElementById('registerPassword').value;
    const confirmPassword = document.getElementById('confirmPassword').value;
    const errorEl = document.getElementById('registerError');

    // Validate passwords match
    if (password !== confirmPassword) {
        errorEl.textContent = "Passwords don't match";
        errorEl.classList.add('show');
        return;
    }

    if (password.length < 6) {
        errorEl.textContent = "Password must be at least 6 characters";
        errorEl.classList.add('show');
        return;
    }

    try {
        const response = await fetch('/api/auth/register', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ username, password })
        });

        const data = await response.json();

        if (data.success) {
            // Switch to login tab
            switchAuthTab('login');
            // Show success message
            const loginError = document.getElementById('loginError');
            loginError.textContent = 'Account created! Please sign in.';
            loginError.style.color = '#10b981';
            loginError.classList.add('show');
            // Clear register form
            registerForm.reset();
        } else {
            errorEl.textContent = data.message;
            errorEl.classList.add('show');
        }
    } catch (error) {
        errorEl.textContent = 'An error occurred. Please try again.';
        errorEl.classList.add('show');
    }
}

// Show App
function showApp() {
    authModal.style.display = 'none';
    appContainer.style.display = 'flex';

    // Update user info
    document.getElementById('userName').textContent = state.username;
    document.getElementById('welcomeUsername').textContent = state.username;
    document.getElementById('userAvatar').textContent = state.username[0].toUpperCase();

    // Load history
    loadHistory();

    // Show home view
    switchMode('home');
}

// Show Auth Modal
function showAuthModal() {
    authModal.style.display = 'flex';
    appContainer.style.display = 'none';
}

// Switch Mode
function switchMode(mode) {
    console.log('Switching to mode:', mode);
    state.currentMode = mode;

    // Update navigation
    document.querySelectorAll('.nav-item[data-mode]').forEach(item => {
        item.classList.toggle('active', item.dataset.mode === mode);
    });

    // Ensure dedicated screens are closed when switching views
    if (window.InterviewSystem && window.InterviewSystem.elements && window.InterviewSystem.elements.container) {
        window.InterviewSystem.elements.container.classList.remove('active');
    }
    if (window.ResumeAnalyzer && window.ResumeAnalyzer.elements && window.ResumeAnalyzer.elements.container) {
        window.ResumeAnalyzer.elements.container.classList.remove('active');
    }
    const codeLabContainer = document.getElementById('codeLabContainer');
    if (codeLabContainer) {
        codeLabContainer.classList.remove('active');
    }

    if (mode === 'home') {
        homeView.classList.add('active');
        chatView.classList.remove('active');
    } else if (mode === 'interview') {
        // Open interview system instead of regular chat
        homeView.classList.remove('active');
        chatView.classList.remove('active');
        console.log('Opening Interview System');
        if (window.InterviewSystem) {
            window.InterviewSystem.open();
        } else {
            console.error('InterviewSystem not found');
        }
    } else if (mode === 'resume_analyzer') {
        // Open resume analyzer instead of regular chat
        homeView.classList.remove('active');
        chatView.classList.remove('active');
        console.log('Opening Resume Analyzer');
        if (window.ResumeAnalyzer) {
            window.ResumeAnalyzer.open();
        } else {
            console.error('ResumeAnalyzer not found');
        }
    } else if (mode === 'code') {
        // Open code laboratory
        homeView.classList.remove('active');
        chatView.classList.remove('active');
        console.log('Opening Code Laboratory');
        if (window.CodeLab) {
            window.CodeLab.open();
        } else {
            console.error('CodeLab not found');
        }
    } else {
        homeView.classList.remove('active');
        chatView.classList.add('active');

        state.currentChatMode = mode;
        chatTitle.textContent = modeConfig[mode].title;

        // Load messages for this mode
        loadMessages(mode);
    }
}

// Load Messages
async function loadMessages(mode) {
    try {
        const response = await fetch(`/api/messages/${mode}`);
        const data = await response.json();

        if (data.success) {
            state.messages[mode] = data.messages;
            renderMessages(data.messages);
        }
    } catch (error) {
        console.error('Failed to load messages:', error);
    }
}

// Render Messages
function renderMessages(messages) {
    chatMessages.innerHTML = '';

    if (messages.length === 0) {
        chatMessages.innerHTML = `
            <div style="text-align: center; color: var(--text-tertiary); padding: 40px;">
                Start a conversation by typing a message below
            </div>
        `;
        return;
    }

    messages.forEach(msg => {
        const messageEl = createMessageElement(msg);
        chatMessages.appendChild(messageEl);
    });

    // Scroll to bottom
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// Create Message Element
function createMessageElement(msg) {
    const div = document.createElement('div');
    div.className = `message ${msg.role}`;

    let avatar;
    if (msg.role === 'user') {
        avatar = state.username[0].toUpperCase();
    } else {
        avatar = `<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <rect x="3" y="11" width="18" height="11" rx="2" ry="2"/>
            <path d="M7 11V7a5 5 0 0 1 10 0v4"/>
        </svg>`;
    }

    div.innerHTML = `
        <div class="message-avatar">${avatar}</div>
        <div class="message-content">${escapeHtml(msg.content)}</div>
    `;

    return div;
}

// Handle Chat Submit
async function handleChatSubmit(e) {
    e.preventDefault();

    const message = chatInput.value.trim();
    if (!message) return;

    // Clear input
    chatInput.value = '';

    // Add user message to UI
    const userMsg = { role: 'user', content: message };
    state.messages[state.currentChatMode].push(userMsg);
    chatMessages.appendChild(createMessageElement(userMsg));

    // Show loading indicator
    const loadingEl = document.createElement('div');
    loadingEl.className = 'message assistant';
    loadingEl.innerHTML = `
        <div class="message-avatar">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <rect x="3" y="11" width="18" height="11" rx="2" ry="2"/>
                <path d="M7 11V7a5 5 0 0 1 10 0v4"/>
            </svg>
        </div>
        <div class="message-content">
            <div class="loading"></div>
        </div>
    `;
    chatMessages.appendChild(loadingEl);
    chatMessages.scrollTop = chatMessages.scrollHeight;

    try {
        let response;

        // Check if file is attached
        if (state.attachedFile) {
            // Send as FormData
            const formData = new FormData();
            formData.append('message', message);
            formData.append('mode', state.currentChatMode);
            formData.append('file', state.attachedFile);

            response = await fetch('/api/chat', {
                method: 'POST',
                body: formData
            });

            // Clear attached file
            removeFile();
        } else {
            // Send as JSON
            response = await fetch('/api/chat', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    message: message,
                    mode: state.currentChatMode
                })
            });
        }

        const data = await response.json();

        // Remove loading indicator
        loadingEl.remove();

        if (data.success) {
            // Add assistant message
            const assistantMsg = { role: 'assistant', content: data.response };
            state.messages[state.currentChatMode].push(assistantMsg);
            chatMessages.appendChild(createMessageElement(assistantMsg));

            // Update history
            loadHistory();
        } else {
            // Show error
            const errorMsg = { role: 'assistant', content: 'Sorry, an error occurred. Please try again.' };
            chatMessages.appendChild(createMessageElement(errorMsg));
        }
    } catch (error) {
        loadingEl.remove();
        const errorMsg = { role: 'assistant', content: 'Sorry, an error occurred. Please try again.' };
        chatMessages.appendChild(createMessageElement(errorMsg));
    }

    // Scroll to bottom
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// Load History
async function loadHistory() {
    try {
        const response = await fetch('/api/history');
        const data = await response.json();

        if (data.success && data.history.length > 0) {
            state.history = data.history;
            renderHistory(data.history);
        }
    } catch (error) {
        console.error('Failed to load history:', error);
    }
}

// Render History
function renderHistory(history) {
    historyList.innerHTML = '';

    if (history.length === 0) {
        historyList.innerHTML = '<div class="history-item empty">No history yet</div>';
        return;
    }

    history.forEach(item => {
        const div = document.createElement('div');
        div.className = 'history-item';
        div.textContent = item;
        historyList.appendChild(div);
    });
}

// Start New Chat
function startNewChat() {
    switchMode('general');
}

// Clear Session
async function clearSession() {
    if (!confirm('Are you sure you want to clear the current session?')) {
        return;
    }

    try {
        const response = await fetch(`/api/clear/${state.currentChatMode}`, {
            method: 'POST'
        });

        const data = await response.json();

        if (data.success) {
            state.messages[state.currentChatMode] = [];
            renderMessages([]);
        }
    } catch (error) {
        console.error('Failed to clear session:', error);
    }
}

// Utility: Escape HTML
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// Theme Toggle
function toggleTheme() {
    state.theme = state.theme === 'light' ? 'dark' : 'light';
    localStorage.setItem('theme', state.theme);
    applyTheme();
}

function applyTheme() {
    if (state.theme === 'dark') {
        document.body.classList.add('dark-theme');
        if (themeBadge) themeBadge.textContent = 'Dark';
    } else {
        document.body.classList.remove('dark-theme');
        if (themeBadge) themeBadge.textContent = 'Light';
    }

    // Update Monaco Editor theme if Code Lab is initialized
    if (window.CodeLab && window.CodeLab.updateTheme) {
        window.CodeLab.updateTheme();
    }
}

// File Attachment
function handleFileSelect(e) {
    const file = e.target.files[0];
    if (!file) return;

    state.attachedFile = file;
    fileName.textContent = file.name;
    attachedFileDiv.style.display = 'flex';
}

function removeFile() {
    state.attachedFile = null;
    fileInput.value = '';
    attachedFileDiv.style.display = 'none';
}

// Voice Input
async function handleVoiceInput() {
    if (!('webkitSpeechRecognition' in window) && !('SpeechRecognition' in window)) {
        alert('Speech recognition is not supported in your browser. Please use Chrome or Edge.');
        return;
    }

    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    const recognition = new SpeechRecognition();

    recognition.lang = 'en-US';
    recognition.interimResults = false;
    recognition.maxAlternatives = 1;

    recognition.onstart = () => {
        micBtn.style.color = '#ef4444';
        micBtn.title = 'Listening...';
    };

    recognition.onresult = (event) => {
        const transcript = event.results[0][0].transcript;
        chatInput.value = transcript;
        chatInput.focus();
    };

    recognition.onerror = (event) => {
        console.error('Speech recognition error:', event.error);
        alert('Voice recognition failed. Please try again.');
    };

    recognition.onend = () => {
        micBtn.style.color = '';
        micBtn.title = 'Voice input';
    };

    recognition.start();
}

// Feedback
function showFeedback() {
    const feedback = prompt('We\'d love to hear your feedback! Please share your thoughts:');
    if (feedback && feedback.trim()) {
        alert('Thank you for your feedback! We appreciate your input.');
        console.log('User feedback:', feedback);
        // In a real app, you would send this to your backend
    }
}
