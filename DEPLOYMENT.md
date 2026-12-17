# Deploying PharmaCare to a live server

PharmaCare is a standard Flask application. Any host that can run a Python web process works. It needs **HTTPS**, **one persistent folder** for the SQLite database file, and a handful of environment variables.

## 1. What the server runs
```
pip install -r requirements.txt
gunicorn wsgi:app --bind 0.0.0.0:$PORT --workers 1 --threads 4
```
(this exact line is the `Procfile`). Use **one worker**: SQLite allows one writer at a time, and threads give plenty of concurrency for one pharmacy. `wsgi.py` creates or upgrades the tables on start-up, loads the demo data if the database is empty, and refuses to start without a secret key.

## 2. Environment variables (see `.env.example`)
| Variable | Required | Meaning |
|---|---|---|
| `SECRET_KEY` | **yes** | Long random value that signs sessions and API tokens: `python -c "import secrets; print(secrets.token_hex(32))"` |
| `DATA_DIR` | yes on a live server | Folder on a **persistent** disk/volume; the database is `DATA_DIR/pharmacy.db` |
| `ADMIN_PASSWORD`, `CASHIER_PASSWORD` | strongly | Replace the demo passwords of `mustafa` and `alizeh` (8+ characters, letters and numbers). Applied only while the demo password is still in use, so passwords users chose later are never overwritten |
| `PUBLIC_BASE_URL` | optional | e.g. `https://pharmacare.example.com`, used in receipt links and QR codes |
| `DEMO_DATA` | optional | `1` (default) loads 20 medicines and 90 days of sales, good for an examiner's demo; `0` starts empty |
| `COOKIE_SECURE` | optional | `1` (default) needs https. Use `0` only on plain http |
| `RAAST_IBAN` | optional | The IBAN the payment QR pays to (defaults to the JazzCash wallet in `config.py`) |

## 3. Steps on a typical platform (Render, Railway, Fly.io, a VPS, PythonAnywhere, ...)
1. Push the repository to GitHub (section 5).
2. Create a new **web service** from the repository. Build: `pip install -r requirements.txt`. Start: the `Procfile` line.
3. Add a **persistent disk/volume** (for example mounted at `/data`) and set `DATA_DIR=/data`.
4. Set the environment variables above.
5. Set the health check path to `/health` (returns `{"status":"ok"}`).
6. Open the public URL, sign in as `mustafa` with `ADMIN_PASSWORD`, and check `/api/docs`.
7. Write the live address in the README and in your submission.

> **Free tiers:** some free plans have no persistent disk. The app still works (it rebuilds the demo data on every start) but sales made on the live site are lost when the service restarts. For a graded demo that is acceptable; for a real pharmacy use a persistent disk.

## 4. Checks after deployment
* `GET /health` returns `{"status":"ok", ...}`.
* The demo passwords (`mustafa/mustafa`) are **rejected** and the new ones work.
* `/api/docs` loads and `POST /api/v1/auth/token` returns a token.
* Make a test sale; open its receipt link on a phone (it must be an `https://` link on the public address).
* Download a backup from the Backup page and keep it somewhere safe.

## 5. Putting the code on GitHub
```bash
cd pharmacy-inventory
git remote add origin https://github.com/<your-user>/pharmacare.git
git push -u origin main
```
The repository already contains a commit history. `.gitignore` keeps the database, virtual environments and `.env` files out of GitHub. Never commit real passwords or keys.

## 6. Trying the production setup on your own PC
`gunicorn` runs on macOS, Linux and Windows Subsystem for Linux (it does not run on plain Windows; there use `python run.py` as before).
```bash
pip install -r requirements.txt
export SECRET_KEY=any-long-random-text-at-least-24-characters
export COOKIE_SECURE=0
gunicorn wsgi:app --bind 127.0.0.1:8000 --workers 1 --threads 4
```
