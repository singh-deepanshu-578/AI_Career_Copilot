AI Career Copilot

An AI-powered resume analyzer and career preparation web application built with Python, Flask, SQLAlchemy, and TiDB Cloud. Users can upload their resume (.pdf or .docx) or paste resume text alongside a target job role to receive structured skill extraction, missing skill gap analysis, a tailored learning roadmap, and role-specific interview questions.
Live Demo: ai-career-copilot-sand.vercel.app

Features

• Multi-Format Resume Parsing: Extracts text seamlessly from .pdf (PyPDF2) and .docx (python-docx) files, or accepts direct text input.
• Role-Targeted AI Evaluation: Evaluates candidate skills against a specified target role and returns structured JSON insights:
• Matching Skills relevant to the target role
• Missing Skills to bridge technical gaps
• Actionable Roadmap for upskilling
• Interview Questions tailored to the role and resume
• User Authentication & Session Management: Secure user registration, login, and session-protected routes.
• Persistent Report History: Saves every analysis with its target role in a cloud MySQL (TiDB) database so users can review past evaluations chronologically.

Tech Stack

• Backend: Python, Flask
• Database & ORM: SQLAlchemy, PyMySQL, TiDB Cloud (MySQL-compatible)
• AI & Document Processing: Groq OpenAI-Compatible API, PyPDF2, python-docx
• Frontend: HTML5, CSS3, Jinja2 Templates
• Deployment: Vercel Serverless Python

Project Structure

Show Code
Download diagram SVG

Local Setup & Installation

1. Clone the repository:bash
   git clone https://github.com/singh-deepanshu-578/AI_Career_Copilot.git
   cd AI_Career_Copilot
   Use code with caution.
2. Create and activate a virtual environment:bash
   python -m venv .venv

# Windows

.venv\Scripts\activate

# macOS / Linux

source .venv/bin/activate
Use code with caution. 3. Install dependencies:bash
pip install -r requirements.txt
Use code with caution. 4. Configure environment variables:
Create a .env file in the root directory and add your credentials:env
GROQ_API_KEY=your_groq_api_key
DATABASE_URL=mysql+pymysql://user:password@host:4000/database
SECRET_KEY=your_random_secret_key
Use code with caution. 5. Run the application:bash
python app.py
Use code with caution.
Open http://127.0.0.1:5000 in your browser.

Author

Deepanshu Singh
• LinkedIn: linkedin.com/in/singhdeepanshu578
• GitHub: github.com/singh-deepanshu-578
