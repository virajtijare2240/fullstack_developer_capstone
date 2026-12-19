# Windows + VS Code setup

## 1. Requirements
Install Python 3.11+ and Node.js 20+ (LTS). Install Git for Windows. Open this folder in VS Code.

## 2. Backend
Open a PowerShell terminal in VS Code:

```powershell
cd backend
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py createsuperuser
python manage.py runserver
```

If PowerShell blocks activation, run this once in the terminal:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Open:
- Home: http://127.0.0.1:8000/
- About: http://127.0.0.1:8000/about/
- Contact: http://127.0.0.1:8000/contact/
- Admin: http://127.0.0.1:8000/admin/
- API: http://127.0.0.1:8000/api/dealers/

## 3. Frontend (second terminal)
```powershell
cd frontend
npm install
npm run dev
```
Open the Vite URL shown in the terminal (normally http://localhost:5173).

## 4. cURL examples (PowerShell)
Use `curl.exe` rather than the PowerShell `curl` alias.

```powershell
curl.exe http://127.0.0.1:8000/api/dealers/
curl.exe http://127.0.0.1:8000/api/dealers/1/
curl.exe http://127.0.0.1:8000/api/dealers/1/reviews/
curl.exe "http://127.0.0.1:8000/api/dealers/?state=Kansas"
curl.exe http://127.0.0.1:8000/api/car-makes/
curl.exe -X POST http://127.0.0.1:8000/api/analyze-review/ -H "Content-Type: application/json" -d "{\"review\":\"Fantastic services\"}"
```

Login/logout/register use Django session cookies and CSRF protection. We will generate the exact PowerShell commands and save authentic outputs after the local setup is running.

## 5. GitHub
Create a public repository and push the project. The included GitHub Actions workflow runs Django checks and tests on pushes and pull requests.

## 6. Deployment
Deployment is deliberately postponed until local functionality, screenshots, and API evidence are verified. The final hosting choice must support Django and SQLite or a production database.
