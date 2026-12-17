# Layout
- backend/  Flask: database, business rules, REST API (/api/v1), and the original pages
- frontend/ Browser app (HTML, CSS, JS, no build step) that uses only the API

Run: `pip install -r requirements.txt`, then `cd backend && python run.py`.
New frontend: http://localhost:5000/app/   Original pages: http://localhost:5000/
Existing database: move `instance/` to `backend/instance/`. Run tests from `backend/`.
