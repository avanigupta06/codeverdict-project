# CodeVerdict ⚖️

An AI-powered Online Judge platform where students can practice coding problems, execute solutions in real-time, and receive intelligent guidance — making competitive programming more interactive and beginner-friendly.

🌐 **Live Demo:** [codeverdict.space](https://codeverdict.space)

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Environment Variables](#environment-variables)
- [Docker Setup](#docker-setup)
- [AI Guide System](#ai-guide-system)
- [Role-Based Access](#role-based-access)
- [Contributing](#contributing)

---

## Overview

Most online judges only tell you **Accepted** or **Wrong Answer** — they don't help you understand *why*. CodeVerdict bridges that gap by combining a full code evaluation engine with an AI assistant that guides users through hints, approach explanations, mistake detection, and code reviews.

---

## Features

### 🔥 Problem Management
- Problems with descriptions, input/output formats, tags, and difficulty levels
- Visible sample test cases + hidden test cases for strict evaluation

### ⚡ Code Execution Engine
Supports **Python**, **C**, and **C++** via subprocess-based execution.

| Verdict | Description |
|---|---|
| Accepted | All hidden test cases passed |
| Wrong Answer | Output mismatch |
| Compile Error | Code failed to compile |
| Runtime Error | Crash during execution |
| Time Limit Exceeded | Execution exceeded allowed time |

### 🔄 Run vs Submit
- **Run** — Execute against custom input; result not saved
- **Submit** — Execute against hidden test cases; verdict saved to database

### 🤖 AI Guide (Powered by Groq / LLaMA)
Five AI assistance modes available on every problem:

| Action | Description |
|---|---|
| 💡 Hint | A small nudge in the right direction (≤ 50 words) |
| 🧠 Approach | Optimal strategy with time complexity (no spoilers) |
| ❌ Mistake Detection | Identifies specific bugs in your code |
| ✨ Feedback | Readability and optimization suggestions |
| 📊 Full Review | Judge-style evaluation: Incorrect / Inefficient / Needs Improvement / Optimal |

### 💬 Discussion Forum
- Post questions linked to specific problems
- Comment on posts for peer-to-peer learning

### 📊 User Dashboard
- Problems solved count
- Total submissions
- Full submission history

### 🔐 Role-Based Access Control
Three roles: **User**, **Problem Setter**, and **Admin** (see [Role-Based Access](#role-based-access))

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Django (MVT architecture) |
| Frontend | HTML, CSS, Bootstrap |
| Database | SQLite (development) |
| AI Integration | Groq API (LLaMA 3.1 8B Instant) |
| Code Execution | Python `subprocess` |
| Containerization | Docker |
| Deployment | AWS EC2 |

---

## Project Structure

```
codeverdict-project/
├── OJProject/              # Django project settings & URLs
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── accounts/               # Auth: registration, login, dashboard
├── home/                   # Problem management (models, views, templates)
│   └── models.py           # Problem, HiddenTestCase, StarterCode
├── compiler/               # Code execution engine & AI guide
│   ├── utils.py            # Groq AI integration
│   └── views.py            # Run / Submit logic
├── discussion/             # Forum: posts and comments
├── static/assets/          # UI images
├── codes/                  # Temporary compiled executables
├── inputs/                 # Temporary input files
├── outputs/                # Temporary output files
├── Dockerfile
├── requirements.txt
└── manage.py
```

---

## Getting Started

### Prerequisites
- Python 3.12+
- pip

### Local Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/codeverdict-project.git
   cd codeverdict-project
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**

   Create a `.env` file in the project root (see [Environment Variables](#environment-variables)).

4. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create a superuser**
   ```bash
   python manage.py createsuperuser
   ```

6. **Start the development server**
   ```bash
   python manage.py runserver
   ```

   Visit `http://127.0.0.1:8000`

---

## Environment Variables

Create a `.env` file in the root directory:

```env
SECRET_KEY=your_django_secret_key
DEBUG=True
GROQ_API_KEY=your_groq_api_key
```

Get your Groq API key at [console.groq.com](https://console.groq.com).

---

## Docker Setup

Build and run the application using Docker:

```bash
# Build the image
docker build -t codeverdict .

# Run the container
docker run -p 8000:8000 \
  -e SECRET_KEY=your_secret_key \
  -e GROQ_API_KEY=your_groq_api_key \
  codeverdict
```

Visit `http://localhost:8000`

---

## AI Guide System

The AI guide uses **Groq's OpenAI-compatible API** with the `llama-3.1-8b-instant` model. Each action sends the problem description + user's current code to the model with a tailored prompt.

```python
# Example: getting a hint
get_ai_guide(code=user_code, problem_desc=problem.description,
             language="python", action="hint")
```

The guide is designed to **teach, not tell** — it never gives direct answers, only guidance.

---

## Role-Based Access

| Role | Permissions |
|---|---|
| **User** | Solve problems, run/submit code, use AI guide, post in discussions |
| **Problem Setter** | All User permissions + add problems and hidden test cases |
| **Admin** | Full system control via Django admin panel |

---

## Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "Add your feature"`
4. Push to the branch: `git push origin feature/your-feature`
5. Open a Pull Request

---

## License

This project is for educational purposes. Feel free to fork and build upon it.

---

> Built with ❤️ to make competitive programming more accessible and guided for beginners.
