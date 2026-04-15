"""
Resume Analyzer Engine - ULTRA-DETAILED AI-powered resume analysis
"""
import json
import ai_handler


def analyze_resume(resume_text, target_role):
    """
    Ultra-detailed resume analysis with comprehensive tech stack roadmap
    """
    if not resume_text or not target_role:
        return create_fallback_analysis(resume_text, target_role)
    
    # MAXIMUM DETAIL prompt - forces AI to be extremely comprehensive
    prompt = f"""You are a WORLD-CLASS TECHNICAL HIRING EXPERT and CAREER COACH with 25+ years of experience at FAANG companies (Facebook/Apple/Amazon/Netflix/Google). You've personally reviewed 50,000+ resumes for {target_role} positions and have placed hundreds of candidates at top tech companies.

RESUME TO ANALYZE (READ EVERY SINGLE WORD):
{resume_text[:5000]}

TARGET ROLE: {target_role}

🎯 YOUR CRITICAL MISSION:
Provide the MOST DETAILED, COMPREHENSIVE, SPECIFIC resume analysis EVER CREATED. This candidate is counting on you to give them EXACTLY what they need to land their dream {target_role} job. DO NOT BE GENERIC. DO NOT BE VAGUE. BE BRUTALLY SPECIFIC.

📋 MANDATORY ANALYSIS REQUIREMENTS:
1. READ AND EXTRACT: Every skill, every project, every technology, every achievement from the resume
2. QUOTE ACTUAL CONTENT: Reference specific phrases, bullet points, and sections from the resume
3. COMPARE WITH 2024 STANDARDS: What do TOP {target_role} candidates have that this resume lacks?
4. BE ULTRA-SPECIFIC: Name exact technologies (with versions), specific courses (with platform names), specific projects (with full tech stacks)
5. PROVIDE ACTIONABLE STEPS: Every suggestion must be implementable TODAY
6. THINK LIKE A HIRING MANAGER: Would YOU interview this candidate? Why or why not?

Return analysis in this EXACT JSON format. FILL EVERY FIELD ACCURATELY:

{{
    "overall_score": <int 0-100>,
    
    "score_breakdown": {{
        "technical_skills": <0-25>,
        "relevant_experience": <0-25>,
        "projects_portfolio": <0-20>,
        "education_certifications": <0-15>,
        "presentation_impact": <0-15>
    }},
    
    "section_ratings": {{
        "summary": {{"score": <int 0-10>, "explanation": "Brief reasoning"}},
        "skills": {{"score": <int 0-10>, "explanation": "Brief reasoning"}},
        "projects": {{"score": <int 0-10>, "explanation": "Brief reasoning"}}
    }},
    "suggestions": {{
        "add": ["Critical missing skill 1", "Critical missing skill 2"],
        "remove": ["Irrelevant item 1"],
        "improve": ["Improvement suggestion 1", "Improvement suggestion 2"]
    }},
    "detailed_roadmap": [
        {{
            "month": "Month 1: Core Fundamentals",
            "overview": "Master key {target_role} concepts",
            "weeks": [
                {{
                    "week": "Week 1",
                    "daily_schedule": {{
                        "Day_1": ["Goal 1", "Goal 2"],
                        "Day_2": ["Goal 1", "Goal 2"],
                        "Day_3": ["Goal 1", "Goal 2"],
                        "Day_4": ["Goal 1", "Goal 2"],
                        "Day_5": ["Goal 1", "Goal 2"],
                        "Day_6": ["Goal 1", "Goal 2"],
                        "Day_7": ["Review", "Practice"]
                    }}
                }},
                {{
                    "week": "Week 2",
                    "daily_schedule": {{
                        "Day_1": ["Goal 1", "Goal 2"],
                        "Day_2": ["Goal 1", "Goal 2"],
                        "Day_3": ["Goal 1", "Goal 2"],
                        "Day_4": ["Goal 1", "Goal 2"],
                        "Day_5": ["Goal 1", "Goal 2"],
                        "Day_6": ["Goal 1", "Goal 2"],
                        "Day_7": ["Review", "Practice"]
                    }}
                }},
                {{
                    "week": "Week 3",
                    "daily_schedule": {{
                        "Day_1": ["Goal 1", "Goal 2"],
                        "Day_2": ["Goal 1", "Goal 2"],
                        "Day_3": ["Goal 1", "Goal 2"],
                        "Day_4": ["Goal 1", "Goal 2"],
                        "Day_5": ["Goal 1", "Goal 2"],
                        "Day_6": ["Goal 1", "Goal 2"],
                        "Day_7": ["Review", "Practice"]
                    }}
                }},
                {{
                    "week": "Week 4",
                    "daily_schedule": {{
                        "Day_1": ["Goal 1", "Goal 2"],
                        "Day_2": ["Goal 1", "Goal 2"],
                        "Day_3": ["Goal 1", "Goal 2"],
                        "Day_4": ["Goal 1", "Goal 2"],
                        "Day_5": ["Goal 1", "Goal 2"],
                        "Day_6": ["Goal 1", "Goal 2"],
                        "Day_7": ["Review", "Practice"]
                    }}
                }}
            ]
        }}
    ]
}}

🚨 CRITICAL REMINDERS:
- BE ULTRA-SPECIFIC: Name exact courses, books, technologies, projects
- QUOTE RESUME CONTENT: Reference actual text from the resume
- PROVIDE NUMBERS: Percentages, metrics, time estimates, problem counts
- BE ACTIONABLE: Every suggestion must be implementable TODAY
- BE HONEST: If resume is weak, say so and explain how to fix it
- THINK {target_role}: Every suggestion must be relevant to this exact role

Return ONLY valid JSON. NO additional text before or after."""

    try:
        # Get AI analysis with longer timeout for detailed response
        response = ai_handler.get_ai_response([
            {"role": "user", "content": prompt}
        ], mode="resume")
        
        # Clean response string of markdown backticks if present
        cleaned_response = response.strip()
        if cleaned_response.startswith('```json'):
            cleaned_response = cleaned_response[7:]
        elif cleaned_response.startswith('```'):
            cleaned_response = cleaned_response[3:]
            
        if cleaned_response.endswith('```'):
            cleaned_response = cleaned_response[:-3]
            
        cleaned_response = cleaned_response.strip()
        
        # Parse JSON response
        try:
            analysis = json.loads(cleaned_response)
            
            # Validate structure
            if not isinstance(analysis.get('overall_score'), (int, float)):
                raise ValueError("Invalid overall_score")
            
            return analysis
            
        except (json.JSONDecodeError, ValueError) as e:
            print(f"JSON parsing error: {e}")
            print(f"AI Response preview: {response[:500]}")
            return create_fallback_analysis(resume_text, target_role)
    
    except Exception as e:
        print(f"Error analyzing resume: {e}")
        return create_fallback_analysis(resume_text, target_role)


def create_fallback_analysis(resume_text, target_role):
    """Create basic analysis when AI fails"""
    return {
        "overall_score": 50,
        "section_ratings": {
            "summary": {"score": 5, "explanation": "Unable to analyze in detail"},
            "skills": {"score": 5, "explanation": "Unable to analyze in detail"},
            "projects": {"score": 5, "explanation": "Unable to analyze in detail"}
        },
        "suggestions": {
            "add": [f"Add relevant {target_role} skills"],
            "remove": ["Remove irrelevant content"],
            "improve": ["Quantify achievements"]
        },
        "skill_roadmap": {
            "month_1_2": {
                "focus": f"Core {target_role} Skills",
                "skills": ["Research required skills"],
                "resources": ["Online courses"]
            }
        }
    }
