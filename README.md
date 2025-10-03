# Hemophilia Care App — Starter Kit (Flask)

A clean, extensible Flask backend for hemophilia patient care. Includes Patients, Infusions, Bleeds, and Labs with REST endpoints.

## 1) Open in PyCharm
- **File → Open…** → select this folder.
- When prompted, create a **virtual environment** (recommended).

## 2) Install dependencies
Open the bottom **Terminal** in PyCharm and run:
```bash
pip install -r requirements.txt
```

## 3) Run the app
```bash
python app.py
```
You should see: `Running on http://127.0.0.1:5000`

## 4) Test the API (PyCharm HTTP client)
- Open `tests/api.http`
- Hover each request and click the green ▶️ to send it.

## Endpoints
- `GET /` — health check
- `POST /patients/` — create patient (Hemophilia A enforced)
- `GET /patients/` — list patients
- `POST /infusions/` — add infusion
- `GET /infusions/` — list infusions
- `POST /bleeds/` — add bleed
- `GET /bleeds/` — list bleeds
- `POST /labs/` — add lab result
- `GET /labs/` — list labs

## Notes
- DB is SQLite (`hemophilia.db`) in the project root.
- Modify `Config` in `config.py` if you move files.
- This is a dev server. For production use a real WSGI server and proper secrets.
