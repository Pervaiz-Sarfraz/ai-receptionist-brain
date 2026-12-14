# AI Receptionist Brain

A FastAPI service that extracts customer intent and appointment details from a message using Groq, then saves the message and extracted details in PostgreSQL.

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

3. Create the PostgreSQL database, then edit `.env` and set `GROQ_API_KEY`, `GROQ_MODEL`, and `DATABASE_URL` to your local PostgreSQL connection. The example URL is in `.env.example`; replace its username, password, and database name with your own values. URL-encode special characters in the password.

4. Start the API:

   ```powershell
   uvicorn app.main:app --reload
   ```

## Endpoints

- `GET /` — welcome message
- `GET /api/v1/health` — application and database health check
- `POST /api/v1/conversations/extract-intent` — extract intent and details

The `conversations` table is created automatically when the application starts. Each successful extraction stores the original user message, the complete extracted intent response as JSON, and the creation timestamp.

Interactive API documentation is available at `/docs` while the server is running.
