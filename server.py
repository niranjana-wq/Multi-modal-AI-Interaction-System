"""
Flask server for AI Chatbot
"""
from flask import Flask, render_template, request, jsonify, session
from flask_cors import CORS
from werkzeug.utils import secure_filename
import os
from datetime import timedelta
import auth
import ai_handler
import interview_engine
import code_executor

app = Flask(__name__)
app.secret_key = os.urandom(24)
app.config['SESSION_TYPE'] = 'filesystem'
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(days=7)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
CORS(app)

# Create uploads folder if it doesn't exist
if not os.path.exists(app.config['UPLOAD_FOLDER']):
    os.makedirs(app.config['UPLOAD_FOLDER'])

# Allowed file extensions
ALLOWED_EXTENSIONS = {'txt', 'pdf', 'doc', 'docx', 'png', 'jpg', 'jpeg'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def extract_text_from_file(filepath):
    """Extract text from uploaded files"""
    ext = filepath.rsplit('.', 1)[1].lower()
    
    if ext == 'txt':
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            return f.read()
    elif ext == 'pdf':
        try:
            import PyPDF2
            with open(filepath, 'rb') as f:
                reader = PyPDF2.PdfReader(f)
                text = ''
                for page in reader.pages:
                    text += page.extract_text() + '\n'
                return text
        except:
            return "[Could not extract text from PDF]"
    elif ext in ['doc', 'docx']:
        try:
            import docx
            doc = docx.Document(filepath)
            return '\n'.join([para.text for para in doc.paragraphs])
        except:
            return "[Could not extract text from Word document]"
    elif ext in ['png', 'jpg', 'jpeg']:
        return "[Image file attached - visual analysis not yet supported]"
    else:
        return "[Unsupported file type]"

# In-memory session storage (replace with database in production)
user_sessions = {}

@app.route('/')
def index():
    """Serve the main page"""
    return render_template('index.html')

@app.route('/api/auth/register', methods=['POST'])
def register():
    """Register a new user"""
    try:
        data = request.json
        username = data.get('username', '').strip()
        password = data.get('password', '')
        
        if not username or not password:
            return jsonify({'success': False, 'message': 'Username and password are required'}), 400
        
        if len(password) < 6:
            return jsonify({'success': False, 'message': 'Password must be at least 6 characters'}), 400
        
        if auth.register_user(username, password):
            return jsonify({'success': True, 'message': 'Account created successfully'})
        else:
            return jsonify({'success': False, 'message': 'Username already exists'}), 400
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/auth/login', methods=['POST'])
def login():
    """Authenticate user"""
    try:
        data = request.json
        username = data.get('username', '').strip()
        password = data.get('password', '')
        
        if not username or not password:
            return jsonify({'success': False, 'message': 'Username and password are required'}), 400
        
        if auth.authenticate_user(username, password):
            session['username'] = username
            session.permanent = True
            
            # Initialize user session
            if username not in user_sessions:
                user_sessions[username] = {
                    'general': [],
                    'interview': [],
                    'code': [],
                    'resume': [],
                    'history': []
                }
            
            return jsonify({
                'success': True, 
                'message': 'Login successful',
                'username': username
            })
        else:
            return jsonify({'success': False, 'message': 'Invalid credentials'}), 401
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/auth/logout', methods=['POST'])
def logout():
    """Logout user"""
    session.pop('username', None)
    return jsonify({'success': True, 'message': 'Logged out successfully'})

@app.route('/api/auth/check', methods=['GET'])
def check_auth():
    """Check if user is authenticated"""
    username = session.get('username')
    if username:
        return jsonify({'authenticated': True, 'username': username})
    return jsonify({'authenticated': False})

@app.route('/api/chat', methods=['POST'])
def chat():
    """Handle chat messages with optional file attachments"""
    try:
        username = session.get('username')
        if not username:
            return jsonify({'success': False, 'message': 'Not authenticated'}), 401
        
        # Handle both JSON and FormData
        if request.is_json:
            data = request.json
            message = data.get('message', '').strip()
            mode = data.get('mode', 'general')
            file_content = None
        else:
            # FormData with file
            message = request.form.get('message', '').strip()
            mode = request.form.get('mode', 'general')
            file_content = None
            
            if 'file' in request.files:
                file = request.files['file']
                if file and file.filename and allowed_file(file.filename):
                    filename = secure_filename(file.filename)
                    filepath = os.path.join(app.config['UPLOAD_FOLDER'], f"{username}_{filename}")
                    file.save(filepath)
                    file_content = extract_text_from_file(filepath)
                    # Clean up file after extraction
                    try:
                        os.remove(filepath)
                    except:
                        pass
        
        if not message:
            return jsonify({'success': False, 'message': 'Message is required'}), 400
        
        # Get user's conversation history for this mode
        if username not in user_sessions:
            user_sessions[username] = {
                'general': [],
                'interview': [],
                'code': [],
                'resume': [],
                'history': []
            }
        
        # Prepare message with file content if available
        user_message = message
        if file_content:
            user_message = f"{message}\n\n[File Content]:\n{file_content}"
        
        # Add user message to history
        user_sessions[username][mode].append({
            'role': 'user',
            'content': user_message
        })
        
        # Get AI response
        response = ai_handler.get_ai_response(
            user_sessions[username][mode],
            mode
        )
        
        # Add AI response to history
        user_sessions[username][mode].append({
            'role': 'assistant',
            'content': response
        })
        
        # Update conversation history
        history_item = message[:50] + '...' if len(message) > 50 else message
        if history_item not in user_sessions[username]['history']:
            user_sessions[username]['history'].append(history_item)
            # Keep only last 20 items
            user_sessions[username]['history'] = user_sessions[username]['history'][-20:]
        
        return jsonify({
            'success': True,
            'response': response,
            'messages': user_sessions[username][mode]
        })
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/messages/<mode>', methods=['GET'])
def get_messages(mode):
    """Get messages for a specific mode"""
    try:
        username = session.get('username')
        if not username:
            return jsonify({'success': False, 'message': 'Not authenticated'}), 401
        
        if username not in user_sessions:
            return jsonify({'success': True, 'messages': []})
        
        messages = user_sessions[username].get(mode, [])
        return jsonify({'success': True, 'messages': messages})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/history', methods=['GET'])
def get_history():
    """Get conversation history"""
    try:
        username = session.get('username')
        if not username:
            return jsonify({'success': False, 'message': 'Not authenticated'}), 401
        
        if username not in user_sessions:
            return jsonify({'success': True, 'history': []})
        
        history = user_sessions[username].get('history', [])
        return jsonify({'success': True, 'history': history})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/clear/<mode>', methods=['POST'])
def clear_session(mode):
    """Clear session for a specific mode"""
    try:
        username = session.get('username')
        if not username:
            return jsonify({'success': False, 'message': 'Not authenticated'}), 401
        
        if username in user_sessions and mode in user_sessions[username]:
            user_sessions[username][mode] = []
        
        return jsonify({'success': True, 'message': 'Session cleared'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

# Interview Endpoints

@app.route('/api/interview/start', methods=['POST'])
def start_interview():
    """Start a new interview session"""
    try:
        username = session.get('username')
        if not username:
            return jsonify({'success': False, 'message': 'Not authenticated'}), 401
        
        # Get role from form data
        role = request.form.get('role', 'Software Engineer')
        
        # Handle resume upload if provided
        resume_text = None
        if 'resume' in request.files:
            file = request.files['resume']
            if file and file.filename and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], f"{username}_resume_{filename}")
                file.save(filepath)
                resume_text = extract_text_from_file(filepath)
                # Clean up file
                try:
                    os.remove(filepath)
                except:
                    pass
        
        # Check resume compatibility if resume was uploaded
        if resume_text:
            import resume_analyzer
            is_compatible, message, suggestions = resume_checker.check_resume_compatibility(role, resume_text)
            
            if not is_compatible:
                return jsonify({
                    'success': False,
                    'compatible': False,
                    'message': message,
                    'suggestions': suggestions,
                    'redirect': 'resume'  # Suggest going to Resume Assistant
                })
        
        # Create interview session
        session_id, first_question = interview_engine.create_interview_session(
            username, role, resume_text
        )
        
        return jsonify({
            'success': True,
            'session_id': session_id,
            'first_question': first_question
        })
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/interview/answer', methods=['POST'])
def submit_answer():
    """Submit answer and get next question"""
    try:
        username = session.get('username')
        if not username:
            return jsonify({'success': False, 'message': 'Not authenticated'}), 401
        
        data = request.json
        session_id = data.get('session_id')
        answer = data.get('answer', '').strip()
        question_number = data.get('question_number', 0)
        
        if not session_id or not answer:
            return jsonify({'success': False, 'message': 'Missing required fields'}), 400
        
        # Get next question
        next_question, error = interview_engine.get_next_question(session_id, answer)
        
        if error:
            return jsonify({
                'success': True,
                'completed': True,
                'message': error
            })
        
        return jsonify({
            'success': True,
            'next_question': next_question,
            'question_number': question_number + 1,
            'total_questions': 12
        })
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/interview/end', methods=['POST'])
def end_interview():
    """End interview and generate feedback"""
    try:
        username = session.get('username')
        if not username:
            return jsonify({'success': False, 'message': 'Not authenticated'}), 401
        
        data = request.json
        session_id = data.get('session_id')
        reason = data.get('reason', 'manual')
        
        if not session_id:
            return jsonify({'success': False, 'message': 'Session ID required'}), 400
        
        # Generate feedback
        feedback = interview_engine.generate_feedback(session_id, reason)
        
        if not feedback:
            return jsonify({'success': False, 'message': 'Session not found'}), 404
        
        return jsonify({
            'success': True,
            'feedback': feedback
        })
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

# Resume Analyzer Endpoint

@app.route('/api/resume/analyze', methods=['POST'])
def analyze_resume_endpoint():
    """Analyze resume against target role"""
    try:
        username = session.get('username')
        if not username:
            return jsonify({'success': False, 'message': 'Not authenticated'}), 401
        
        # Get target role
        target_role = request.form.get('role', 'Software Engineer')
        
        # Handle resume upload
        if 'resume' not in request.files:
            return jsonify({'success': False, 'message': 'No resume file provided'}), 400
        
        file = request.files['resume']
        if not file or not file.filename or not allowed_file(file.filename):
            return jsonify({'success': False, 'message': 'Invalid file format'}), 400
        
        # Save and extract text
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], f"{username}_analyze_{filename}")
        file.save(filepath)
        resume_text = extract_text_from_file(filepath)
        
        # Clean up file
        try:
            os.remove(filepath)
        except:
            pass
        
        # Analyze resume
        import resume_analyzer
        analysis = resume_analyzer.analyze_resume(resume_text, target_role)
        
        return jsonify({
            'success': True,
            'analysis': analysis,
            'role': target_role
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

# Code Laboratory Endpoint
app.add_url_rule('/api/code/execute', 'execute_code', code_executor.execute_code, methods=['POST'])

if __name__ == '__main__':
    print("🚀 Starting AI Chatbot Server...")
    print("📍 Server running at: http://localhost:5000")
    print("🔧 Press Ctrl+C to stop")
    app.run(debug=True, host='0.0.0.0', port=5000)
