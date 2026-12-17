# Document Q&A assistant

Ask questions about your documents and get answers that show their sources.

Work in progress. Currently: FastAPI basics.

## Run it (Windows PowerShell)

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Then open http://127.0.0.1:8000/docs
