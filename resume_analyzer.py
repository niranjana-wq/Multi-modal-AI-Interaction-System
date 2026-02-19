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

Return analysis in this EXACT JSON format. FILL EVERY FIELD WITH MAXIMUM DETAIL:

{{
    "overall_score": <0-100, be realistic>,
    
    "score_breakdown": {{
        "technical_skills": <0-25, score based on tech stack depth>,
        "relevant_experience": <0-25, score based on role-specific experience>,
        "projects_portfolio": <0-20, score based on project quality and relevance>,
        "education_certifications": <0-15, score based on credentials>,
        "presentation_impact": <0-15, score based on how well resume is written>
    }},
    
    "section_ratings": {{
        "summary": {{
            "score": <0-10>,
            "explanation": "DETAILED 200+ WORD ANALYSIS: 1) Quote the EXACT summary from resume. 2) Is it compelling? Does it grab attention in 10 seconds? 3) Does it use power words and quantify achievements? 4) What specific improvements are needed? 5) Provide a REWRITTEN version that would impress hiring managers. Be specific about what's weak and what's strong."
        }},
        "skills": {{
            "score": <0-10>,
            "explanation": "COMPREHENSIVE 300+ WORD ANALYSIS: 1) LIST EVERY SINGLE SKILL found in the resume (be exhaustive). 2) Compare with the COMPLETE tech stack required for {target_role} in 2024. 3) Identify 10-15 CRITICAL missing technologies with specific versions/frameworks. 4) Identify outdated technologies that hurt the resume. 5) Rate proficiency levels if mentioned. 6) Suggest specific skill groupings (e.g., 'Programming Languages', 'ML Frameworks', 'Cloud Platforms'). Be extremely detailed."
        }},
        "projects": {{
            "score": <0-10>,
            "explanation": "IN-DEPTH 300+ WORD ANALYSIS: 1) ANALYZE EACH PROJECT individually - what's the tech stack? What problem does it solve? Is it impressive for {target_role}? 2) Do projects demonstrate REAL competencies or just tutorials? 3) Are projects quantified with metrics (users, performance, scale)? 4) What 5-7 SPECIFIC impressive projects are missing? Provide exact project ideas with full tech stacks. 5) How can existing projects be improved? Be brutally honest and specific."
        }}
    }},
    
    "tech_stack_analysis": {{
        "current_technologies": [
            "List EVERY SINGLE technology, tool, framework, language found in resume",
            "Include proficiency levels if mentioned",
            "Group by category: Languages, Frameworks, Databases, Cloud, DevOps, etc.",
            "Be exhaustive - aim for 20-30+ technologies if they're in the resume"
        ],
        "required_core_stack": [
            "Technology 1: Python 3.10+ (NumPy, Pandas, Scikit-learn, Matplotlib) - CRITICAL for data manipulation",
            "Technology 2: SQL & Databases (PostgreSQL/MySQL with query optimization, indexing) - ESSENTIAL for data access",
            "Technology 3: Git/GitHub (branching, PR reviews, CI/CD with GitHub Actions) - MANDATORY for collaboration",
            "Technology 4: [Specific to {target_role}] - Explain WHY it's critical",
            "Technology 5: [Specific to {target_role}] - Explain impact on hiring",
            "List 15-20 SPECIFIC core technologies for {target_role} with exact versions and why each matters"
        ],
        "missing_critical": [
            "CRITICAL GAP #1: [Specific tech] - This is found in 95% of {target_role} job postings. Without it, resume gets auto-rejected",
            "CRITICAL GAP #2: [Specific tech] - Top companies require this. Missing it reduces interview chances by 60%",
            "CRITICAL GAP #3: [Specific tech] - Industry standard since 2023. Shows candidate is not up-to-date",
            "List 8-12 critical missing technologies with SPECIFIC impact on hiring chances"
        ],
        "advanced_nice_to_have": [
            "DIFFERENTIATOR #1: Kubernetes + Docker for ML deployment - Only 20% of candidates have this, would stand out",
            "DIFFERENTIATOR #2: [Specific advanced tech] - Shows senior-level thinking",
            "List 7-10 advanced technologies that would make candidate TOP 10% of applicants"
        ],
        "outdated_to_remove": [
            "REMOVE: [Specific outdated tech found in resume] - No longer used in industry, makes candidate look outdated",
            "List any technologies from resume that hurt credibility"
        ]
    }},
    
    "suggestions": {{
        "add": [
            "ADD #1: TensorFlow 2.x or PyTorch 2.0 experience - CRITICAL. 92% of ML Engineer job postings require deep learning frameworks. Build 3 projects: image classification, NLP sentiment analysis, recommendation system",
            "ADD #2: Cloud ML deployment (AWS SageMaker OR GCP AI Platform OR Azure ML) - ESSENTIAL. Show you can deploy models to production, not just build them locally. Create end-to-end pipeline project",
            "ADD #3: Docker containerization + Kubernetes basics - IMPORTANT. Modern ML engineering requires deployment skills. Containerize all your ML projects",
            "ADD #4: MLOps tools (MLflow for experiment tracking, Airflow for pipelines, Prometheus for monitoring) - DIFFERENTIATOR. Shows production ML experience",
            "ADD #5: Specific project: 'Real-time Fraud Detection System using Apache Kafka + TensorFlow + Docker deployed on AWS with 99.5% uptime' - This type of project shows end-to-end skills",
            "ADD #6: Quantified achievements: Change 'Built ML model' to 'Built ensemble ML model (XGBoost + Random Forest) that improved fraud detection accuracy from 87% to 94%, saving company $2M annually'",
            "ADD #7: [Specific certification]: AWS Certified Machine Learning - Specialty OR Google Professional ML Engineer - Validates skills, gets past HR filters",
            "ADD #8: GitHub profile with 5+ impressive projects, clean README files, proper documentation - Hiring managers WILL check this",
            "ADD #9: [Role-specific skill with exact implementation]",
            "ADD #10: [Role-specific skill with exact implementation]",
            "List 15-20 ULTRA-SPECIFIC additions with EXACT technologies, WHY they matter, and HOW to implement"
        ],
        "remove": [
            "REMOVE #1: [Quote specific outdated tech from resume] - This technology is deprecated. Using it signals you're not keeping up with industry",
            "REMOVE #2: [Quote specific irrelevant experience] - This doesn't relate to {target_role} and wastes precious resume space",
            "REMOVE #3: Vague statements like 'Worked on ML projects' - Replace with specific, quantified achievements",
            "List 6-10 specific items to remove with exact quotes from resume and reasons"
        ],
        "improve": [
            "IMPROVE #1: BEFORE: 'Developed machine learning models' → AFTER: 'Developed and deployed 7 production ML models (Random Forest, XGBoost, Neural Networks) serving 2M+ daily predictions with 95%+ accuracy and <100ms latency using Python, TensorFlow, and AWS SageMaker'",
            "IMPROVE #2: BEFORE: 'Worked with data' → AFTER: 'Processed and analyzed 50TB+ of user behavior data using PySpark and SQL, built ETL pipelines reducing processing time from 6 hours to 45 minutes'",
            "IMPROVE #3: Add GitHub link prominently with 5+ impressive projects showcasing {target_role} skills. Each project must have: clean code, documentation, deployed demo, tech stack clearly listed",
            "IMPROVE #4: Restructure ALL experience bullets to follow: ACTION VERB + WHAT YOU BUILT + TECHNOLOGIES USED + QUANTIFIED IMPACT. Example: 'Architected real-time recommendation engine using Apache Kafka, Redis, and TensorFlow that increased click-through rate by 35% for 10M+ users'",
            "IMPROVE #5: [Specific improvement with before/after]",
            "List 10-15 specific improvements with BEFORE/AFTER examples from actual resume content"
        ]
    }},
    
    "detailed_roadmap": {{
        "month_1": {{
            "focus": "Foundation: Master {target_role} Core Technologies & Build First Projects",
            "week_1_2": {{
                "learning_goals": [
                    "GOAL 1: Master Python ecosystem for {target_role} - NumPy (array operations, broadcasting), Pandas (DataFrames, data cleaning, feature engineering), Matplotlib/Seaborn (data visualization)",
                    "GOAL 2: Understand fundamental algorithms and data structures relevant to {target_role}",
                    "GOAL 3: Learn Git/GitHub workflow - branching, commits, pull requests, code reviews",
                    "GOAL 4: [Role-specific fundamental goal]"
                ],
                "technologies": [
                    "Python 3.10+ with focus on: NumPy 1.24+, Pandas 2.0+, Matplotlib 3.7+, Jupyter Notebooks",
                    "Git 2.40+ and GitHub (understand: branches, merges, conflicts, PR reviews)",
                    "VS Code or PyCharm with Python extensions, linting, debugging",
                    "[3-5 more role-specific technologies with versions]"
                ],
                "resources": [
                    "COURSE: 'Python for Data Science and Machine Learning Bootcamp' by Jose Portilla (Udemy, 25 hours) - Complete sections 1-10 on NumPy, Pandas, Matplotlib",
                    "BOOK: 'Python Data Science Handbook' by Jake VanderPlas - Read chapters 2-4, do all exercises",
                    "PRACTICE: LeetCode 'Pandas' track - Complete all 30 problems to master data manipulation",
                    "DOCUMENTATION: Official NumPy docs - Read 'Absolute Basics' and 'Array Programming' sections",
                    "[List 5-8 SPECIFIC resources with exact names, platforms, and which sections to complete]"
                ],
                "projects": [
                    "PROJECT 1: Exploratory Data Analysis Dashboard - Use Kaggle Titanic dataset, clean data (handle missing values, outliers), create 10+ visualizations, document insights in Jupyter notebook, push to GitHub with detailed README. Tech: Python, Pandas, Matplotlib, Seaborn, Jupyter",
                    "PROJECT 2: Data Cleaning Pipeline - Build automated pipeline for messy real-world dataset, handle missing data, detect outliers, feature engineering. Tech: Python, Pandas, NumPy",
                    "[2-3 more SPECIFIC projects with exact tech stacks and deliverables]"
                ],
                "daily_schedule": "MORNING (2 hours): Watch course videos and take notes | AFTERNOON (1.5 hours): Hands-on coding practice, implement examples | EVENING (1 hour): LeetCode problems or documentation reading | WEEKEND: 4-6 hours on projects",
                "success_metrics": "By end of week 2: Complete 30 Pandas problems, finish 2 projects on GitHub, understand NumPy broadcasting"
            }},
            "week_3_4": {{
                "learning_goals": [
                    "GOAL 1: Implement core {target_role} algorithms from scratch (understand the math and code)",
                    "GOAL 2: Master primary framework/library for {target_role}",
                    "GOAL 3: Learn model evaluation, validation, and debugging techniques",
                    "GOAL 4: [Role-specific intermediate goal]"
                ],
                "technologies": [
                    "[Primary framework for role with version] (e.g., Scikit-learn 1.3+, TensorFlow 2.15+, React 18+)",
                    "[Secondary tools] (e.g., Model evaluation metrics, Testing frameworks)",
                    "[3-5 more specific technologies]"
                ],
                "resources": [
                    "COURSE: [Specific course name] ([Platform]) - Complete sections X-Y",
                    "DOCUMENTATION: [Official docs] - Read User Guide sections 1-5",
                    "PRACTICE: [Specific practice platform] - Complete [specific track/problems]",
                    "[List 5-8 SPECIFIC resources]"
                ],
                "projects": [
                    "PROJECT 3: [Detailed project name and description with full tech stack, expected outcomes, and metrics]",
                    "PROJECT 4: [Detailed project with tech stack]",
                    "[2-3 projects with exact specifications]"
                ],
                "daily_schedule": "MORNING (1.5 hours): Theory and implementation | AFTERNOON (2 hours): Project work | EVENING (1 hour): Practice problems or competitions | WEEKEND: 5-7 hours on major project",
                "success_metrics": "By end of week 4: [Specific measurable outcomes]"
            }}
        }},
        "month_2": {{
            "focus": "Intermediate: Advanced Techniques & Production-Ready Projects",
            "week_1_2": {{
                "learning_goals": ["[4-5 specific intermediate goals]"],
                "technologies": ["[6-8 specific intermediate technologies with versions]"],
                "resources": ["[6-8 specific courses, books, docs with exact sections]"],
                "projects": ["[2-3 intermediate projects with full tech stacks and metrics]"],
                "daily_schedule": "[Specific time breakdown]",
                "success_metrics": "[Measurable outcomes]"
            }},
            "week_3_4": {{
                "learning_goals": ["[4-5 specific goals]"],
                "technologies": ["[6-8 specific technologies]"],
                "resources": ["[6-8 specific resources]"],
                "projects": ["[2-3 projects]"],
                "daily_schedule": "[Time breakdown]",
                "success_metrics": "[Outcomes]"
            }}
        }},
        "month_3_4": {{
            "focus": "Advanced: Production Systems, Deployment & Best Practices",
            "detailed_skills": [
                "[Skill 1 with specific tools/frameworks]",
                "[Skill 2 with specific tools/frameworks]",
                "[List 8-10 advanced skills with exact technologies]"
            ],
            "resources": [
                "COURSE: [Exact course name and platform]",
                "BOOK: [Exact book name and chapters]",
                "CERTIFICATION: [Specific certification to pursue]",
                "[List 6-8 specific resources]"
            ],
            "projects": [
                "CAPSTONE PROJECT: [Detailed end-to-end project]",
                "  - Component 1: [Specific implementation with tech]",
                "  - Component 2: [Specific implementation]",
                "  - Tech Stack: [Complete list of 10-15 technologies]",
                "  - Deliverables: [Specific outcomes and metrics]"
            ],
            "daily_schedule": "[Specific time breakdown with focus areas]"
        }},
        "month_5_6": {{
            "focus": "Expert: System Design, Interview Prep & Portfolio Polish",
            "detailed_skills": ["[8-10 expert-level skills]"],
            "resources": ["[6-8 advanced resources]"],
            "projects": ["[2-3 portfolio-worthy projects]"],
            "interview_prep": [
                "TECHNICAL: [Specific prep with problem counts]",
                "SYSTEM DESIGN: [Specific practice areas]",
                "BEHAVIORAL: [Specific preparation]",
                "[5-7 specific interview prep activities]"
            ],
            "daily_schedule": "[Time breakdown focused on interview prep]"
        }}
    }},
    
    "competitive_analysis": {{
        "current_level": "HONEST ASSESSMENT: Based on this resume, candidate is [Junior/Mid/Senior] level {target_role}. Compared to other candidates, this resume is in the [X]th percentile. [Detailed explanation of why]",
        "strengths": [
            "STRENGTH #1: [Quote specific achievement from resume] - This is impressive because [detailed explanation]",
            "STRENGTH #2: [Specific strength with evidence]",
            "[List 5-7 real, specific strengths from actual resume]"
        ],
        "weaknesses": [
            "CRITICAL WEAKNESS #1: [Specific gap] - This prevents getting interviews at [company tier] because [detailed reason]. Fix by [specific action]",
            "CRITICAL WEAKNESS #2: [Specific gap with impact]",
            "[List 5-7 real weaknesses with specific impact]"
        ],
        "market_readiness": {{
            "ready_for": ["Startups (Series A-B)", "Mid-tier tech companies", "[Specific company tiers with reasoning]"],
            "not_ready_for": ["FAANG companies - Missing [specific skills]", "Senior roles - Lacks [specific experience]"],
            "timeline_to_ready": "REALISTIC TIMELINE: [X] months of focused effort. Month 1-2: [specific focus]. Month 3-4: [specific focus]. By month [X], should be ready for [company tier]"
        }}
    }},
    
    "action_plan": {{
        "immediate_actions": [
            "THIS WEEK - ACTION 1: Rewrite resume summary using template provided above (3 hours)",
            "THIS WEEK - ACTION 2: Start [specific course], commit 10 hours this week to sections 1-5",
            "THIS WEEKEND - ACTION 3: Build [specific project] and push to GitHub with README (8 hours)",
            "[List 7-10 immediate actions with time estimates and specific deliverables]"
        ],
        "30_day_goals": [
            "GOAL 1: Complete [specific course] and build 3 projects with [technologies]",
            "GOAL 2: Earn [specific certification]",
            "GOAL 3: [Specific measurable goal]",
            "[5-7 specific 30-day goals]"
        ],
        "90_day_goals": [
            "GOAL 1: Portfolio with 7+ impressive projects, all deployed with live demos",
            "GOAL 2: Apply to 100+ {target_role} positions at target companies",
            "GOAL 3: [Specific goal]",
            "[5-7 specific 90-day goals]"
        ]
    }}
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
        
        # Parse JSON response
        try:
            analysis = json.loads(response)
            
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
