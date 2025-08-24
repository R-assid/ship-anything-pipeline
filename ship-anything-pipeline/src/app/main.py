from fastapi import FastAPI

app = FastAPI(title="Ship Anything API", version="0.1.0")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/")
def root():
    return {"message": "Ship Anything Pipeline ready."}
