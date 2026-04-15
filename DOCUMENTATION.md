# 🤖 Multi-Modal AI Interaction System — Full Documentation

> **Version**: 1.0 | **Stack**: Flask · Groq (LLaMA 3.1) · Judge0 · Vanilla JS/CSS  
> **Author**: Niranjana | **Architecture**: REST API backend + Single-Page Application frontend

---

## Table of Contents

1. [Project Overview](#1-project-overview)
2. [Architecture](#2-architecture)
3. [Project Structure](#3-project-structure)
4. [Setup & Installation](#4-setup--installation)
5. [Environment Variables](#5-environment-variables)
6. [Backend Modules](#6-backend-modules)
   - [server.py — Flask Application](#61-serverpy--flask-application)
   - [ai_handler.py — AI/LLM Integration](#62-ai_handlerpy--aillm-integration)
   - [auth.py — Authentication](#63-authpy--authentication)
   - [interview_engine.py — Interview Agent](#64-interview_enginepy--interview-agent)
   - [resume_analyzer.py — Resume Analysis Engine](#65-resume_analyzerpy--resume-analysis-engine)
   - [code_executor.py — Code Execution](#66-code_executorpy--code-execution)
7. [REST API Reference](#7-rest-api-reference)
8. [Frontend Modules](#8-frontend-modules)
9. [Data Flow Diagrams](#9-data-flow-diagrams)
10. [Known Limitations & Future Work](#10-known-limitations--future-work)

---

## 1. Project Overview

The **Multi-Modal AI Interaction System** is a full-stack web application offering four AI-powered workspaces in a single interface:

| Workspace | Description |
|---|---|
| 💬 **General Chat** | Freeform conversation with an AI assistant |
| 🎤 **Mock Interview** | AI-conducted technical interviews with scoring and feedback |
| 🧪 **Code Laboratory** | In-browser code editor with real execution via Judge0 API |
| 📄 **Resume Assistant** | Upload-and-analyze resume against a target role with roadmaps |

All workspaces are accessible via a single-page application (SPA) served by a **Flask** backend, using **Groq's LLaMA 3.1 8B Instant** as the underlying language model.

---

## 2. Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                        Browser (SPA)                                │
│  ┌───────────┐ ┌────────────┐ ┌─────────────┐ ┌──────────────────┐ │
│  │ app.js    │ │interview.js│ │code_lab.js  │ │resume_analyzer.js│ │
│  │(General)  │ │(Interview) │ │(Code Lab)   │ │(Resume)          │ │
│  └─────┬─────┘ └─────┬──────┘ └──────┬──────┘ └────────┬─────────┘ │
└────────┼─────────────┼───────────────┼─────────────────┼───────────┘
         │             │               │                 │
         └─────────────┴───────────────┴─────────────────┘
                               │ HTTP/JSON REST API
                               ▼
┌──────────────────────────────────────────────────────────────────────┐
│                     Flask Server (server.py)                         │
│    ┌──────────┐  ┌────────────────┐  ┌───────────┐  ┌────────────┐  │
│    │  auth.py │  │interview_engine│  │resume_    │  │code_       │  │
│    │          │  │.py             │  │analyzer.py│  │executor.py │  │
│    └──────────┘  └────────────────┘  └───────────┘  └────────────┘  │
│                          │                │              │           │
│                          └────────────────┴──────────────┘          │
│                                      │                               │
│                              ai_handler.py                           │
└──────────────────────────────────────┼───────────────────────────────┘
                                       │
           ┌───────────────────────────┴─────────────────┐
           │                                             │
    ┌──────▼──────┐                              ┌──────▼──────┐
    │  Groq API   │                              │ Judge0 API  │
    │ (LLaMA 3.1) │                              │(Code Runner)│
    └─────────────┘                              └─────────────┘
```

**Key design decisions:**
- In-memory `user_sessions` dict stores per-user conversation history (per mode). Suitable for single-server dev; replace with Redis/PostgreSQL in production.
- `users.json` file stores hashed (SHA-256) credentials. Replace with a proper database in production.
- File uploads are extracted, used temporarily, and immediately deleted — no persistent file storage.

---

## 3. Project Structure

```
Chatbot/
├── server.py              # Flask app — routes, session management, file handling
├── ai_handler.py          # Groq LLM integration, system prompts, mode routing
├── auth.py                # User registration, login, password hashing
├── interview_engine.py    # Interview session lifecycle, question gen, feedback
├── resume_analyzer.py     # Resume analysis engine with detailed AI prompts
├── code_executor.py       # Judge0 API integration + AI simulation fallback
├── gemini.py              # Legacy Streamlit prototype (not part of main app)
├── chatgpt.py             # Legacy script (not part of main app)
│
├── templates/
│   ├── index.html                 # Main SPA shell (43KB — all 4 workspace UIs)
│   └── test_resume_analyzer.html  # Standalone resume test page
│
├── static/
│   ├── css/
│   │   ├── style.css              # Global styles, sidebar, theme, auth modals
│   │   ├── interview.css          # Interview workspace styles
│   │   ├── code_lab.css           # Code editor + terminal styles
│   │   └── resume_analyzer.css    # Resume analysis result card styles
│   └── js/
│       ├── app.js                 # Core app logic: auth, navigation, general chat
│       ├── interview.js           # Interview flow, timer, answer submission, feedback
│       ├── code_lab.js            # Monaco editor init, code execution, AI assist
│       └── resume_analyzer.js     # Resume upload, analysis display, roadmap render
│
├── uploads/               # Temp directory for file processing (auto-cleaned)
├── users.json             # Persisted user credentials (hashed)
├── .env                   # Environment variables (GROQ_API_KEY, RAPIDAPI_KEY)
├── requirements.txt       # Python dependencies
└── *.md                   # Various enhancement/changelog docs
```

---

## 4. Setup & Installation

### Prerequisites
- Python 3.10+
- Node.js is **not required** (frontend is plain HTML/CSS/JS)
- A [Groq API key](https://console.groq.com) (free tier available)
- *(Optional)* A [RapidAPI key](https://rapidapi.com/judge0-official/api/judge0-ce) for real code execution

### Step-by-Step

```bash
# 1. Clone the repository
git clone <repo-url>
cd Chatbot

# 2. Create and activate virtual environment
python -m venv .venv
.venv\Scripts\activate          # Windows
source .venv/bin/activate        # macOS/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment variables
copy .env.example .env          # Windows
cp .env.example .env            # macOS/Linux
# Then edit .env and fill in your API keys (see section 5)

# 5. Run the server
python server.py
# → Server starts at http://localhost:5000
```

---

## 5. Environment Variables

Create a `.env` file in the project root:

```env
# Required — Groq LLM API key
GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxxxxxxxxxx

# Optional — RapidAPI key for Judge0 real code execution
# Without this, code execution falls back to AI simulation
RAPIDAPI_KEY=your_rapidapi_key_here
```

| Variable | Required | Description |
|---|---|---|
| `GROQ_API_KEY` | ✅ Yes | Authenticates with Groq's API. App will crash on startup without this. |
| `RAPIDAPI_KEY` | ⚠️ Optional | Enables real code execution. If omitted, AI simulates output. |

---

## 6. Backend Modules

### 6.1 `server.py` — Flask Application

The central HTTP server. All routes are defined here.

**Configuration:**

| Setting | Value | Description |
|---|---|---|
| `SECRET_KEY` | `os.urandom(24)` | Regenerates on restart — sessions are cleared on server restart |
| `SESSION_LIFETIME` | 7 days | Flask session cookie lifetime |
| `UPLOAD_FOLDER` | `./uploads/` | Temp directory for uploaded files |
| `MAX_CONTENT_LENGTH` | 16 MB | Max file upload size |
| `ALLOWED_EXTENSIONS` | `txt, pdf, doc, docx, png, jpg, jpeg` | Accepted upload types |

**In-memory session store:**

```python
user_sessions = {
    "username": {
        "general":   [...],   # Chat history for general mode
        "interview": [...],   # Chat history for interview mode
        "code":      [...],   # Chat history for code mode
        "resume":    [...],   # Chat history for resume mode
        "history":   [...]    # Last 20 conversation snippets
    }
}
```

> ⚠️ **Note**: This is reset every time the server restarts. Use a database for production.

**File extraction support:**

| Extension | Library | Notes |
|---|---|---|
| `.txt` | Built-in | UTF-8 with error fallback |
| `.pdf` | `PyPDF2` | Extracts text from all pages |
| `.doc`/`.docx` | `python-docx` | Reads paragraph text |
| `.png`/`.jpg`/`.jpeg` | — | Placeholder message (visual AI not implemented) |

---

### 6.2 `ai_handler.py` — AI/LLM Integration

The single point of contact with the Groq LLM API. All modules call through this.

**Model:** `llama-3.1-8b-instant`  
**Provider:** Groq Cloud

**System prompts by mode:**

| Mode | System Persona |
|---|---|
| `general` | Helpful general-purpose AI assistant |
| `interview` | Expert technical interviewer — evaluates answers, asks follow-ups |
| `code` | Senior programming assistant — writes, debugs, and reviews code |
| `resume` | Professional resume analyst and career coach |

**Core function:**

```python
def get_ai_response(messages: list[dict], mode: str = "general") -> str:
    """
    Sends [system_prompt + conversation_history] to Groq API.
    
    Args:
        messages: List of {"role": "user"|"assistant", "content": str}
        mode:     One of "general", "interview", "code", "resume"
    
    Returns:
        AI response string, or "Error: ..." on failure
    
    Config:
        temperature=0.7   (balanced creativity/accuracy)
        max_tokens=2000   (sufficient for detailed analysis)
    """
```

> ⚠️ **SSL Note**: The module disables SSL certificate verification globally via `ssl._create_unverified_context`. This is a workaround for corporate proxy environments — remove in production for security.

---

### 6.3 `auth.py` — Authentication

Handles user registration, login, and credential management.

**Storage:** `users.json` flat file  
**Password hashing:** SHA-256 (via `hashlib`)

**Functions:**

| Function | Signature | Description |
|---|---|---|
| `register_user` | `(username, password) → bool` | Registers new user; returns `False` if username already exists |
| `authenticate_user` | `(username, password) → bool` | Validates credentials against stored hash |
| `hash_password` | `(password) → str` | SHA-256 hex digest |
| `load_users` | `() → dict` | Reads `users.json`; returns `{}` on missing file |
| `save_users` | `(users: dict) → bool` | Persists users dict to `users.json` |
| `get_user_info` | `(username) → dict | None` | Returns `{username, created_at}` |

**User record format in `users.json`:**
```json
{
  "alice": {
    "password": "<sha256_hex>",
    "created_at": "2026-02-27T00:00:00.000000"
  }
}
```

> ⚠️ **Security Note**: SHA-256 without salt is not production-safe. Use `bcrypt` or `argon2` with unique salts for real deployments.

---

### 6.4 `interview_engine.py` — Interview Agent

Manages the complete lifecycle of an AI-conducted mock interview session.

**Session storage:** In-memory `interview_sessions` dict (keyed by UUID)

**Session object schema:**

```python
interview_sessions[session_id] = {
    "username":              str,        # Owning user
    "role":                  str,        # Target job role (e.g. "Software Engineer")
    "resume_text":           str | None, # Uploaded resume content (optional)
    "questions":             list[str],  # 12 AI-generated questions
    "current_question_index": int,       # Pointer to current question (0–11)
    "answers":               list[dict], # [{question, answer, timestamp, skipped}]
    "skipped":               list[int],  # Indices of skipped questions
    "start_time":            datetime,
    "status":                "active" | "completed",
    "end_time":              datetime,   # Set on completion
    "end_reason":            str         # "manual", "completed", etc.
}
```

**Key functions:**

#### `generate_interview_questions(role, resume_text=None) → list[str]`
- Prompts LLM to produce exactly **12 role-specific questions** as a JSON array
- If `resume_text` is provided (>50 chars), questions reference specific resume content (projects, skills, companies)
- Progressive difficulty: starts easier, increases difficulty
- Falls back to generic role-based questions if LLM JSON parsing fails

#### `create_interview_session(username, role, resume_text=None) → (session_id, first_question)`
- Generates UUID session identifier
- Calls `generate_interview_questions`
- Stores session; returns `(session_id, questions[0])`

#### `get_next_question(session_id, answer) → (next_question | None, error | None)`
- Records the current answer (marks as skipped if empty or `"skipped"`)
- Advances `current_question_index`
- Returns `(None, "Interview complete")` when all 12 questions answered

#### `generate_feedback(session_id, reason) → dict`
Generates a scored evaluation. Output schema:

```python
{
    "overall_score":   float,        # 0–10
    "strengths":       list[str],    # 3–5 strength points
    "improvements":    list[str],    # 3–5 improvement areas
    "detailed_analysis": str         # 2–3 paragraph narrative
}
```

**Feedback tiers based on completion:**

| Answers Given | Behavior |
|---|---|
| 0 | Returns zero-score with "complete the interview" message |
| 1–3 | Returns partial score (0.5 × answers), generic feedback |
| 4–12 | Full AI analysis with transcript, scored by LLM |

**Score calculation fallback** (when LLM returns non-JSON):
```
base_score = 5.0 + (num_answered / 12) × 3.0
if num_skipped > 3: base_score -= 1.0
```

---

### 6.5 `resume_analyzer.py` — Resume Analysis Engine

Produces a deeply detailed AI-powered resume analysis and career roadmap.

**Core function:** `analyze_resume(resume_text, target_role) → dict`

**AI Prompt Strategy:**
- The prompt adopts the persona of a "25+ year FAANG hiring expert"
- Instructs LLM to quote actual resume content, name specific technologies with versions, and provide before/after improvement examples
- First 5,000 characters of resume are sent to the LLM

**Output schema (all fields):**

```python
{
    "overall_score": int,               # 0–100

    "score_breakdown": {
        "technical_skills":       int,  # /25
        "relevant_experience":    int,  # /25
        "projects_portfolio":     int,  # /20
        "education_certifications": int,# /15
        "presentation_impact":    int   # /15
    },

    "section_ratings": {
        "summary":  {"score": int, "explanation": str},
        "skills":   {"score": int, "explanation": str},
        "projects": {"score": int, "explanation": str}
    },

    "tech_stack_analysis": {
        "current_technologies": list[str],    # Technologies found in resume
        "required_core_stack":  list[str],    # What the role demands
        "missing_critical":     list[str],    # Gaps that block hiring
        "advanced_nice_to_have": list[str],   # Differentiators
        "outdated_to_remove":   list[str]     # Hurts credibility
    },

    "suggestions": {
        "add":     list[str],   # Specific additions with rationale
        "remove":  list[str],   # Items to cut with explanation
        "improve": list[str]    # Before/after rewrites
    },

    "detailed_roadmap": {
        "month_1":   { "focus", "week_1_2": {...}, "week_3_4": {...} },
        "month_2":   { "focus", "week_1_2": {...}, "week_3_4": {...} },
        "month_3_4": { "focus", "detailed_skills", "resources", "projects" },
        "month_5_6": { "focus", "detailed_skills", "resources", "interview_prep" }
    },

    "competitive_analysis": {
        "current_level":    str,
        "strengths":        list[str],
        "weaknesses":       list[str],
        "market_readiness": {
            "ready_for":         list[str],
            "not_ready_for":     list[str],
            "timeline_to_ready": str
        }
    },

    "action_plan": {
        "immediate_actions": list[str],  # This-week actions with time estimates
        "30_day_goals":      list[str],
        "90_day_goals":      list[str]
    }
}
```

**Fallback behavior:** If LLM returns invalid JSON, `create_fallback_analysis()` returns a minimal 50-score analysis with generic suggestions.

---

### 6.6 `code_executor.py` — Code Execution

Executes code via the **Judge0 CE API** (remote sandbox). Falls back to AI-simulated execution when no API key is configured.

**Supported Languages:**

| Language | Judge0 ID | Version |
|---|---|---|
| Python | 71 | 3.8.1 |
| JavaScript | 63 | Node.js 12.14.0 |
| Java | 62 | OpenJDK 13.0.1 |
| C++ | 54 | GCC 9.2.0 |
| C | 50 | GCC 9.2.0 |
| C# | 51 | Mono 6.6.0 |
| Go | 60 | 1.13.5 |
| Rust | 73 | 1.40.0 |
| Ruby | 72 | 2.7.0 |
| PHP | 68 | 7.4.1 |
| TypeScript | 74 | 3.7.4 |
| Kotlin | 78 | 1.3.70 |
| Swift | 83 | 5.2.3 |

**Execution flow:**

```
POST /api/code/execute
        │
        ├── [No RAPIDAPI_KEY] → simulate_code_execution()
        │       └── Sends code to LLM: "simulate stdout output only"
        │
        └── [RAPIDAPI_KEY set] → Judge0 API
                ├── Base64-encode source_code + stdin
                ├── POST to judge0-ce.p.rapidapi.com/submissions?wait=true
                ├── Decode stdout / stderr / compile_output from response
                └── Return {output, status, time, memory}
```

**Request payload:**
```json
{
  "code":     "print('hello')",
  "language": "python",
  "input":    "optional stdin"
}
```

**Response:**
```json
{
  "success": true,
  "output":  "hello\n",
  "status":  "Accepted",
  "time":    "0.021",
  "memory":  "8888"
}
```

---

## 7. REST API Reference

All endpoints require an active session (login first via `/api/auth/login`) unless noted.

### Authentication

| Method | Endpoint | Auth | Description |
|---|---|---|---|
| `POST` | `/api/auth/register` | ❌ | Register new user |
| `POST` | `/api/auth/login` | ❌ | Login; sets session cookie |
| `POST` | `/api/auth/logout` | ✅ | Clears session |
| `GET` | `/api/auth/check` | ❌ | Returns `{authenticated, username}` |

**Register / Login body:**
```json
{ "username": "alice", "password": "secret123" }
```

---

### Chat

| Method | Endpoint | Auth | Description |
|---|---|---|---|
| `POST` | `/api/chat` | ✅ | Send message; get AI response |
| `GET` | `/api/messages/<mode>` | ✅ | Get conversation history for a mode |
| `GET` | `/api/history` | ✅ | Get last 20 conversation snippets |
| `POST` | `/api/clear/<mode>` | ✅ | Clear conversation history for a mode |

**Chat request (JSON):**
```json
{
  "message": "Explain quicksort",
  "mode": "general"
}
```

**Chat request (FormData with file):**
```
message=<text>, mode=<mode>, file=<upload>
```

Valid `mode` values: `general`, `interview`, `code`, `resume`

---

### Interview

| Method | Endpoint | Auth | Description |
|---|---|---|---|
| `POST` | `/api/interview/start` | ✅ | Start interview; returns session_id + first question |
| `POST` | `/api/interview/answer` | ✅ | Submit answer; get next question |
| `POST` | `/api/interview/end` | ✅ | End interview; get scored feedback |

**Start interview (FormData):**
```
role=<string>, resume=<file (optional)>
```

**Response:**
```json
{
  "success": true,
  "session_id": "uuid-string",
  "first_question": "Tell me about your experience with..."
}
```

**Submit answer:**
```json
{
  "session_id": "uuid-string",
  "answer": "I have 3 years of experience...",
  "question_number": 0
}
```

**Response:**
```json
{
  "success": true,
  "next_question": "Describe a challenging project...",
  "question_number": 1,
  "total_questions": 12
}
```

**End interview:**
```json
{ "session_id": "uuid-string", "reason": "manual" }
```

---

### Resume Analysis

| Method | Endpoint | Auth | Description |
|---|---|---|---|
| `POST` | `/api/resume/analyze` | ✅ | Upload resume, get full analysis JSON |

**Request (FormData):**
```
role=<target role>, resume=<file>
```

---

### Code Execution

| Method | Endpoint | Auth | Description |
|---|---|---|---|
| `POST` | `/api/code/execute` | ✅ | Execute code snippet |

**Request:**
```json
{
  "code":     "source code string",
  "language": "python",
  "input":    "optional stdin"
}
```

---

## 8. Frontend Modules

### `app.js` — Core Application
- **Auth flow**: Login/register forms, session persistence via `localStorage`
- **Workspace navigation**: Shows/hides workspace panels via CSS class toggling
- **General chat**: Message send/receive, markdown rendering, file attachment
- **History sidebar**: Loads and displays the last 20 conversation snippets

### `interview.js` — Interview Workspace
- **Setup UI**: Role input, resume upload, drag-and-drop file handling
- **Interview flow**: Renders questions one at a time, handles Skip button
- **Timer**: Counts elapsed time, shown in the interview header
- **Feedback display**: Renders score circle, strengths, improvements, and analysis paragraph
- **Early termination**: "End Interview" button triggers feedback generation mid-session

### `code_lab.js` — Code Laboratory
- **Monaco Editor**: Microsoft's VS Code editor embedded in the browser
- **Language selector**: Dropdown changes Monaco syntax highlighting and submission language
- **Run button**: POSTs code + stdin to `/api/code/execute`
- **Output terminal**: Displays stdout, stderr, status, execution time, memory
- **AI Assist**: Separate panel to ask AI about the code

### `resume_analyzer.js` — Resume Assistant
- **Upload form**: Role selector + file picker (PDF/DOC/TXT)
- **Analysis display**: Renders overall score, score breakdown bars, section ratings
- **Tech stack cards**: Current technologies, required stack, critical gaps, differentiators
- **Suggestions**: Tabbed panels for Add / Remove / Improve
- **Roadmap**: Month-by-month learning plan with weekly breakdowns
- **Action plan**: Immediate, 30-day, and 90-day goal lists

---

## 9. Data Flow Diagrams

### Interview Session Flow

```
User                    server.py              interview_engine.py       ai_handler.py
 │                          │                         │                      │
 │──POST /interview/start──►│                         │                      │
 │     {role, resume}       │──create_interview_session()──►                 │
 │                          │                         │──generate_questions()►│
 │                          │                         │◄──12 questions────────│
 │◄──{session_id, Q1}───────│◄────────(session_id, Q1)│                      │
 │                          │                         │                      │
 │──POST /interview/answer─►│                         │                      │
 │     {session_id, answer} │──get_next_question()────►│                      │
 │◄──{next_question}────────│◄──(Q2, None)────────────│                      │
 │   (repeat × 11)          │                         │                      │
 │                          │                         │                      │
 │──POST /interview/end────►│                         │                      │
 │     {session_id}         │──generate_feedback()────►│                      │
 │                          │                         │──feedback_prompt()───►│
 │                          │                         │◄──JSON feedback───────│
 │◄──{feedback JSON}────────│◄────────feedback─────────│                      │
```

### Resume Analysis Flow

```
User                 server.py           resume_analyzer.py       ai_handler.py
 │                       │                      │                      │
 │──POST /resume/analyze►│                      │                      │
 │  {role, file}         │──extract_text()      │                      │
 │                       │──analyze_resume()──► │                      │
 │                       │                      │──get_ai_response()──►│
 │                       │                      │  (5000 char prompt)  │
 │                       │                      │◄──JSON analysis──────│
 │◄──{analysis JSON}─────│◄─────analysis────────│                      │
```

---

## 10. Known Limitations & Future Work

### Current Limitations

| Area | Limitation | Recommended Fix |
|---|---|---|
| **Auth** | SHA-256 without salt | Use `bcrypt` or `argon2-cffi` |
| **Session storage** | In-memory `user_sessions` dict | Use Redis or PostgreSQL |
| **User storage** | Flat `users.json` file | Use a proper database (SQLite, PostgreSQL) |
| **SSL** | Global SSL verification disabled | Remove SSL bypass; configure proper certificates |
| **File uploads** | Images not analyzed | Integrate a vision model (e.g., Gemini Vision or GPT-4o) |
| **Secret key** | Regenerated on restart | Set a fixed `SECRET_KEY` in `.env` |
| **Code execution** | AI simulation is inaccurate | Always configure `RAPIDAPI_KEY` for Judge0 |
| **Interview session** | No persistence across server restart | Store sessions in database |
| **Max tokens** | Capped at 2000 for all modes | Increase for resume analysis (needs ~4000) |

### Suggested Future Features

- [ ] **Persistent history** — Database-backed conversation storage
- [ ] **Voice input** — Microphone support for interviews
- [ ] **PDF export** — Download resume analysis as a formatted PDF
- [ ] **Multi-model support** — Switch between Groq, OpenAI, Gemini per mode
- [ ] **Interview recording replay** — Re-read past interview transcripts
- [ ] **Admin dashboard** — User management and analytics
- [ ] **Resume version control** — Track and compare resume iterations
- [ ] **Live collaborative coding** — Multi-user code sessions

---

*Documentation generated on 2026-02-27. Last codebase review: all 6 Python modules + 4 JS modules + 4 CSS files + 2 HTML templates.*
