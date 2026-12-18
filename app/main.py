from fastapi import FastAPI

app = FastAPI(
    title="SpendWise API",
    description="A personal finance and expense tracking API",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to SpendWise API",
        "status": "running"
    }

@app.get("/health")
def health_check():
    return {
        "application": "SpendWise",
        "status": "healthy",
        "version": "1.0.0"
    }