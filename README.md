# StudentPulse AI

**AI-Powered Student Career Development & Placement Preparation Platform**

Built strictly to the StudentPulse AI Software Requirements Specification (FR-01 through FR-33, NFR-01 through NFR-16) using modular Flask architecture.

## Key Modules
- **Command Center Dashboard**: Target career role, Career Match Score gauge, Skill Gap Map, 7-day XP & study charts, Focus Timer, and upcoming deadlines.
- **Career Goals, Skill Gap & Interactive Skill Graph**: Target role selection, role comparison, objective skill assessments, and visual career exploration map.
- **Personalized Roadmap**: Monthly, weekly, and daily milestones synced with daily preparation tasks.
- **My Learning Hub**: Central organizer for documents (PDF/DOCX/TXT/MD/images), YouTube playlists, courses, articles, GitHub repos, and coding links.
- **Adaptive Coding & Efficiency Engine (FR-31, FR-32)**: Skill-gap-based problem assignment, runtime/attempt efficiency grading, automated remedial prerequisite assignment, advancement lock, and weighted progress calculation.
- **Interactive Calendar & Activity Monitor (FR-33)**: Month grid scheduling, mock interview sync, and automated daily consistency reminders.
- **AI Career Advisor Chatbot & Mock Interviews**: Context-aware mentor chatbot (floating widget + `/advisor` workspace) and configurable 5–20 question mock interviews with structured reports & comparisons.
- **Resume & GitHub Portfolio Analyzers**: Real PDF (`PyMuPDF`) & DOCX (`python-docx`) text extraction and GitHub REST API integration with transparent limitations.
- **Admin Console & Privacy Controls**: Role-guarded `/admin`, JSON data export, and self-service account deletion.

## Quick Start
```powershell
cd studentpulse_ai
python run.py
```
Then open `http://127.0.0.1:5000`.

### Local Demo Accounts
Demo accounts may be created by the application's seed data for local evaluation. Do not use default demo credentials on a publicly deployed instance; change or disable them before deployment.

### Live LLM API Key (Optional)
StudentPulse AI works immediately using its built-in context-aware Mentor. To enable live Gemini, OpenAI, Groq, or OpenRouter responses:
1. Copy `.env.example` to `.env` and set `GEMINI_API_KEY=...` (or `OPENAI_API_KEY` / `AI_API_KEY`), **or**
2. Paste your API key directly in the UI under **Settings -> AI Provider**.

## Automated Tests
```powershell
cd studentpulse_ai
python -m pytest -v
```


### Environment Setup
1. Create a virtual environment and install dependencies from `requirements.txt`.
2. Copy `.env.example` to `.env`.
3. Set a unique, long `SECRET_KEY` and add API keys only if you use an external AI provider.
4. Keep `.env`, local databases, and uploaded user files private; they are excluded by `.gitignore`.
