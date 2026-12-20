# fullstack_developer_capstone

## Repository Name
fullstack_developer_capstone

## Project Name
fullstack_developer_capstone

## Description
A full-stack Cars Dealership application developed using Django, Django REST Framework, React, and REST APIs.
## Stack
- Django 5.2, Django REST Framework, SQLite
- React + Vite
- Django session authentication and REST endpoints
- GitHub Actions CI workflow
- Local sentiment-analysis endpoint (simple lexicon baseline; replace with the course Watson service if your rubric requires it)

## Important
This is a clean starter project, not a copy of your earlier local repository. Your previous project folder is not available in this chat, so review/merge it before replacing anything. Do not submit fabricated screenshots or terminal logs: capture them from your own running application.

## Project structure
- `backend/` Django project and API
- `frontend/` React app
- `.github/workflows/ci.yml` CI workflow
- `evidence/` filenames and checklist for rubric evidence

## Quick start (Windows PowerShell)
See `SETUP_WINDOWS.md`. Start with the backend and verify the API before installing the frontend.

## Demo data
Run `python manage.py seed_demo` from `backend/` to create sample dealers, reviews, and car makes. It is safe to run repeatedly.
Create your own superuser with `python manage.py createsuperuser`.

## Rubric mapping
The backend provides:
- `/api/dealers/`, `/api/dealers/<id>/`, `/api/dealers/<id>/reviews/`
- `/api/dealers/?state=Kansas`
- `/api/car-makes/`
- `/api/analyze-review/`
- `/api/auth/login/`, `/api/auth/logout/`, `/api/auth/register/`
- Django admin at `/admin/`
- About and Contact pages at `/about/` and `/contact/`

React provides a five-field registration form. The Django server-rendered home page lists dealers and supports filtering.
