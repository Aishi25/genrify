# Local Development

Run the backend and frontend in two separate terminals. Start both from the project root, and leave both processes running while developing.

## Windows (PowerShell)

### 1. Start the backend — Terminal 1

```powershell
.\.venv\Scripts\python.exe -m uvicorn app.main:app --app-dir backend --reload
```

### 2. Start the frontend — Terminal 2

Open a **new PowerShell terminal** in the project root.

```powershell
cd frontend
$env:VITE_API_URL = 'http://127.0.0.1:8000'
npm.cmd run dev -- --host 127.0.0.1
```

---

## macOS

### 1. Start the backend — Terminal 1

```bash
./.venv/bin/python -m uvicorn app.main:app --app-dir backend --reload
```

### 2. Start the frontend — Terminal 2

Open a **new terminal** in the project root.

```bash
cd frontend
VITE_API_URL=http://127.0.0.1:8000 npm run dev -- --host 127.0.0.1
```

---

## Access the application

| Service | Local URL |
| :--- | :--- |
| Frontend (Vite) | [http://127.0.0.1:5173](http://127.0.0.1:5173) |
| Backend (Uvicorn) | [http://127.0.0.1:8000](http://127.0.0.1:8000) |

> **Note:** These instructions assume the Python virtual environment and frontend dependencies are already installed. Vite requires port 5173. If it is already in use, free the port before starting Vite.

To stop either server, press `Ctrl+C` in its respective terminal.
