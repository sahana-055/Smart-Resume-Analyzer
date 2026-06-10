# Smart Resume Analyzer

Smart Resume Analyzer — Streamlit web app scaffold

Run locally:

```bash
pip install -r requirements.txt
streamlit run app.py
```

Features included in this scaffold:
- Landing page and Dashboard UI (Streamlit)
- Resume upload (PDF/DOCX/TXT) and preview
- Basic ATS scoring, skill gap analysis
- AI suggestion stubs and interview prep generator
- SQLite storage for analyses

Extend by integrating real AI APIs (Gemini, OpenAI) and PDF parsing improvements.

## Frontend and GitHub Pages

The React frontend lives in `frontend/` and builds to the repository root `docs/` folder. To prepare the site for GitHub Pages:

1. Open `frontend/`
2. Run `npm install`
3. Run `npm run build`
4. Push the repository and configure GitHub Pages to serve from the `docs/` folder on the main branch.
