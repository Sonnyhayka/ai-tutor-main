# AI Tutor Assistant

A study app. You make a class, link your Google Drive docs to it, and chat with an AI tutor that answers from those docs. It can also turn a doc into a short voiced-over video.

The backend is FastAPI (in `backend/`), the frontend is Next.js (in `frontend/`), and a small MCP server reads Google Drive for the backend.

## Try the frontend only

If `NEXT_PUBLIC_API_URL` is not set, the frontend runs in demo mode with fake data. No backend or keys needed.

```bash
cd frontend
npm install
npm run dev -- -p 5173
```

Open http://localhost:5173 and log in with anything. Demo data resets on refresh.

## Run the full app

You need Python 3.11+, Node.js 20+ and [uv](https://docs.astral.sh/uv/).

Put your settings in `backend/.env`: `SECRET_KEY`, `FERNET_KEY`, the Google OAuth values (`CLIENT_ID`, `CLIENT_SECRET`, `REDIRECT_URI`), and the AI keys (`GEMINI_KEY`, `OPENAI_KEY`, `ELEVEN_KEY`). See `backend/src/app/core/settings.py` for the full list. If `SECRET_KEY` is empty in development, a random one is used and logins reset when the server restarts. With `ENVIRONMENT=production` the server refuses to start without the secrets.

Start these in three terminals:

```bash
cd backend && uv sync
uv run uvicorn app.main:app --reload --app-dir src --host localhost --port 3000
```

```bash
cd backend
PYTHONPATH=src uv run python -m app.mcp.server.main
```

```bash
cd frontend
NEXT_PUBLIC_API_URL=http://localhost:3000 npm run dev -- -p 5173
```

API docs are at http://localhost:3000/docs.

Or use Docker: `docker-compose up --build` (reads the same variables from your shell or a root `.env`).

## Tests

```bash
cd backend && uv sync --all-groups
cd src && uv run python -m unittest discover -s tests -p "test_*.py"
```

Frontend checks: `npm run lint` and `npm run build` in `frontend/`.

## Deploy the demo to Vercel

Import the repo in Vercel, set the root directory to `frontend`, and leave the environment variables empty.
