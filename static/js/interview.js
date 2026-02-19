// Interview System - Main JavaScript
// Handles role selection, camera, fullscreen, voice interaction, and session management

const InterviewSystem = {
    // State
    state: {
        selectedRole: null,
        resumeFile: null,
        sessionId: null,
        questionNumber: 0,
        totalQuestions: 12,
        isActive: false,
        mediaStream: null,
        recognition: null,
        synthesis: window.speechSynthesis,
        currentQuestion: null,
        answers: [],
        tabSwitchCount: 0
    },

    // DOM Elements
    elements: {
        container: null,
        roleSelectionScreen: null,
        sessionScreen: null,
        feedbackScreen: null,
        startBtn: null,
        endBtn: null,
        roleCards: null,
        resumeInput: null,
        resumeUploadBox: null,
        uploadText: null,
        userVideo: null,
        aiAvatar: null,
        aiAvatarContainer: null,
        aiStatus: null,
        userStatus: null,
        questionCounter: null,
        transcriptionContent: null,
        feedbackScore: null,
        strengthsList: null,
        improvementsList: null,
        detailedAnalysis: null,
        warningModal: null,
        warningMessage: null,
        warningOkBtn: null,
        retakeBtn: null,
        exitBtn: null,
        controls: null,
        nextBtn: null
    },

    // Initialize
    init() {
        this.cacheElements();
        this.setupEventListeners();
        this.setupSpeechRecognition();
    },

    // Cache DOM elements
    cacheElements() {
        const e = this.elements;
        e.container = document.getElementById('interviewContainer');
        e.roleSelectionScreen = document.getElementById('roleSelectionScreen');
        e.sessionScreen = document.getElementById('interviewSessionScreen');
        e.feedbackScreen = document.getElementById('feedbackScreen');
        e.startBtn = document.getElementById('startInterviewBtn');
        e.endBtn = document.getElementById('endInterviewBtn');
        e.roleCards = document.querySelectorAll('.role-card');
        e.resumeInput = document.getElementById('interviewResumeInput');
        e.resumeUploadBox = document.getElementById('resumeUploadBox');
        e.uploadText = document.getElementById('uploadText');
        e.userVideo = document.getElementById('userVideo');
        e.aiAvatar = document.getElementById('aiAvatar');
        e.aiAvatarContainer = document.getElementById('aiAvatarContainer');
        e.aiStatus = document.getElementById('aiStatus');
        e.userStatus = document.getElementById('userStatus');
        e.questionCounter = document.getElementById('questionCounter');
        e.transcriptionContent = document.getElementById('transcriptionContent');
        e.feedbackScore = document.getElementById('feedbackScore');
        e.strengthsList = document.getElementById('strengthsList');
        e.improvementsList = document.getElementById('improvementsList');
        e.detailedAnalysis = document.getElementById('detailedAnalysis');
        e.warningModal = document.getElementById('warningModal');
        e.warningMessage = document.getElementById('warningMessage');
        e.warningOkBtn = document.getElementById('warningOkBtn');
        e.retakeBtn = document.getElementById('retakeInterviewBtn');
        e.exitBtn = document.getElementById('exitInterviewBtn');
        e.controls = document.getElementById('interviewControls');
        e.nextBtn = document.getElementById('nextQuestionBtn');
    },

    // Setup event listeners
    setupEventListeners() {
        // Role input
        const roleInput = document.getElementById('roleInput');
        const suggestionChips = document.querySelectorAll('.suggestion-chip');

        // Enable start button when role is entered
        roleInput?.addEventListener('input', (e) => {
            const role = e.target.value.trim();
            this.state.selectedRole = role;
            this.elements.startBtn.disabled = role.length < 2;
        });

        // Suggestion chips
        suggestionChips.forEach(chip => {
            chip.addEventListener('click', () => {
                const role = chip.dataset.role;
                roleInput.value = role;
                this.state.selectedRole = role;
                this.elements.startBtn.disabled = false;
            });
        });

        // Resume upload
        this.elements.resumeUploadBox.addEventListener('click', () => {
            this.elements.resumeInput.click();
        });
        this.elements.resumeInput.addEventListener('change', (e) => this.handleResumeUpload(e));

        // Start interview
        this.elements.startBtn.addEventListener('click', () => this.startInterview());

        // Next question (skip current)
        this.elements.nextBtn.addEventListener('click', () => this.skipQuestion());

        // End interview
        this.elements.endBtn.addEventListener('click', () => this.endInterview('manual'));

        // Feedback actions
        this.elements.retakeBtn.addEventListener('click', () => this.retakeInterview());
        this.elements.exitBtn.addEventListener('click', () => this.exitInterview());

        // Warning modal
        this.elements.warningOkBtn.addEventListener('click', () => this.closeWarning());

        // Tab visibility detection
        document.addEventListener('visibilitychange', () => this.handleVisibilityChange());

        // Fullscreen change
        document.addEventListener('fullscreenchange', () => this.handleFullscreenChange());
    },

    // Setup speech recognition
    setupSpeechRecognition() {
        if (!('webkitSpeechRecognition' in window) && !('SpeechRecognition' in window)) {
            console.warn('Speech recognition not supported');
            return;
        }

        const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
        this.state.recognition = new SpeechRecognition();
        this.state.recognition.continuous = false;
        this.state.recognition.interimResults = false;
        this.state.recognition.lang = 'en-US';

        this.state.recognition.onresult = (event) => {
            const transcript = event.results[0][0].transcript;
            this.handleUserAnswer(transcript);
        };

        this.state.recognition.onerror = (event) => {
            console.error('Speech recognition error:', event.error);
            this.elements.aiStatus.textContent = 'Please try again...';
            setTimeout(() => this.startListening(), 2000);
        };

        this.state.recognition.onend = () => {
            if (this.state.isActive && this.state.questionNumber < this.state.totalQuestions) {
                // Restart listening if interview is still active
                setTimeout(() => this.startListening(), 500);
            }
        };
    },

    // Select role
    selectRole(card) {
        // Remove previous selection
        this.elements.roleCards.forEach(c => c.classList.remove('selected'));

        // Select new role
        card.classList.add('selected');
        this.state.selectedRole = card.dataset.role;

        // Enable start button
        this.elements.startBtn.disabled = false;
    },

    // Handle resume upload
    handleResumeUpload(e) {
        const file = e.target.files[0];
        if (!file) return;

        if (file.size > 5 * 1024 * 1024) {
            alert('File size must be less than 5MB');
            return;
        }

        this.state.resumeFile = file;
        this.elements.uploadText.textContent = file.name;
        this.elements.resumeUploadBox.classList.add('has-file');
    },

    // Start interview
    async startInterview() {
        if (!this.state.selectedRole || this.state.selectedRole.length < 2) {
            alert('Please enter a role for the interview');
            return;
        }

        // Stop and cleanup any existing media stream first
        if (this.state.mediaStream) {
            console.log('Cleaning up existing media stream...');
            this.state.mediaStream.getTracks().forEach(track => {
                track.stop();
                console.log('Stopped track:', track.kind);
            });
            this.state.mediaStream = null;
            if (this.elements.userVideo) {
                this.elements.userVideo.srcObject = null;
            }
            // Wait for camera to be fully released
            await new Promise(resolve => setTimeout(resolve, 500));
        }

        try {
            // Check if browser supports getUserMedia
            if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
                alert('Your browser does not support camera access. Please use Chrome or Edge.');
                return;
            }

            // Request camera permission with detailed constraints
            console.log('Requesting camera access...');
            this.state.mediaStream = await navigator.mediaDevices.getUserMedia({
                video: {
                    width: { ideal: 1280 },
                    height: { ideal: 720 },
                    facingMode: 'user'
                },
                audio: false
            });

            console.log('Camera access granted');

            // Set video stream
            this.elements.userVideo.srcObject = this.state.mediaStream;

            // Wait for video to be ready
            await new Promise((resolve) => {
                this.elements.userVideo.onloadedmetadata = () => {
                    this.elements.userVideo.play();
                    resolve();
                };
            });

            // Monitor camera status
            this.monitorCamera();

            // Enter fullscreen
            await this.enterFullscreen();

            // Initialize interview session
            await this.initializeSession();

            // Show session screen
            this.showScreen('session');

            // Start first question
            await this.askNextQuestion();

        } catch (error) {
            console.error('Failed to start interview:', error);

            let errorMessage = 'Failed to access camera. ';

            if (error.name === 'NotAllowedError' || error.name === 'PermissionDeniedError') {
                errorMessage += 'Please grant camera permission and try again.\n\n';
                errorMessage += 'To fix:\n';
                errorMessage += '1. Click the camera icon in the address bar\n';
                errorMessage += '2. Select "Always allow localhost:5000 to access your camera"\n';
                errorMessage += '3. Reload the page and try again';
            } else if (error.name === 'NotFoundError' || error.name === 'DevicesNotFoundError') {
                errorMessage += 'No camera found. Please connect a camera and try again.';
            } else if (error.name === 'NotReadableError' || error.name === 'TrackStartError') {
                errorMessage += 'Camera is already in use by another application. Please close other apps using the camera.';
            } else {
                errorMessage += error.message || 'Unknown error occurred.';
            }

            alert(errorMessage);
        }
    },

    // Initialize session with backend
    async initializeSession() {
        try {
            const formData = new FormData();
            formData.append('role', this.state.selectedRole);
            if (this.state.resumeFile) {
                formData.append('resume', this.state.resumeFile);
            }

            const response = await fetch('/api/interview/start', {
                method: 'POST',
                body: formData
            });

            const data = await response.json();

            // Check for resume compatibility issues
            if (!data.success && data.compatible === false) {
                // Resume is incompatible with the role
                const message = data.message || 'Your resume may not be suitable for this role.';
                const suggestions = data.suggestions || [];

                let suggestionText = '';
                if (suggestions.length > 0) {
                    suggestionText = '\n\nSuggestions:\n' + suggestions.map(s => `• ${s}`).join('\n');
                }

                const userChoice = confirm(
                    `❌ Resume Compatibility Issue\n\n${message}${suggestionText}\n\n` +
                    `Would you like to go to the Resume Assistant to improve your resume?\n\n` +
                    `Click OK to go to Resume Assistant, or Cancel to try again with a different resume.`
                );

                if (userChoice) {
                    // Redirect to Resume Assistant
                    this.elements.container.classList.remove('active');
                    if (typeof switchMode === 'function') {
                        switchMode('resume');
                    }
                } else {
                    // Go back to role selection
                    this.showScreen('selection');
                }

                throw new Error('Resume incompatible with role');
            }

            if (data.success) {
                this.state.sessionId = data.session_id;
                this.state.currentQuestion = data.first_question;
                this.state.isActive = true;
                this.state.questionNumber = 1;
                this.elements.controls.style.display = 'flex';
            } else {
                throw new Error(data.message || 'Failed to start interview');
            }
        } catch (error) {
            console.error('Session initialization failed:', error);
            throw error;
        }
    },

    // Ask next question
    async askNextQuestion() {
        if (this.state.questionNumber > this.state.totalQuestions) {
            await this.endInterview('completed');
            return;
        }

        // Update counter
        this.elements.questionCounter.textContent = `Question ${this.state.questionNumber} of ${this.state.totalQuestions}`;

        // Add question to transcript
        this.addTranscript('AI', this.state.currentQuestion);

        // Speak question
        await this.speak(this.state.currentQuestion);

        // Start listening for answer
        this.startListening();
    },

    // Speak text using TTS
    speak(text) {
        return new Promise((resolve) => {
            // Cancel any ongoing speech
            this.state.synthesis.cancel();

            const utterance = new SpeechSynthesisUtterance(text);
            utterance.rate = 0.9;
            utterance.pitch = 1;
            utterance.volume = 1;

            // Show speaking animation
            this.elements.aiAvatarContainer.classList.add('speaking');
            this.elements.aiStatus.textContent = 'Speaking...';

            utterance.onend = () => {
                this.elements.aiAvatarContainer.classList.remove('speaking');
                this.elements.aiStatus.textContent = 'Listening...';
                resolve();
            };

            this.state.synthesis.speak(utterance);
        });
    },

    // Start listening for user answer
    startListening() {
        if (!this.state.recognition) {
            console.error('Speech recognition not available');
            return;
        }

        try {
            this.state.recognition.start();
            this.elements.userStatus.textContent = '🎤 Listening...';
        } catch (error) {
            console.error('Failed to start recognition:', error);
        }
    },

    // Handle user answer
    async handleUserAnswer(answer) {
        this.elements.userStatus.textContent = 'Processing...';

        // Add answer to transcript
        this.addTranscript('You', answer);

        // Store answer
        this.state.answers.push({
            question: this.state.currentQuestion,
            answer: answer,
            questionNumber: this.state.questionNumber
        });

        try {
            // Send answer to backend
            const response = await fetch('/api/interview/answer', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    session_id: this.state.sessionId,
                    answer: answer,
                    question_number: this.state.questionNumber
                })
            });

            const data = await response.json();

            if (data.success) {
                this.state.questionNumber++;
                this.state.currentQuestion = data.next_question;

                // Wait a moment before next question
                await new Promise(resolve => setTimeout(resolve, 1000));

                // Ask next question
                await this.askNextQuestion();
            } else {
                throw new Error(data.message || 'Failed to process answer');
            }
        } catch (error) {
            console.error('Failed to submit answer:', error);
            this.elements.userStatus.textContent = 'Error - Please try again';
        }
    },

    // Skip current question
    async skipQuestion() {
        console.log('Skipping question', this.state.questionNumber);

        // Stop listening
        if (this.state.recognition) {
            try {
                this.state.recognition.stop();
            } catch (e) {
                console.log('Recognition already stopped');
            }
        }

        // Stop speaking
        this.state.synthesis.cancel();

        // Mark as skipped and move to next
        await this.handleUserAnswer('skipped');
    },

    // Add transcript
    addTranscript(speaker, text) {
        const item = document.createElement('div');
        item.className = 'transcript-item';
        item.innerHTML = `
            <div class="transcript-label">${speaker}:</div>
            <div class="transcript-text">${text}</div>
        `;
        this.elements.transcriptionContent.appendChild(item);
        this.elements.transcriptionContent.scrollTop = this.elements.transcriptionContent.scrollHeight;
    },

    // Monitor camera
    monitorCamera() {
        if (!this.state.mediaStream) return;

        const videoTrack = this.state.mediaStream.getVideoTracks()[0];

        videoTrack.onended = () => {
            if (this.state.isActive) {
                this.showWarning('Camera was turned off. Interview will end.');
                setTimeout(() => this.endInterview('camera_off'), 3000);
            }
        };

        // Check camera status periodically
        this.cameraCheckInterval = setInterval(() => {
            if (this.state.isActive && (!videoTrack || !videoTrack.enabled)) {
                this.showWarning('Camera was disabled. Interview will end.');
                setTimeout(() => this.endInterview('camera_off'), 3000);
            }
        }, 2000);
    },

    // Handle visibility change (tab switching)
    handleVisibilityChange() {
        if (document.hidden && this.state.isActive) {
            this.state.tabSwitchCount++;

            if (this.state.tabSwitchCount === 1) {
                this.showWarning('Tab switching detected. Interview will end if you switch again.');
            } else {
                this.showWarning('Multiple tab switches detected. Interview ending...');
                setTimeout(() => this.endInterview('tab_switch'), 2000);
            }
        }
    },

    // Handle fullscreen change
    handleFullscreenChange() {
        if (!document.fullscreenElement && this.state.isActive) {
            this.showWarning('Fullscreen exited. Interview ending...');
            setTimeout(() => this.endInterview('fullscreen_exit'), 2000);
        }
    },

    // Enter fullscreen
    async enterFullscreen() {
        try {
            await this.elements.container.requestFullscreen();
        } catch (error) {
            console.error('Fullscreen failed:', error);
        }
    },

    // Exit fullscreen
    async exitFullscreen() {
        try {
            if (document.fullscreenElement) {
                await document.exitFullscreen();
            }
        } catch (error) {
            console.error('Exit fullscreen failed:', error);
        }
    },

    // End interview
    async endInterview(reason) {
        this.state.isActive = false;

        // Stop recognition
        if (this.state.recognition) {
            this.state.recognition.stop();
        }

        // Stop speech
        this.state.synthesis.cancel();

        // Stop camera
        if (this.state.mediaStream) {
            this.state.mediaStream.getTracks().forEach(track => track.stop());
        }

        // Clear camera monitor
        if (this.cameraCheckInterval) {
            clearInterval(this.cameraCheckInterval);
        }

        // Hide controls
        this.elements.controls.style.display = 'none';

        try {
            // Get feedback from backend
            const response = await fetch('/api/interview/end', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    session_id: this.state.sessionId,
                    reason: reason,
                    answers: this.state.answers
                })
            });

            const data = await response.json();

            if (data.success) {
                this.displayFeedback(data.feedback);
            } else {
                throw new Error(data.message || 'Failed to get feedback');
            }
        } catch (error) {
            console.error('Failed to end interview:', error);
            // Show generic feedback
            this.displayFeedback({
                overall_score: 7.0,
                strengths: ['Completed the interview'],
                improvements: ['Technical issues occurred'],
                detailed_analysis: 'Interview ended due to: ' + reason
            });
        }

        // Exit fullscreen
        await this.exitFullscreen();

        // Show feedback screen
        this.showScreen('feedback');
    },

    // Display feedback
    displayFeedback(feedback) {
        // Score
        this.elements.feedbackScore.textContent = `${feedback.overall_score}/10`;

        // Strengths
        this.elements.strengthsList.innerHTML = '';
        feedback.strengths.forEach(strength => {
            const li = document.createElement('li');
            li.textContent = strength;
            this.elements.strengthsList.appendChild(li);
        });

        // Improvements
        this.elements.improvementsList.innerHTML = '';
        feedback.improvements.forEach(improvement => {
            const li = document.createElement('li');
            li.textContent = improvement;
            this.elements.improvementsList.appendChild(li);
        });

        // Detailed analysis
        this.elements.detailedAnalysis.textContent = feedback.detailed_analysis || 'Great job completing the interview!';
    },

    // Show warning
    showWarning(message) {
        this.elements.warningMessage.textContent = message;
        this.elements.warningModal.classList.add('active');
    },

    // Close warning
    closeWarning() {
        this.elements.warningModal.classList.remove('active');
    },

    // Show screen
    showScreen(screen) {
        // Hide all screens first
        this.elements.roleSelectionScreen.classList.remove('active');
        this.elements.sessionScreen.classList.remove('active');
        this.elements.feedbackScreen.classList.remove('active');

        // Show the requested screen
        if (screen === 'selection') {
            this.elements.roleSelectionScreen.classList.add('active');
        } else if (screen === 'session') {
            this.elements.sessionScreen.classList.add('active');
        } else if (screen === 'feedback') {
            this.elements.feedbackScreen.classList.add('active');
        }
    },

    // Retake interview
    retakeInterview() {
        // Reset state
        this.state.selectedRole = null;
        this.state.resumeFile = null;
        this.state.sessionId = null;
        this.state.questionNumber = 0;
        this.state.answers = [];
        this.state.tabSwitchCount = 0;

        // Clear UI
        const roleInput = document.getElementById('roleInput');
        if (roleInput) roleInput.value = '';
        this.elements.startBtn.disabled = true;
        this.elements.uploadText.textContent = 'Upload Resume';
        this.elements.resumeUploadBox.classList.remove('has-file');
        this.elements.resumeInput.value = '';
        this.elements.transcriptionContent.innerHTML = '';

        // Show selection screen
        this.showScreen('selection');
    },

    // Exit interview
    exitInterview() {
        // Hide all screens
        this.showScreen(null);
        this.elements.container.classList.remove('active');

        // Trigger navigation back to main app if needed
        if (typeof switchMode === 'function') {
            switchMode('home');
        }
    },

    // Open interview (called from main app)
    open() {
        this.elements.container.classList.add('active');
        this.showScreen('selection');
    }
};

// Initialize when DOM is ready
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', () => InterviewSystem.init());
} else {
    InterviewSystem.init();
}

// Export for use in main app
window.InterviewSystem = InterviewSystem;
