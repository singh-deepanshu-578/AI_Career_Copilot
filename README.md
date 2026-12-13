# AI Career Copilot

An AI-powered resume analyzer and career preparation web application built with **Python**, **Flask**, **SQLAlchemy**, and **TiDB Cloud**. Users can upload their resume (`.pdf` or `.docx`) or paste resume text alongside a target job role to receive structured skill extraction, missing skill gap analysis, a tailored learning roadmap, and role-specific interview questions.

**Live Demo:** [ai-career-copilot-sand.vercel.app](https://ai-career-copilot-sand.vercel.app)

---

## Features

- **Multi-Format Resume Parsing:** Extracts text seamlessly from `.pdf` (`PyPDF2`) and `.docx` (`python-docx`) files, or accepts direct text input.
- **Role-Targeted AI Evaluation:** Evaluates candidate skills against a specified target role and returns structured JSON insights:
  - **Matching Skills** relevant to the target role
  - **Missing Skills** to bridge technical gaps
  - **Actionable Roadmap** for upskilling
  - **Interview Questions** tailored to the role and resume
- **User Authentication & Session Management:** Secure user registration, login, and session-protected routes.
- **Persistent Report History:** Saves every analysis with its target role in a cloud MySQL (**TiDB**) database so users can review past evaluations chronologically.

---

## Tech Stack

- **Backend:** Python, Flask
- **Database & ORM:** SQLAlchemy, PyMySQL, TiDB Cloud (MySQL-compatible)
- **AI & Document Processing:** Groq OpenAI-Compatible API, PyPDF2, python-docx
- **Frontend:** HTML5, CSS3, Jinja2 Templates
- **Deployment:** Vercel Serverless Python

---

## Project Structure

```text
AI_Career_Copilot/
├── app.py              # Flask routes, authentication, file parsing, and session logic
├── ai.py               # AI prompt pipeline and structured JSON response parser
├── db.py               # SQLAlchemy engine and TiDB SSL session configuration
├── models.py           # User and Reports database models
├── requirements.txt    # Python dependencies
├── vercel.json         # Vercel serverless routing configuration
├── static/
│   └── style.css       # Application styling, navbar, auth cards, and sticky footer
└── templates/
    ├── base.html       # Base layout with navigation bar and footer
    ├── login.html      # User login page
    ├── signup.html     # User registration page
    ├── dashboard.html  # Resume upload and analysis dashboard
    └── history.html    # Saved analysis history view
```

---

## Local Setup & Installation

1. **Clone the repository:**

   ```bash
   git clone https://github.com
   cd AI_Career_Copilot
   ```

2. **Create and activate a virtual environment:**

   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS / Linux
   source .venv/bin/activate
   ```

3. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**
   Create a `.env` file in the root directory and add your credentials:

   ```env
   GROQ_API_KEY=your_groq_api_key
   DATABASE_URL=mysql+pymysql://user:password@host:4000/database
   SECRET_KEY=your_random_secret_key
   ```

5. **Run the application:**
   ```bash
   python app.py
   ```
   Open `http://127.0.0.1:5000` in your browser.

---

## Author

**Deepanshu Singh**

- LinkedIn: [https://www.linkedin.com/in/singhdeepanshu578](https://www.linkedin.com/in/singhdeepanshu578)
- GitHub: [https://github.com/singh-deepanshu-578](https://github.com/singh-deepanshu-578)
- Portfolio: [https://singh-deepanshu-578.github.io/Portfolio/](https://singh-deepanshu-578.github.io/Portfolio/)
