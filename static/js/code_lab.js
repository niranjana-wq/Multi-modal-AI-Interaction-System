/**
 * Code Laboratory - Online Code Editor and Compiler
 */

const CodeLab = {
    editor: null,
    currentLanguage: 'python',
    isRunning: false,

    // Language configurations
    languages: {
        python: {
            name: 'Python',
            mode: 'python',
            file: 'main.py',
            template: '# Write your Python code here\nprint("Hello, World!")'
        },
        javascript: {
            name: 'JavaScript',
            mode: 'javascript',
            file: 'main.js',
            template: '// Write your JavaScript code here\nconsole.log("Hello, World!");'
        },
        java: {
            name: 'Java',
            mode: 'java',
            file: 'Main.java',
            template: 'public class Main {\n    public static void main(String[] args) {\n        System.out.println("Hello, World!");\n    }\n}'
        },
        cpp: {
            name: 'C++',
            mode: 'cpp',
            file: 'main.cpp',
            template: '#include <iostream>\nusing namespace std;\n\nint main() {\n    cout << "Hello, World!" << endl;\n    return 0;\n}'
        },
        c: {
            name: 'C',
            mode: 'c',
            file: 'main.c',
            template: '#include <stdio.h>\n\nint main() {\n    printf("Hello, World!\\n");\n    return 0;\n}'
        },
        csharp: {
            name: 'C#',
            mode: 'csharp',
            file: 'Program.cs',
            template: 'using System;\n\nclass Program {\n    static void Main() {\n        Console.WriteLine("Hello, World!");\n    }\n}'
        },
        go: {
            name: 'Go',
            mode: 'go',
            file: 'main.go',
            template: 'package main\nimport "fmt"\n\nfunc main() {\n    fmt.Println("Hello, World!")\n}'
        },
        rust: {
            name: 'Rust',
            mode: 'rust',
            file: 'main.rs',
            template: 'fn main() {\n    println!("Hello, World!");\n}'
        },
        ruby: {
            name: 'Ruby',
            mode: 'ruby',
            file: 'main.rb',
            template: '# Write your Ruby code here\nputs "Hello, World!"'
        },
        php: {
            name: 'PHP',
            mode: 'php',
            file: 'index.php',
            template: '<?php\necho "Hello, World!";\n?>'
        },
        typescript: {
            name: 'TypeScript',
            mode: 'typescript',
            file: 'main.ts',
            template: '// Write your TypeScript code here\nconsole.log("Hello, World!");'
        },
        kotlin: {
            name: 'Kotlin',
            mode: 'kotlin',
            file: 'Main.kt',
            template: 'fun main() {\n    println("Hello, World!")\n}'
        },
        swift: {
            name: 'Swift',
            mode: 'swift',
            file: 'main.swift',
            template: 'import Foundation\n\nprint("Hello, World!")'
        }
    },

    // Initialize Code Lab
    init() {
        console.log('Initializing Code Laboratory...');
        this.cacheElements();
        this.setupEventListeners();
        // Monaco will be initialized when the container is opened
    },

    // Cache DOM elements
    cacheElements() {
        this.elements = {
            container: document.getElementById('codeLabContainer'),
            languageSelector: document.getElementById('languageSelector'),
            runButton: document.getElementById('runCodeBtn'),
            clearButton: document.getElementById('clearOutputBtn'),
            formatButton: document.getElementById('formatCodeBtn'),
            clearCodeButton: document.getElementById('clearCodeBtn'),
            clearInputButton: document.getElementById('clearInputBtn'),
            userInput: document.getElementById('userInput'),
            fileNameDisplay: document.getElementById('codeFileName'),
            editorDiv: document.getElementById('monaco-editor'),
            terminalOutput: document.getElementById('terminalOutput'),
            loadingIndicator: document.getElementById('loadingIndicator'),
            executionTime: document.getElementById('executionTime'),
            executionMemory: document.getElementById('executionMemory'),
            executionStatus: document.getElementById('executionStatus')
        };
    },

    // Setup event listeners
    setupEventListeners() {
        // Language selector change
        this.elements.languageSelector.addEventListener('change', (e) => {
            this.changeLanguage(e.target.value);
        });

        // Run button click
        this.elements.runButton.addEventListener('click', () => {
            this.runCode();
        });

        // Clear output button
        this.elements.clearButton.addEventListener('click', () => {
            this.clearOutput();
        });

        // Clear input button
        if (this.elements.clearInputButton) {
            this.elements.clearInputButton.addEventListener('click', () => {
                this.clearInput();
            });
        }

        // Format code button
        if (this.elements.formatButton) {
            this.elements.formatButton.addEventListener('click', () => {
                this.formatCode();
            });
        }

        // Clear code button
        if (this.elements.clearCodeButton) {
            this.elements.clearCodeButton.addEventListener('click', () => {
                this.clearCode();
            });
        }

        // Keyboard shortcut: Ctrl+Enter to run
        document.addEventListener('keydown', (e) => {
            if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
                if (this.elements.container.classList.contains('active')) {
                    e.preventDefault();
                    this.runCode();
                }
            }
        });
    },

    // Initialize Monaco Editor
    initializeMonacoEditor() {
        console.log('Attempting to initialize Monaco Editor...');

        if (typeof monaco === 'undefined') {
            console.error('Monaco Editor not loaded - waiting for it to load');
            return false;
        }

        if (this.editor) {
            console.log('Monaco Editor already initialized');
            return true; // Already initialized
        }

        if (!this.elements.editorDiv) {
            console.error('Editor div not found!');
            return false;
        }

        try {
            // Detect current theme
            const isDarkTheme = document.body.classList.contains('dark-theme');
            const editorTheme = isDarkTheme ? 'vs-dark' : 'vs';
            console.log('Initializing editor with theme:', editorTheme);

            // Create editor
            this.editor = monaco.editor.create(this.elements.editorDiv, {
                value: this.languages[this.currentLanguage].template,
                language: this.languages[this.currentLanguage].mode,
                theme: editorTheme,
                fontSize: 14,
                minimap: { enabled: true },
                automaticLayout: true,
                scrollBeyondLastLine: false,
                wordWrap: 'on',
                lineNumbers: 'on',
                renderWhitespace: 'selection',
                tabSize: 4,
                formatOnPaste: true,
                formatOnType: true,
                readOnly: false,  // Ensure editor is editable
                domReadOnly: false,  // Ensure DOM is not read-only
                quickSuggestions: true,
                suggestOnTriggerCharacters: true,
                acceptSuggestionOnEnter: 'on',
                tabCompletion: 'on',
                wordBasedSuggestions: true,
                contextmenu: true,
                mouseWheelZoom: true,
                smoothScrolling: true
            });

            console.log('Monaco Editor initialized successfully!');
            console.log('Editor is editable:', !this.editor.getOption(monaco.editor.EditorOption.readOnly));
            return true;
        } catch (error) {
            console.error('Error initializing Monaco Editor:', error);
            return false;
        }
    },

    // Update editor theme to match app theme
    updateTheme() {
        if (!this.editor) return;

        const isDarkTheme = document.body.classList.contains('dark-theme');
        const editorTheme = isDarkTheme ? 'vs-dark' : 'vs';
        monaco.editor.setTheme(editorTheme);
        console.log('Editor theme updated to:', editorTheme);
    },

    // Change programming language
    changeLanguage(language) {
        if (!this.languages[language]) return;

        this.currentLanguage = language;
        const config = this.languages[language];

        // Update file name display
        if (this.elements.fileNameDisplay) {
            this.elements.fileNameDisplay.textContent = config.file;
        }

        // Update editor language
        if (this.editor) {
            const model = this.editor.getModel();
            monaco.editor.setModelLanguage(model, config.mode);

            // Optionally load template
            const currentCode = this.editor.getValue().trim();
            if (!currentCode || confirm(`Load ${config.name} template?`)) {
                this.editor.setValue(config.template);
            }
        }

        console.log(`Language changed to: ${config.name}`);
    },

    // Format code
    formatCode() {
        if (this.editor) {
            this.editor.getAction('editor.action.formatDocument').run();
        }
    },

    // Clear code
    clearCode() {
        if (this.editor && confirm('Clear all code?')) {
            this.editor.setValue('');
        }
    },

    // Run code
    async runCode() {
        if (this.isRunning) return;

        const code = this.editor.getValue();
        if (!code.trim()) {
            this.showOutput('Error: No code to execute', 'error');
            return;
        }

        this.isRunning = true;
        this.elements.runButton.disabled = true;
        this.elements.loadingIndicator.classList.add('active');
        this.clearOutput();
        this.showOutput('Running code...', 'info');

        try {
            // Get user input (stdin)
            const userInput = this.elements.userInput ? this.elements.userInput.value : '';

            const response = await fetch('/api/code/execute', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                credentials: 'include',
                body: JSON.stringify({
                    code: code,
                    language: this.currentLanguage,
                    input: userInput
                })
            });

            const data = await response.json();

            if (data.success) {
                this.showOutput(data.output || '(no output)', 'success');
                this.updateStats(data.time, data.memory, data.status);
            } else {
                this.showOutput(`Error: ${data.message}`, 'error');
            }

        } catch (error) {
            console.error('Code execution error:', error);
            this.showOutput(`Error: ${error.message}`, 'error');
        } finally {
            this.isRunning = false;
            this.elements.runButton.disabled = false;
            this.elements.loadingIndicator.classList.remove('active');
        }
    },

    // Show output in terminal
    showOutput(text, type = 'normal') {
        this.elements.terminalOutput.classList.remove('empty');
        this.elements.terminalOutput.innerHTML = '';

        // Create text node for output
        const pre = document.createElement('pre');
        pre.textContent = text;
        pre.style.margin = '0';
        pre.style.fontFamily = "'Courier New', 'Consolas', monospace";
        pre.style.fontSize = '0.9rem';
        pre.style.lineHeight = '1.6';
        this.elements.terminalOutput.appendChild(pre);

        // Apply styling based on type
        this.elements.terminalOutput.className = 'terminal-output';
        if (type === 'error') {
            this.elements.terminalOutput.classList.add('output-error');
        } else if (type === 'success') {
            this.elements.terminalOutput.classList.add('output-success');
        }
    },

    // Clear output
    clearOutput() {
        this.elements.terminalOutput.innerHTML = `
            <div class="terminal-placeholder">
                <svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
                    <polyline points="4 17 10 11 4 5"></polyline>
                    <line x1="12" y1="19" x2="20" y2="19"></line>
                </svg>
                <p>Output will appear here when you run your code</p>
                <span class="hint">Press Ctrl+Enter or click "Run Code" to execute</span>
            </div>
        `;
        this.elements.terminalOutput.className = 'terminal-output empty';
        this.updateStats('0', '0', 'Ready');
    },

    // Clear user input
    clearInput() {
        if (this.elements.userInput) {
            this.elements.userInput.value = '';
            console.log('User input cleared');
        }
    },

    // Update execution stats
    updateStats(time, memory, status) {
        this.elements.executionTime.textContent = time !== 'N/A' ? `${time}s` : 'N/A';
        this.elements.executionMemory.textContent = memory !== 'N/A' ? `${memory}KB` : 'N/A';
        this.elements.executionStatus.textContent = status || 'Ready';
    },

    // Open Code Lab
    open() {
        console.log('Opening Code Laboratory');
        this.elements.container.classList.add('active');

        // Initialize editor if not already done
        if (!this.editor) {
            if (typeof monaco !== 'undefined') {
                const success = this.initializeMonacoEditor();
                if (success && this.editor) {
                    setTimeout(() => {
                        this.editor.layout();
                        this.editor.focus();
                    }, 100);
                }
            } else {
                // Wait for Monaco to load
                console.log('Waiting for Monaco Editor to load...');
                let attempts = 0;
                const maxAttempts = 50; // 5 seconds max
                const checkMonaco = setInterval(() => {
                    attempts++;
                    if (typeof monaco !== 'undefined') {
                        clearInterval(checkMonaco);
                        console.log('Monaco loaded, initializing editor...');
                        const success = this.initializeMonacoEditor();
                        if (success && this.editor) {
                            setTimeout(() => {
                                this.editor.layout();
                                this.editor.focus();
                            }, 100);
                        }
                    } else if (attempts >= maxAttempts) {
                        clearInterval(checkMonaco);
                        console.error('Monaco Editor failed to load after 5 seconds');
                    }
                }, 100);
                return; // Exit early, will initialize when Monaco loads
            }
        }

        // Refresh editor layout
        if (this.editor) {
            setTimeout(() => {
                this.editor.layout();
                this.editor.focus();
            }, 100);
        }
    },

    // Close Code Lab
    close() {
        this.elements.container.classList.remove('active');
    }
};

// Make CodeLab globally accessible immediately
window.CodeLab = CodeLab;

// Initialize when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    CodeLab.init();
});
