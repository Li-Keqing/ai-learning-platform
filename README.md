# AI Learning Platform

Personal portfolio edition maintained by Li-Keqing. Developed collaboratively as a university team project. Credit belongs to the original project team.

Flask and SQLAlchemy coursework project for managing courses, quizzes, polls, short answers and grading. This portfolio edition uses SQLite by default and includes local development accounts.

## Local setup

Create and activate a Python virtual environment, then run:

```sh
python -m pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000/login and select the matching role. An empty database starts with teacher / teacher123 and student / student123. Use these accounts only for local demonstrations.

Copy .env.example to .env for a persistent SECRET_KEY, a PostgreSQL DATABASE_URL or a GITHUB_TOKEN for AI features. Keep credentials out of version control.
