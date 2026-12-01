import joblib
from pathlib import Path

# Resolve the bundled model relative to this Python file.
MODEL_PATH = Path(__file__).resolve().parent.parent / "models" / "genre_classifier.pkl"

# the order the model was trained on. scikit-learn matches columns by position, not by name. Do not reorder
FEATURE_ORDER = (
    "danceability", "energy", "key", "loudness", "mode", "speechiness", "acousticness",
    "instrumentalness", "liveness", "valence", "tempo", "time_signature", "duration_ms",
    "popularity", "explicit",
)


class Predictor:
    source = "model" # reported in every response, so a caller can tell a real prediction from the old "mock"

    def __init__(self, path: Path) -> None:
        # Load the model bundle once during startup.
        bundle = joblib.load(path)
        self.model = bundle["model"] # the trained LogisticRegression
        # Keep the trained scaler for every prediction.
        self.scaler = bundle["scaler"]
        # Map the fitted model's output columns back to their genre names.
        self.genres = list(bundle["label_encoder"].inverse_transform(self.model.classes_))
        # the scaler remembers the column names it was trained with, so passing a plain list makes scikit-learn warn on every request. We already control the order, so drop the names
        if hasattr(self.scaler, "feature_names_in_"):
            del self.scaler.feature_names_in_

    def predict(self, vector: list[float]) -> dict[str, float]:
        # Apply the scaling learned during training to one row of inputs.
        scaled = self.scaler.transform([vector])
        # Read all genre probabilities for the single input row.
        probabilities = self.model.predict_proba(scaled)[0]
        return {genre: float(p) for genre, p in zip(self.genres, probabilities)}
