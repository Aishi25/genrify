from contextlib import asynccontextmanager

import sklearn
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

from .predictor import FEATURE_ORDER, MODEL_PATH, Predictor
from .schemas import PredictRequest


@asynccontextmanager
async def lifespan(app: FastAPI):
    # runs once, when the server starts, before the first request. The model is stored on app.state so every request can reuse it. why not load it inside predict() instead?
    app.state.predictor = Predictor(MODEL_PATH)
    yield

app = FastAPI(title="Genrify Genre API", version="0.1.0", lifespan=lifespan)

# Exact browser origins for the direct local development connection.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

@app.get("/health", tags=["meta"])
def health(request: Request):
    predictor = request.app.state.predictor
    return {"status": "ok", "source": predictor.source, "sklearn_version": sklearn.__version__} # open /health. it no longer says "mock". the version must match the one that wrote the .pkl

@app.post("/predict", tags=["prediction"])
def predict(payload: PredictRequest, request: Request):
    predictor = request.app.state.predictor
    values = payload.model_dump()
    # Build the model input in its training order and convert the checkbox to 0.0 or 1.0.
    vector = [float(values[name]) for name in FEATURE_ORDER]
    probabilities = predictor.predict(vector)
    genre = max(probabilities, key=probabilities.__getitem__)
    return {
        "genre": genre,
        "confidence": probabilities[genre], # the probability of the winning genre
        "probabilities": probabilities,
        "source": predictor.source,
    }
