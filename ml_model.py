import joblib

# Load once (important for performance)
try:
    model = joblib.load("sentiment_model.pkl")
    vectorizer = joblib.load("tfidf_vectorizer.pkl")
except FileNotFoundError:
    raise Exception("Model or vectorizer file missing.")


def preprocess_text(text: str) -> str:
    """
    Same preprocessing as training
    """
    return text.lower().strip()


def predict_sentiment(text: str) -> dict:
    """
    Phase 4: ML inference ONLY
    Returns raw numeric output
    """
    try:
        cleaned = preprocess_text(text)
        vector = vectorizer.transform([cleaned])

        prediction = model.predict(vector)[0]
        probabilities = model.predict_proba(vector)[0]
        confidence = float(max(probabilities))

    except Exception as e:
        raise Exception(f"ML inference failed: {e}")

    return {
        "prediction": int(prediction),
        "confidence": confidence
    }
