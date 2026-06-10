import re
import json
from .core import extract_contacts

# Minimal AI stubs — replace with real ML or API calls (Gemini API, OpenAI, etc.)

COMMON_KEYWORDS = ['python','sql','aws','docker','kubernetes','react','node','machine learning','tensorflow']
JOB_ROLES = [
    {'role':'Data Scientist','keywords':['python','machine learning','tensorflow','pandas']},
    {'role':'Backend Engineer','keywords':['python','django','flask','sql']},
    {'role':'DevOps Engineer','keywords':['aws','docker','kubernetes','terraform']},
    {'role':'Frontend Engineer','keywords':['react','javascript','css','html']}
]


def analyze_resume(text: str) -> dict:
    text_lower = text.lower()
    skills = [k for k in COMMON_KEYWORDS if k in text_lower]
    missing = [k for k in COMMON_KEYWORDS if k not in text_lower]
    recommended = missing[:5]
    # simple scoring heuristics
    ats_score = min(100, 40 + 15 * len(skills))
    breakdown = {
        'Formatting': 80,
        'Keywords': min(100, 20 * len(skills)),
        'Skills': min(100, 20 * len(skills)),
        'Experience': 70,
        'Education': 60
    }
    contacts = extract_contacts(text)
    return {
        'ats_score': ats_score,
        'breakdown': breakdown,
        'skills': skills,
        'missing_skills': missing,
        'recommended_skills': recommended,
        'contacts': contacts
    }


def suggest_improvements(text: str) -> list:
    suggestions = []
    if len(text.splitlines()) < 20:
        suggestions.append('Expand your experience details with measurable outcomes.')
    # action verbs
    suggestions.append('Use stronger action verbs like "Led", "Improved", "Designed".')
    suggestions.append('Add keywords from the job description to improve ATS match.')
    return suggestions


def match_jobs(text: str) -> list:
    text_lower = text.lower()
    results = []
    for job in JOB_ROLES:
        matches = sum(1 for k in job['keywords'] if k in text_lower)
        pct = int(100 * matches / max(1, len(job['keywords'])))
        results.append({'role': job['role'], 'match': pct})
    results.sort(key=lambda x: x['match'], reverse=True)
    return results


def generate_interview_questions(text: str) -> dict:
    return {
        'technical': [
            'Explain a recent project where you used Python for data processing.',
            'Describe how you would optimize a slow SQL query.'
        ],
        'hr': [
            'Tell me about a time you had a conflict with a teammate and how you resolved it.'
        ],
        'behavioral': [
            'Describe a challenging problem you solved and the impact it had.'
        ]
    }


def career_roadmap(text: str, dream_role: str | None = None) -> dict:
    return {
        'timeline': '6-12 months',
        'path': [
            'Learn core skills: Python, SQL',
            'Complete 2-3 projects showcasing relevant skills',
            'Obtain a certification or take a specialized course'
        ]
    }


def generate_report(analysis: dict) -> bytes:
    # For minimal scaffold, return JSON bytes. Replace with PDF generation later.
    return json.dumps(analysis, indent=2).encode('utf-8')
