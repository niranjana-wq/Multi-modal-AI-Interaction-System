"""
Code execution endpoint using Judge0 API
"""
import os
import json
import base64
import time
import requests
from flask import request, jsonify, session
import ai_handler

# Language ID mapping for Judge0 API
LANGUAGE_IDS = {
    'python': 71,      # Python 3.8.1
    'javascript': 63,  # JavaScript (Node.js 12.14.0)
    'java': 62,        # Java (OpenJDK 13.0.1)
    'cpp': 54,         # C++ (GCC 9.2.0)
    'c': 50,           # C (GCC 9.2.0)
    'csharp': 51,      # C# (Mono 6.6.0.161)
    'go': 60,          # Go (1.13.5)
    'rust': 73,        # Rust (1.40.0)
    'ruby': 72,        # Ruby (2.7.0)
    'php': 68,         # PHP (7.4.1)
    'typescript': 74,  # TypeScript (3.7.4)
    'kotlin': 78,      # Kotlin (1.3.70)
    'swift': 83        # Swift (5.2.3)
}

# Judge0 API configuration
JUDGE0_API_URL = "https://judge0-ce.p.rapidapi.com/submissions"
JUDGE0_API_KEY = os.getenv("RAPIDAPI_KEY", "")  # Get from .env file
JUDGE0_API_HOST = "judge0-ce.p.rapidapi.com"



def execute_code():
    """Execute code using Judge0 API"""
    try:
        username = session.get('username')
        if not username:
            return jsonify({'success': False, 'message': 'Not authenticated'}), 401
        
        data = request.json
        code = data.get('code', '')
        language = data.get('language', 'python')
        stdin = data.get('input', '')
        
        if not code:
            return jsonify({'success': False, 'message': 'No code provided'}), 400
        
        # Get language ID
        language_id = LANGUAGE_IDS.get(language.lower())
        if not language_id:
            return jsonify({'success': False, 'message': f'Unsupported language: {language}'}), 400
        
        # Check if API key is configured
        if not JUDGE0_API_KEY:
            # Fallback: Use AI to simulate execution (for demo purposes)
            return simulate_code_execution(code, language, stdin)
        
        # Prepare submission
        submission_data = {
            "source_code": base64.b64encode(code.encode()).decode(),
            "language_id": language_id,
            "stdin": base64.b64encode(stdin.encode()).decode() if stdin else ""
        }
        
        headers = {
            "content-type": "application/json",
            "X-RapidAPI-Key": JUDGE0_API_KEY,
            "X-RapidAPI-Host": JUDGE0_API_HOST
        }
        
        # Submit code for execution
        response = requests.post(
            f"{JUDGE0_API_URL}?base64_encoded=true&wait=true",
            json=submission_data,
            headers=headers,
            timeout=10
        )
        
        if response.status_code != 201 and response.status_code != 200:
            return jsonify({
                'success': False,
                'message': f'Execution failed: {response.text}'
            }), 500
        
        result = response.json()
        
        # Decode output
        stdout = base64.b64decode(result.get('stdout', '')).decode() if result.get('stdout') else ''
        stderr = base64.b64decode(result.get('stderr', '')).decode() if result.get('stderr') else ''
        compile_output = base64.b64decode(result.get('compile_output', '')).decode() if result.get('compile_output') else ''
        
        # Prepare response
        output = stdout if stdout else (stderr if stderr else compile_output)
        status = result.get('status', {}).get('description', 'Unknown')
        
        return jsonify({
            'success': True,
            'output': output,
            'status': status,
            'time': result.get('time', '0'),
            'memory': result.get('memory', '0')
        })
        
    except requests.Timeout:
        return jsonify({'success': False, 'message': 'Execution timeout'}), 408
    except Exception as e:
        print(f"Code execution error: {e}")
        return jsonify({'success': False, 'message': str(e)}), 500


def simulate_code_execution(code, language, stdin):
    """Fallback: Simulate code execution using AI (when Judge0 API key not configured)"""
    try:
        prompt = f"""You are a code execution simulator. Execute this {language} code and return ONLY the output.

Code:
```{language}
{code}
```

Input (stdin):
{stdin if stdin else '(no input)'}

Return ONLY what would be printed to stdout. Do not include explanations or code blocks."""

        output = ai_handler.get_ai_response([
            {"role": "user", "content": prompt}
        ], mode="code")
        
        return jsonify({
            'success': True,
            'output': output,
            'status': 'Simulated (Configure RAPIDAPI_KEY for real execution)',
            'time': 'N/A',
            'memory': 'N/A'
        })
    except Exception as e:
        return jsonify({'success': False, 'message': f'Simulation failed: {str(e)}'}), 500


