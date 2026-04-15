// Resume Analyzer - Main JavaScript
// Handles resume upload, analysis, and results display

const ResumeAnalyzer = {
    // State
    state: {
        resumeFile: null,
        targetRole: null,
        analysis: null
    },

    // DOM Elements
    elements: {},

    // Initialize
    init() {
        this.cacheElements();
        this.setupEventListeners();
    },

    // Cache DOM elements
    cacheElements() {
        console.log('Resume Analyzer: Caching DOM elements');
        const e = this.elements;
        e.container = document.getElementById('resumeAnalyzerContainer');
        e.uploadScreen = document.getElementById('uploadScreen');
        e.resultsScreen = document.getElementById('resultsScreen');
        e.roleInput = document.getElementById('analyzerRoleInput');
        e.resumeInput = document.getElementById('analyzerResumeInput');
        e.dropZone = document.getElementById('resumeDropZone');
        e.dropText = document.getElementById('dropText');
        e.analyzeBtn = document.getElementById('analyzeBtn');
        e.backBtn = document.getElementById('backToUpload');

        // Check if all elements were found
        const missing = [];
        for (const [key, value] of Object.entries(e)) {
            if (!value) missing.push(key);
        }
        if (missing.length > 0) {
            console.error('Resume Analyzer: Missing DOM elements:', missing);
        } else {
            console.log('Resume Analyzer: All DOM elements cached successfully');
        }
    },

    // Setup event listeners
    setupEventListeners() {
        // Role input
        this.elements.roleInput.addEventListener('input', () => this.validateForm());

        // Resume upload
        this.elements.resumeInput.addEventListener('change', (e) => this.handleFileSelect(e));

        // Drop zone
        this.elements.dropZone.addEventListener('click', () => this.elements.resumeInput.click());
        this.elements.dropZone.addEventListener('dragover', (e) => this.handleDragOver(e));
        this.elements.dropZone.addEventListener('drop', (e) => this.handleDrop(e));

        // Analyze button
        this.elements.analyzeBtn.addEventListener('click', () => this.analyzeResume());

        // Back button
        this.elements.backBtn.addEventListener('click', () => this.showUploadScreen());
    },

    // Validate form
    validateForm() {
        const hasRole = this.elements.roleInput.value.trim().length >= 2;
        const hasResume = this.state.resumeFile !== null;
        this.elements.analyzeBtn.disabled = !(hasRole && hasResume);
    },

    // Handle file select
    handleFileSelect(e) {
        const file = e.target.files[0];
        if (file) {
            this.state.resumeFile = file;
            this.elements.dropText.textContent = file.name;
            this.elements.dropZone.classList.add('has-file');
            this.validateForm();
        }
    },

    // Handle drag over
    handleDragOver(e) {
        e.preventDefault();
        e.stopPropagation();
    },

    // Handle drop
    handleDrop(e) {
        e.preventDefault();
        e.stopPropagation();

        const file = e.dataTransfer.files[0];
        if (file && (file.name.endsWith('.pdf') || file.name.endsWith('.docx') || file.name.endsWith('.doc'))) {
            this.state.resumeFile = file;
            this.elements.dropText.textContent = file.name;
            this.elements.dropZone.classList.add('has-file');
            this.elements.resumeInput.files = e.dataTransfer.files;
            this.validateForm();
        } else {
            alert('Please upload a PDF or DOCX file');
        }
    },

    // Analyze resume
    async analyzeResume() {
        try {
            this.state.targetRole = this.elements.roleInput.value.trim();

            // Show loading
            this.elements.analyzeBtn.disabled = true;
            this.elements.analyzeBtn.textContent = 'Analyzing...';

            // Prepare form data
            const formData = new FormData();
            formData.append('role', this.state.targetRole);
            formData.append('resume', this.state.resumeFile);

            // Call API
            const response = await fetch('/api/resume/analyze', {
                method: 'POST',
                body: formData,
                credentials: 'include'  // Include session cookies
            });

            const data = await response.json();

            if (!data.success) {
                throw new Error(data.message || 'Analysis failed');
            }

            // Store analysis
            this.state.analysis = data.analysis;

            // Display results
            this.displayResults();

        } catch (error) {
            console.error('Analysis error:', error);
            alert('Failed to analyze resume: ' + error.message);
            this.elements.analyzeBtn.disabled = false;
            this.elements.analyzeBtn.textContent = 'Analyze Resume';
        }
    },

    // Display results
    displayResults() {
        const analysis = this.state.analysis;

        // Show results screen
        this.elements.uploadScreen.classList.add('hidden');
        this.elements.resultsScreen.classList.add('active');

        // Display role
        document.getElementById('analyzedRole').textContent = this.state.targetRole;

        // Display overall score
        this.displayOverallScore(analysis.overall_score);

        // Display section ratings
        this.displaySectionRatings(analysis.section_ratings || {});

        // Display suggestions
        this.displaySuggestions(analysis.suggestions || {});

        // Display roadmap
        this.displayRoadmap(analysis.detailed_roadmap || analysis.skill_roadmap || []);
    },

    // Display overall score
    displayOverallScore(score) {
        const scoreElement = document.getElementById('overallScore');
        scoreElement.textContent = score;

        // Animate score
        let currentScore = 0;
        const interval = setInterval(() => {
            if (currentScore >= score) {
                clearInterval(interval);
            } else {
                currentScore++;
                scoreElement.textContent = currentScore;
            }
        }, 20);
    },

    // Display section ratings
    displaySectionRatings(ratings) {
        const container = document.getElementById('sectionRatings');
        container.innerHTML = '';

        // Define section order and labels (excluding education and experience)
        const sections = {
            'summary': 'Summary',
            'skills': 'Skills',
            'projects': 'Projects'
        };

        Object.entries(sections).forEach(([key, label]) => {
            const rating = ratings[key];
            if (!rating) return;

            const ratingDiv = document.createElement('div');
            ratingDiv.className = 'section-rating';
            ratingDiv.innerHTML = `
                <div class="rating-header">
                    <span class="rating-label">${label}</span>
                    <span class="rating-score">${rating.score}/10</span>
                </div>
                <div class="rating-bar">
                    <div class="rating-fill" style="width: ${rating.score * 10}%"></div>
                </div>
                <div class="rating-explanation">${rating.explanation || 'No explanation provided'}</div>
            `;
            container.appendChild(ratingDiv);
        });
    },

    // Display suggestions
    displaySuggestions(suggestions) {
        // What to add
        const addList = document.getElementById('addList');
        addList.innerHTML = '';
        (suggestions.add || []).forEach(item => {
            const li = document.createElement('li');
            li.textContent = item;
            addList.appendChild(li);
        });

        // What to remove
        const removeList = document.getElementById('removeList');
        removeList.innerHTML = '';
        (suggestions.remove || []).forEach(item => {
            const li = document.createElement('li');
            li.textContent = item;
            removeList.appendChild(li);
        });

        // How to improve
        const improveList = document.getElementById('improveList');
        improveList.innerHTML = '';
        (suggestions.improve || []).forEach(item => {
            const li = document.createElement('li');
            li.textContent = item;
            improveList.appendChild(li);
        });
    },

    // Display roadmap
    displayRoadmap(roadmap) {
        const container = document.getElementById('roadmapTimeline');
        container.innerHTML = '';
        
        // Handle array or fallback object
        let roadmapData = Array.isArray(roadmap) ? roadmap : Object.values(roadmap);

        roadmapData.forEach(monthData => {
            if (!monthData || typeof monthData !== 'object') return;
            const monthCard = document.createElement('div');
            // preserve existing styling classes while adding structure
            monthCard.className = 'roadmap-item roadmap-month-card';
            
            let weeksHTML = '';
            if (monthData.weeks && Array.isArray(monthData.weeks)) {
                monthData.weeks.forEach(week => {
                    let daysHTML = '';
                    if (week.daily_schedule && typeof week.daily_schedule === 'object') {
                        for (const [day, tasks] of Object.entries(week.daily_schedule)) {
                            let tasksHTML = Array.isArray(tasks) ? tasks.map(t => `<li>${t}</li>`).join('') : `<li>${tasks}</li>`;
                            daysHTML += `<div class="roadmap-day"><strong style="color:var(--primary); margin-bottom:4px; display:block;">${day.replace('_', ' ')}:</strong> <ul style="margin:0; padding-left:20px; color:var(--text-secondary);">${tasksHTML}</ul></div>`;
                        }
                    }
                    weeksHTML += `
                        <div class="roadmap-week" style="background:var(--bg); border:1px solid var(--border); border-radius:8px; padding:16px; margin-top:12px;">
                            <h4 class="week-title" style="margin:0 0 12px 0; color:var(--text); font-size:1.05rem;">${week.week || 'Week'}</h4>
                            <div class="roadmap-days" style="display:grid; grid-template-columns:repeat(auto-fit, minmax(200px, 1fr)); gap:12px;">${daysHTML}</div>
                        </div>
                    `;
                });
            }

            monthCard.innerHTML = `
                <div class="roadmap-period">${monthData.month || monthData.focus || 'Development Phase'}</div>
                <div class="roadmap-focus">${monthData.overview || monthData.focus || 'Follow the detailed weekly schedule below to achieve these goals'}</div>
                <div class="roadmap-skills" style="display:${monthData.skills ? 'block' : 'none'};"><strong>Skills:</strong> ${(monthData.skills || []).join(', ')}</div>
                <div class="roadmap-resources" style="display:${monthData.resources ? 'block' : 'none'};"><strong>Resources:</strong> ${(monthData.resources || []).join(', ')}</div>
                <div class="roadmap-weeks" style="display:flex; flex-direction:column; gap:16px;">
                    ${weeksHTML}
                </div>
            `;
            container.appendChild(monthCard);
        });
    },

    // Show upload screen
    showUploadScreen() {
        this.elements.resultsScreen.classList.remove('active');
        this.elements.uploadScreen.classList.remove('hidden');
        this.elements.analyzeBtn.disabled = false;
        this.elements.analyzeBtn.textContent = 'Analyze Resume';
    },

    // Open analyzer (called from main app)
    open() {
        console.log('Resume Analyzer: open() called');
        console.log('Container element:', this.elements.container);
        this.elements.container.classList.add('active');
        this.showUploadScreen();

        // Reset form
        this.elements.roleInput.value = '';
        this.elements.resumeInput.value = '';
        this.elements.dropText.textContent = 'Upload Resume';
        this.elements.dropZone.classList.remove('has-file');
        this.state.resumeFile = null;
        this.validateForm();
        console.log('Resume Analyzer: Interface should now be visible');
    },

    // Close analyzer
    close() {
        console.log('Resume Analyzer: close() called');
        this.elements.container.classList.remove('active');
    }
};

// Initialize when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    console.log('Initializing Resume Analyzer...');
    ResumeAnalyzer.init();
    // Make globally accessible
    window.ResumeAnalyzer = ResumeAnalyzer;
    console.log('Resume Analyzer initialized and attached to window');
});
