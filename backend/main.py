from fastapi import FastAPI

app = FastAPI(
    title="RailSecure API",
    description="Digital Seal Monitoring and Consignment Security Platform",
    version="0.1.0"
)


@app.get("/")
def root():
    return {
        "project": "RailSecure",
        "status": "running",
        "message": "RailSecure backend is operational."
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }