# Task Management System

Flask based web application used for the Cloud Computing DevOps project
(Git, Docker, Jenkins, GitHub Actions, Microsoft Azure).

## Features
- **Auth module:** register, login, logout
- **Tasks module:** create, edit, delete, filter tasks by status
- **Dashboard module:** task counts by status and priority
- `/health` endpoint used for deployment verification

## Technologies
Python 3, Flask, SQLite, Gunicorn, pytest

## Run locally (Windows)
```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python run.py
```
Open http://localhost:5000

## Run tests
```
pytest -v
```

## Environment variables
| Name | Default | Purpose |
|------|---------|---------|
| SECRET_KEY | dev-secret-change-me | Flask session key (set a real one in production) |
| PORT | 5000 | Port to listen on |
| DATABASE_PATH | instance/tasks.sqlite | SQLite file location |
| APP_VERSION | 1.0.0 | Shown in footer and /health |

## Team
(- Zia Ur Rehman (iziaurrehmaan-creator): Application development, Git and GitHub setup)
HEAD
Deployment target: Azure App Service

Deployment target: Azure Virtual Machine
feature/conflict-b
