# Login & Verification Demo (Flask)

Simple demo:
1. Login (username + password).
2. Verification form (student name, student id, university, upload).
3. Simple server-side check against demo records.

## Run locally
```bash
python -m venv venv
# Windows
.\venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000

## Notes
- Demo accepts any non-empty username/password for login.
- Replace `RECORDS` in `app.py` with real data for verification.
- Change `app.secret_key` for production.
"# login_app_latest" 
