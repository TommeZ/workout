## 📚 Tutorials

- [How to Build a Next.js + FastAPI Application](https://www.youtube.com/watch?v=g566eI2EmeY)

## 🚀 Backend

Start each command block from the project root. Run the server from `backend/` so SQLite uses `backend/workout.db`.

### First-time setup

```bash
cd backend
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

### Run locally

```bash
cd backend
source .venv/bin/activate
python -m uvicorn api.main:app --reload
```

Open the [health check](http://127.0.0.1:8000/) or [interactive API docs](http://127.0.0.1:8000/docs). Press `Ctrl+C` to stop the server.
