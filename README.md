# AI Receptionist Brain

A FastAPI service that extracts customer intent and appointment details from a message using Groq.

## Setup

1. Create and activate a virtual environment:

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

2. Install dependencies and create your local environment file:

   ```powershell
   pip install -r requirements.txt
   Copy-Item .env.example .env
   ```

3. Edit `.env` and set `GROQ_API_KEY` and `GROQ_MODEL`.

4. Start the API:

   ```powershell
   uvicorn app.main:app --reload
   ```

## Endpoints

- `GET /` — welcome message
- `GET /api/v1/health` — health check
- `POST /api/v1/conversations/extract-intent` — extract intent and details

Example request body:

```json
{
  "message": "I need to book an electrician for tomorrow afternoon in Lahore."
}
```

Interactive API documentation is available at `/docs` while the server is running.
