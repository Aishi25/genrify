# Genrify Workshop 9 — Live prediction

Genrify sends the track settings to the bundled model and updates the genre and radar chart from the response. For the six fill-in-the-blank exercises, use the [Workshop 9 student starter](https://github.com/Aishi25/genrify/tree/df3231bfbb7ebc1d4da1cd6eca3f00a0e021119a).

## If you already have `.venv`

See [Local Development](LOCAL_DEVELOPMENT.md) for a quick command reference.

Open two terminals in the Genrify folder containing `requirements.txt`. Use the Python inside `.venv` directly. If the dependencies are already installed, paste these commands as shown. Keep both terminals open.

### Windows PowerShell

Terminal 1 — backend

```powershell
.\.venv\Scripts\python.exe -m uvicorn app.main:app --app-dir backend --reload
```

Terminal 2 — frontend

```powershell
cd frontend
$env:VITE_API_URL = 'http://127.0.0.1:8000'
npm.cmd run dev -- --host 127.0.0.1
```

### macOS

Terminal 1 — backend

```bash
./.venv/bin/python -m uvicorn app.main:app --app-dir backend --reload
```

Terminal 2 — frontend

```bash
cd frontend
VITE_API_URL=http://127.0.0.1:8000 npm run dev -- --host 127.0.0.1
```

First install only: if Python packages are missing, run the same environment’s Python with `-m pip install -r requirements.txt` from the project root. If frontend packages are missing, run `npm.cmd ci` on Windows or `npm ci` on macOS inside `frontend` before starting Vite. Stop any existing Vite instance before running `npm ci`.

Check [API health](http://127.0.0.1:8000/health) for `"source":"model"`, then [open Genrify](http://127.0.0.1:5173/).

## Workshop 9 exercise reference

| Find | File | Task |
| --- | --- | --- |
| `W9 01` | `backend/app/main.py` | Allow the frontend origin in CORS. |
| `W9 02` and `W9 03` | `frontend/src/services/prediction.ts` | Decode the response and detect HTTP errors. |
| `W9 04`, `W9 05`, and `W9 06` | `frontend/src/App.tsx` | Await the prediction, store the response, and update the status. |

Change a slider and check that the request returns a live result and the radar updates.

## Demo presets and checkpoints

Refresh before each preset so the other ten fields return to their defaults. Expand **More model inputs** to set Loudness.

| Preset | Danceability | Energy | Acousticness | Valence | Tempo | Loudness | Expected genre |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Calm | 0.35 | 0.12 | 0.95 | 0.25 | 75 | −22 dB | Acoustic |
| Club | 0.89 | 0.95 | 0.02 | 0.72 | 132 | −4 dB | Hip-hop |

1. In Network, inspect POST /predict. Check that it contains all 15 inputs and returns status 200, five probabilities, and `source: "model"`.
2. Match the returned genre to the readout and dashed radar legend. The solid outline follows slider changes before the prediction arrives.
3. Throttle the network and make two changes. The older request can appear canceled. The latest result should match the latest inputs.
4. Stop FastAPI, move a slider, and observe the error and absent dashed reference. Restart FastAPI and select **Try again**.
5. Run `npm run build` in `frontend` (Windows: `npm.cmd run build`).

## Troubleshooting

| Symptom | Check |
| --- | --- |
| Python executable missing or an old `.venv` will not run | Install Python 3.12 or 3.13 and reopen the terminal. Rename the old `.venv` to an unused name such as `.venv-backup` before recreating it. |
| Missing sklearn or warning about the saved model version | Install `requirements.txt` in the same environment used to launch the API. Keep scikit-learn at 1.6.1. |
| API fails at startup | Check port 8000, terminal logs, working directory and the bundled model file. |
| Missing `react/jsx-runtime` or JSX types | Run `npm ci` in `frontend` and restart the VS Code TypeScript server. |
| API health works but direct browser requests fail | Confirm the exact frontend origin and the OPTIONS response. Restart Vite after changing `.env.local`. |
| 422 response | Inspect the response’s `detail` to find the invalid or missing field. |
| Header keeps loading after a successful POST | Check JSON decoding, saved result, and the status update in exercises 02 and 05–06. |

The Dockerfile is an optional way to run the same API. From the project root, run `docker build -t genrify-workshop9 .` then `docker run --rm -p 127.0.0.1:8000:8000 genrify-workshop9`. Stop the separate Python server first so the port is free.

Base checkout: [Aishi25/genrify at e5069db](https://github.com/Aishi25/genrify/tree/e5069dbd56b7a8e3512467cb1daf5c962e99c003). References: [FastAPI CORS](https://fastapi.tiangolo.com/tutorial/cors/), [MDN Fetch](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch).
