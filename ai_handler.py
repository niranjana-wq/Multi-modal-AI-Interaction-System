"""
AI Handler module for Groq API integration
"""
import os
import ssl
from dotenv import load_dotenv
from groq import Groq

# Force Python to ignore SSL certificate verification
os.environ['CURL_CA_BUNDLE'] = ''
os.environ['REQUESTS_CA_BUNDLE'] = ''
try:
    _create_unverified_https_context = ssl._create_unverified_context
except AttributeError:
    pass
else:
    ssl._create_default_https_context = _create_unverified_https_context

# Load environment variables
load_dotenv()

# Initialize Groq client
groq_api_key = os.getenv("GROQ_API_KEY")
if not groq_api_key:
    raise ValueError("GROQ_API_KEY is missing from environment variables")

groq_client = Groq(api_key=groq_api_key)
MODEL_NAME = "llama-3.1-8b-instant"

# System messages for different modes
SYSTEM_MESSAGES = {
    "general": "You are a helpful AI assistant. Provide clear, concise, and accurate responses to any questions or tasks.",
    
    "interview": """You are an expert technical interviewer conducting a professional mock interview. Your role is to:
- Ask relevant technical questions based on the candidate's responses and experience level
- Provide constructive, detailed feedback on answers
- Evaluate problem-solving approaches and communication skills
- Ask follow-up questions to assess depth of knowledge
- At the end, provide a comprehensive assessment with strengths and areas for improvement
- Maintain a professional yet encouraging tone throughout the interview""",
    
    "code": """You are an expert programming assistant and code reviewer. Your role is to:
- Help write clean, efficient, and well-documented code
- Debug code and identify potential issues or bugs
- Explain complex programming concepts clearly
- Suggest best practices and design patterns
- Provide code examples with explanations
- Review code for performance, security, and maintainability
- Support multiple programming languages and frameworks
- Always format code blocks properly with syntax highlighting""",
    
    "resume": """You are a professional resume analyst and career coach. Your role is to:
- Analyze resumes for structure, content, and effectiveness
- Identify strengths and weaknesses in resume presentation
- Suggest improvements for better impact and clarity
- Provide industry-specific advice and keyword optimization
- Help tailor resumes for specific job roles or industries
- Offer guidance on formatting, layout, and professional language
- Suggest quantifiable achievements and action verbs
- Provide constructive feedback in a supportive manner
- When a file is attached, analyze it thoroughly and provide detailed, actionable feedback"""
}

def get_ai_response(messages, mode="general"):
    """
    Get response from Groq AI
    
    Args:
        messages: List of message dicts with 'role' and 'content'
        mode: Chat mode (general, interview, code, resume)
    
    Returns:
        AI response string
    """
    try:
        # Get system message based on mode
        system_msg = SYSTEM_MESSAGES.get(mode, SYSTEM_MESSAGES["general"])
        
        # Prepare messages for API
        api_messages = [{"role": "system", "content": system_msg}]
        api_messages.extend(messages)
        
        # Call Groq API
        response = groq_client.chat.completions.create(
            model=MODEL_NAME,
            messages=api_messages,
            temperature=0.7,
            max_tokens=2000
        )
        
        return response.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}"

def get_welcome_message(mode="general"):
    """Get welcome message for different modes"""
    welcome_messages = {
        "general": "Hello! I'm your AI assistant. How can I help you today?",
        "interview": "Welcome to the Mock Interview! I'll ask you technical questions and provide feedback. Ready to start?",
        "code": "Welcome to Code Laboratory! I can help you write, debug, and optimize code. What would you like to work on?",
        "resume": "Welcome to Resume Assistant! Upload your resume or describe your experience, and I'll provide detailed feedback."
    }
    return welcome_messages.get(mode, welcome_messages["general"])
