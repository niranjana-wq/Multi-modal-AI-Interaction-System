# AI Professional Workspace

A comprehensive Streamlit-based AI workspace application with multiple professional modes, enhanced with modern UI design using Figma integration.

Demo: https://multi-modal-ai-interaction-system-so7t.onrender.com/

## 🚀 Features

### Core Workspace Modes
- **💬 General Chat** - Natural AI conversations for brainstorming and problem-solving
- **🎯 Mock Interview** - Technical interview practice with AI feedback and performance tracking
- **💻 Code Laboratory** - Multi-language code execution and debugging with AI assistance
- **📄 Resume Assistant** - AI-powered resume analysis and optimization

### Advanced Capabilities
- **🔐 User Authentication** - Secure login/registration system with session management
- **🎨 Theme Support** - Light, Dark, and System adaptive themes
- **🎤 Voice Integration** - Speech-to-text input and text-to-speech output
- **📁 File Processing** - Support for PDF, DOCX, PPTX, and text files
- **📊 Session Analytics** - Real-time tracking of usage metrics and history
- **🔄 Workspace Switching** - Seamless mode transitions with message persistence

## 🎨 Enhanced UI Design

### Modern Interface
- **Top Navigation Bar** - Clean header with search and user actions
- **Three-Column Layout** - Professional workspace organization
- **Card-Based Interface** - Modern workspace mode selection
- **Responsive Design** - Optimized for all screen sizes
- **Smooth Animations** - Hover effects and transitions

