import os
from fastapi import FastAPI, HTTPException, Header
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
from pipeline import run_report_pipeline

load_dotenv()

app = FastAPI(title="Multi-Agent Report API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ReportRequest(BaseModel):
    subject: str
    auto_revise: bool = True


@app.get("/")
def health_check():
    return {"status": "ok", "message": "Multi-Agent Report API is running"}


@app.post("/generate-report")
def generate_report(req: ReportRequest, x_api_key: str = Header(None)):
    expected_key = os.getenv("MY_API_KEY")
    if expected_key and x_api_key != expected_key:
        raise HTTPException(status_code=401, detail="Invalid or missing X-API-Key header.")

    subject = req.subject.strip()
    if not subject:
        raise HTTPException(status_code=400, detail="Subject cannot be empty.")

    try:
        return run_report_pipeline(subject=subject, auto_revise=req.auto_revise)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))