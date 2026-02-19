"""
Interview Engine - Handles interview logic, question generation, and feedback
"""
import uuid
from datetime import datetime
import json
import ai_handler

# Interview sessions storage (in-memory, use database in production)
interview_sessions = {}

def generate_interview_questions(role, resume_text=None):
    """Generate 12 role-specific interview questions using AI"""
    try:
        resume_instruction = ""
        resume_context = ""
        
        if resume_text and len(resume_text.strip()) > 50:
            # Limit resume text to avoid token limits
            resume_context = f"\n\nCandidate's Resume:\n{resume_text[:1500]}"
            resume_instruction = "\n- IMPORTANT: Generate questions that reference specific projects, skills, or experiences mentioned in the resume\n- Ask about technologies, companies, or achievements listed in their resume\n- Make questions personal and specific to this candidate's background"
        
        prompt = f"""You are an expert interviewer. Generate exactly 12 interview questions for a {role} position.

Requirements:
- Questions must be SPECIFIC to the {role} role
- Mix of technical skills, experience, and behavioral questions
- Progressive difficulty (start easier, get harder)
- Relevant to current industry standards for {role}
- Questions should be clear and professional{resume_instruction}{resume_context}

Return ONLY a valid JSON array of exactly 12 question strings. No other text.
Example format: ["Question 1?", "Question 2?", ...]
"""
        
        response = ai_handler.get_ai_response([
            {"role": "user", "content": prompt}
        ], mode="interview")
        
        # Try to parse JSON response
        try:
            questions = json.loads(response)
            if isinstance(questions, list) and len(questions) >= 12:
                return questions[:12]
        except json.JSONDecodeError:
            # If AI didn't return valid JSON, extract questions manually
            lines = response.strip().split('\n')
            questions = []
            for line in lines:
                line = line.strip()
                # Remove numbering, quotes, brackets
                line = line.lstrip('0123456789.-) ').strip('"\'[]')
                if line and len(line) > 10 and '?' in line:
                    questions.append(line)
                if len(questions) >= 12:
                    break
            
            if len(questions) >= 12:
                return questions[:12]
        
        # Fallback: generic questions
        return [
            f"Tell me about your experience in {role}.",
            f"What interests you most about the {role} role?",
            f"What are your key strengths for this {role} position?",
            f"Describe a challenging project you've worked on related to {role}.",
            f"How do you stay updated with trends in {role}?",
            f"What tools or technologies are you proficient in for {role}?",
            f"Tell me about a time you solved a difficult problem in your {role} work.",
            f"How do you approach learning new skills required for {role}?",
            f"What would you say sets you apart from other {role} candidates?",
            f"Describe your ideal work environment for a {role} role.",
            f"Where do you see yourself in 3-5 years in your {role} career?",
            f"Why should we hire you for this {role} position?"
        ]
        
    except Exception as e:
        print(f"Error generating questions: {e}")
        # Return generic fallback questions
        return [
            f"Tell me about your background in {role}.",
            f"What motivates you in your {role} work?",
            f"Describe your relevant experience for {role}.",
            f"What are your key skills for this {role} position?",
            f"Tell me about a challenge you've overcome in {role}.",
            f"How do you approach problem-solving in {role}?",
            f"What technologies or tools do you use for {role}?",
            f"Describe a successful project in your {role} experience.",
            f"How do you handle deadlines and pressure in {role}?",
            f"What are your career goals in {role}?",
            f"How do you collaborate with teams in {role} work?",
            f"Why are you interested in this {role} opportunity?"
        ]

def create_interview_session(username, role, resume_text=None):
    """Create a new interview session with AI-generated questions"""
    session_id = str(uuid.uuid4())
    
    # Generate role-specific questions using AI
    questions = generate_interview_questions(role, resume_text)
    
    # Create session
    interview_sessions[session_id] = {
        'username': username,
        'role': role,
        'resume_text': resume_text,
        'questions': questions,
        'current_question_index': 0,
        'answers': [],
        'skipped': [],
        'start_time': datetime.now(),
        'status': 'active'
    }
    
    return session_id, questions[0]

def get_next_question(session_id, answer):
    """Process answer and get next question"""
    if session_id not in interview_sessions:
        return None, "Session not found"
    
    session = interview_sessions[session_id]
    
    # Store the answer (empty string if skipped)
    session['answers'].append({
        'question': session['questions'][session['current_question_index']],
        'answer': answer,
        'timestamp': datetime.now(),
        'skipped': answer == "" or answer.lower() == "skipped"
    })
    
    if answer == "" or answer.lower() == "skipped":
        session['skipped'].append(session['current_question_index'])
    
    # Move to next question
    session['current_question_index'] += 1
    
    # Check if interview is complete
    if session['current_question_index'] >= len(session['questions']):
        return None, "Interview complete"
    
    # Return next question
    next_question = session['questions'][session['current_question_index']]
    return next_question, None

