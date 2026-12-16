from fastapi import FastAPI
from schemas import SequenceRequest
from amr_analysis import analyze_sequence


# Create FastAPI application
app = FastAPI(
    title="AMR Detection API",
    description="Backend API for antimicrobial resistance detection",
    version="1.0.0"
)


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to AMR Detection API",
        "status": "Running"
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "Healthy",
        "message": "AMR backend is working successfully"
    }
# AMR sequence analysis endpoint
@app.post("/analyze")
def analyze(request: SequenceRequest):

    result = analyze_sequence(request.fasta_sequence)

    return result