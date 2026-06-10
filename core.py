import re
import os

def extract_text(path: str) -> str:
    """Extract text from a resume file. Minimal support: .txt only."""
    ext = os.path.splitext(path)[1].lower()
    if ext == '.txt':
        with open(path, 'r', encoding='utf-8', errors='ignore') as f:
            return f.read()
    raise ValueError('Only .txt resumes are supported in this minimal scaffold')


def extract_contacts(text: str) -> dict:
    emails = re.findall(r'[\w\.-]+@[\w\.-]+', text)
    phones = re.findall(r'\+?\d[\d\s\-\(\)]{6,}\d', text)
    phones = [re.sub(r'\s+','',p) for p in phones]
    return {'emails': list(dict.fromkeys(emails)), 'phones': list(dict.fromkeys(phones))}


def analyze_text(text: str, keywords: list[str] | None = None) -> dict:
    """Analyze resume text and return a simple score and matches.

    Score is percentage of keywords present from the list.
    """
    if keywords is None:
        keywords = ['python','machine learning','data','sql','aws','docker','tensorflow','keras','react']
    text_lower = text.lower()
    matches = [k for k in keywords if k.lower() in text_lower]
    score = int(100 * len(matches) / len(keywords)) if keywords else 0
    contacts = extract_contacts(text)
    return {'score': score, 'matches': matches, 'contacts': contacts}
