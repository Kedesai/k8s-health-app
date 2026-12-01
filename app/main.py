from fastapi import FastAPI
import os

app = FastAPI()

@app.get("/")
def read_root():
    return {
        "status": "running",
        "pod": os.getenv("HOSTNAME", "local")
    }

@app.get("/healthz")
def health_check():
    return {"status": "healthy"}