def generate_feedback(session_id, reason):
    """Generate comprehensive feedback for the interview"""
    if session_id not in interview_sessions:
        return None
    
    session = interview_sessions[session_id]
    session['status'] = 'completed'
    session['end_time'] = datetime.now()
    session['end_reason'] = reason
    
    num_answered = len([a for a in session['answers'] if not a.get('skipped', False)])
    num_skipped = len(session.get('skipped', []))
    total_questions = len(session['questions'])
    
    # Handle early termination or no answers
    if num_answered == 0:
        return {
            "overall_score": 0.0,
            "strengths": ["Interview started"],
            "improvements": [
                "Complete the interview to receive proper feedback",
                "Answer questions to demonstrate your skills",
                "Engage with the interview process"
            ],
            "detailed_analysis": f"Interview ended without answering any questions. To receive meaningful feedback, please complete the interview and answer the questions to the best of your ability."
        }
    
    # Handle very few answers (1-3 questions)
    if num_answered < 4:
        return {
            "overall_score": round(num_answered * 0.5, 1),
            "strengths": [
                "Attempted the interview",
                f"Answered {num_answered} question(s)"
            ],
            "improvements": [
                "Complete more questions for comprehensive evaluation",
                "Provide detailed responses to demonstrate expertise",
                "Engage with the full interview process"
            ],
            "detailed_analysis": f"Interview ended after answering only {num_answered} out of {total_questions} questions. To receive a proper evaluation of your skills and experience, please complete the full interview."
        }
    
    # Full AI analysis for 4+ questions
    interview_context = f"""
Role: {session['role']}
Questions Asked: {session['current_question_index'] + 1}
Questions Answered: {num_answered}
Questions Skipped: {num_skipped}
Interview Duration: {(session.get('end_time', datetime.now()) - session['start_time']).seconds // 60} minutes
End Reason: {reason}

Interview Transcript:
"""
    
    for i, qa in enumerate(session['answers'], 1):
        status = " (SKIPPED)" if qa.get('skipped', False) else ""
        interview_context += f"\nQ{i}: {qa['question']}\nA{i}: {qa['answer']}{status}\n"
    
    # Generate AI feedback
    feedback_prompt = f"""
You are an expert interviewer providing comprehensive feedback on a {session['role']} interview.

{interview_context}

Please provide honest, constructive feedback:
1. An overall score out of 10 (be realistic - consider answer quality, depth, and completion rate)
2. 3-5 key strengths demonstrated
3. 3-5 specific areas for improvement
4. A detailed analysis (2-3 paragraphs) covering:
   - Communication skills and clarity
   - Technical depth and knowledge (if applicable)
   - Specific examples from their answers
   - Recommendations for improvement

IMPORTANT: 
- If many questions were skipped, reflect this in a lower score
- Be honest and constructive
- Score should reflect actual performance (not everyone deserves 7-8/10)

Format your response as JSON with keys: overall_score (number), strengths (array), improvements (array), detailed_analysis (string)
"""
    
    try:
        # Get AI feedback
        ai_response = ai_handler.get_ai_response([
            {"role": "user", "content": feedback_prompt}
        ], mode="interview")
        
        # Try to parse as JSON
        try:
            feedback = json.loads(ai_response)
            # Ensure score is reasonable
            if isinstance(feedback.get('overall_score'), (int, float)):
                feedback['overall_score'] = round(float(feedback['overall_score']), 1)
            return feedback
        except:
            # If not valid JSON, create structured feedback from text
            # Adjust score based on completion
            base_score = 5.0 + (num_answered / total_questions) * 3.0
            if num_skipped > 3:
                base_score -= 1.0
            
            return {
                "overall_score": round(base_score, 1),
                "strengths": [
                    f"Completed {num_answered} questions",
                    "Engaged with the interview process",
                    "Demonstrated effort"
                ],
                "improvements": [
                    "Provide more detailed responses" if num_answered < 8 else "Continue building on your strengths",
                    "Complete all questions for better evaluation",
                    "Elaborate on technical details"
                ],
                "detailed_analysis": ai_response[:500] if ai_response else f"Thank you for completing {num_answered} questions in the {session['role']} interview."
            }
        
    except Exception as e:
        print(f"Error generating feedback: {e}")
        # Return default feedback based on completion
        completion_rate = num_answered / total_questions
        score = round(4.0 + (completion_rate * 4.0), 1)
        
        return {
            "overall_score": score,
            "strengths": [
                f"Completed {num_answered} out of {total_questions} questions",
                "Participated in the interview process",
                "Demonstrated interest in the role"
            ],
            "improvements": [
                "Provide more comprehensive answers",
                "Complete all interview questions",
                "Elaborate with specific examples"
            ],
            "detailed_analysis": f"Thank you for completing the {session['role']} interview. You answered {num_answered} questions. To improve your interview performance, focus on providing detailed, specific examples and completing all questions."
        }

def get_session(session_id):
    """Get interview session by ID"""
    return interview_sessions.get(session_id)

def delete_session(session_id):
    """Delete interview session"""
    if session_id in interview_sessions:
        del interview_sessions[session_id]