### Design System
- **Color Palette**: Purple-blue gradients (#667eea, #764ba2) with semantic colors
- **Typography**: Inter font family with proper weight hierarchy
- **Spacing**: 8px grid system for consistent alignment
- **Components**: Reusable dashboard cards, navigation items, and chat interfaces

## 🛠 Technology Stack

### Core Framework
- **Streamlit** - Main web application framework
- **Python 3.8+** - Backend language
- **Groq API** - AI model integration (Llama 3.1 8B)

### Key Dependencies
```
streamlit>=1.28.0
groq>=0.4.0
audio-recorder-streamlit
gtts
speech-recognition
textblob
python-docx
PyPDF2
python-pptx
plotly>=5.15.0
opencv-python
pillow
```

### Development Tools
- **Figma Integration** - Design-to-code workflow with MCP
- **Kiro Hooks** - Automated component-design linking
- **Design System Rules** - Consistent styling guidelines

## 📁 Project Structure

```
/
├── app_professional.py          # Original full-featured application
├── app_enhanced_ui.py          # Modern UI enhanced version
├── requirements.txt            # Python dependencies
├── users.json                 # User authentication data
├── .env                       # Environment variables (GROQ_API_KEY)
├── avatar.jpeg               # Profile avatar image
├── UI_ENHANCEMENT_GUIDE.md   # Detailed integration guide
├── README.md                 # This file
├── .kiro/
│   ├── hooks/
│   │   └── figma-code-connect.kiro.hook  # Auto-linking hook
│   └── steering/
│       └── design-system.md   # Design system rules
└── utility_scripts/          # Helper Python files
    ├── check_brackets.py
    ├── check_syntax.py
    ├── fix_*.py
    └── remove_duplicate_modules.py
```

## 🚀 Quick Start

### 1. Installation
```bash
# Clone the repository
git clone <repository-url>
cd ai-professional-workspace

# Install dependencies
pip install -r requirements.txt
```

### 2. Environment Setup
```bash
# Create .env file
echo "GROQ_API_KEY=your_groq_api_key_here" > .env
```

### 3. Run Application

**Original Version:**
```bash
streamlit run app_professional.py
```

**Enhanced UI Version:**
```bash
streamlit run app_enhanced_ui.py
```

### 4. Access Application
- **Local**: http://localhost:8501
- **Network**: http://your-ip:8501

## 🎯 Usage Guide

### Authentication
1. Create an account or sign in with existing credentials
2. User data is stored locally in `users.json`
3. Session state persists across browser sessions

### Workspace Modes

#### General Chat
- Natural conversations with AI
- File upload support for context
- Voice input/output capabilities
- Message history and session management

#### Mock Interview
- Technical interview simulation
- Video tracking and monitoring
- Performance feedback generation
- Resume-based question customization
- Violation detection (tab switching, focus loss)

#### Code Laboratory
- Multi-language support (Python, C++, Java, C)
- Real-time code execution
- Syntax checking and error handling
- AI-assisted debugging

#### Resume Assistant
- PDF resume upload and analysis
- Skill gap identification
- Role-specific optimization
- Improvement recommendations

### Theme Customization
- **System Default**: Adapts to OS theme
- **Light Mode**: Professional light interface
- **Dark Mode**: Eye-friendly dark interface

## 🔧 Configuration

### API Keys
Set your Groq API key in `.env`:
```
GROQ_API_KEY=your_api_key_here
```

### Theme Settings
Themes are stored in session state and persist across sessions.

### File Upload Limits
- PDF: Resume analysis and document processing
- DOCX/PPTX: Text extraction for context
- Images: Profile avatars and visual context
- Code files: Direct execution in Code Laboratory

## 🎨 Figma Integration

### Design System
- Comprehensive design tokens and component library
- Automated design-to-code workflow
- Consistent styling across all components
- Theme-aware component generation

### Kiro Power Integration
- **Figma Power**: Design extraction and code generation
- **Code Connect**: Links Figma components to code
- **Auto-hooks**: Automatic component-design synchronization

### Design Files
- [Current Architecture Diagram](https://www.figma.com/online-whiteboard/create-diagram/ee50e07c-28dd-4e52-904f-ef7a82c9f6a9)
- [Enhanced UI Design](https://www.figma.com/online-whiteboard/create-diagram/62aab339-0a21-45e7-96e4-64d9c70d9e51)

## 📊 Features Comparison

| Feature | Original App | Enhanced UI |
|---------|-------------|-------------|
| Workspace Modes | ✅ All 4 modes | ✅ All 4 modes |
| Authentication | ✅ Full system | 🔄 Integration needed |
| AI Integration | ✅ Groq API | 🔄 Integration needed |
| File Processing | ✅ Multi-format | 🔄 Integration needed |
| Voice Features | ✅ Full support | 🔄 Integration needed |
| Theme Support | ✅ 3 themes | ✅ Enhanced themes |
| UI Design | ✅ Functional | ✅ Modern & Professional |
| Responsive | ✅ Basic | ✅ Advanced |
| Animations | ❌ None | ✅ Smooth transitions |

## 🔄 Migration Path

### Phase 1: UI Structure ✅
- [x] Three-column layout implementation
- [x] Top navigation bar
- [x] Enhanced sidebar design
- [x] Modern card interface

### Phase 2: Feature Integration 🔄
- [ ] Authentication system integration
- [ ] Workspace mode functionality
- [ ] Chat interface connection
- [ ] File upload integration

### Phase 3: Advanced Features 📋
- [ ] Voice integration
- [ ] Interview tracking
- [ ] Code execution
- [ ] Resume analysis

### Phase 4: Polish & Optimization 📋
- [ ] Performance optimization
- [ ] Mobile responsiveness
- [ ] Accessibility improvements
- [ ] User testing

## 🤝 Contributing

### Development Setup
1. Fork the repository
2. Create a feature branch
3. Follow the design system guidelines in `.kiro/steering/design-system.md`
4. Test both UI versions
5. Submit a pull request

### Design Guidelines
- Follow the established color palette and typography
- Use the 8px grid system for spacing
- Ensure theme compatibility
- Test responsive behavior

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

### Common Issues
- **API Key Error**: Ensure GROQ_API_KEY is set in .env
- **Import Errors**: Install all requirements with `pip install -r requirements.txt`
- **Port Conflicts**: Use `streamlit run app.py --server.port 8502` for different port

### Getting Help
- Check the `UI_ENHANCEMENT_GUIDE.md` for detailed integration steps
- Review the design system rules in `.kiro/steering/design-system.md`
- Examine the Figma diagrams for visual reference

## 🎉 Acknowledgments

- **Streamlit** - Excellent web app framework
- **Groq** - Fast and reliable AI API
- **Figma** - Design system integration
- **Kiro** - Development environment and tooling

---

**Current Status**: Enhanced UI version running at http://localhost:8501

**Next Steps**: Complete feature integration from original app to enhanced UI version.
