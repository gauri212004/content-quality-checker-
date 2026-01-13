from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, HttpUrl

from scraper import scrape_article
from ml_model import predict_sentiment
from decision import map_to_label, generate_summary, suggest_improvements

app = FastAPI(title="Content Safety Analyzer API", version="2.0")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class AnalyzeRequest(BaseModel):
    url: HttpUrl

@app.get("/")
def root():
    return {"message": "API is running. Use POST /analyze"}

@app.post("/analyze")
def analyze_article(request: AnalyzeRequest):
    try:
        # 1️⃣ Scrape & clean
        text = scrape_article(request.url)
        if len(text) < 100:
            raise HTTPException(status_code=400, detail="Article too short to analyze.")

        # 2️⃣ ML inference
        ml_output = predict_sentiment(text)

        # 3️⃣ Decision logic
        decision = map_to_label(ml_output["prediction"], ml_output["confidence"])

        # 4️⃣ Generate summary
        summary = generate_summary(text)

        # 5️⃣ Suggest improvements
        suggestions = suggest_improvements(decision["label"])

        # 6️⃣ Return structured JSON
        return {
            "url": request.url,
            "word_count": len(text.split()),
            "score": decision["score"],
            "label": decision["label"],
            "message": decision["message"],
            "summary": summary,
            "suggestions": suggestions
        }

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
