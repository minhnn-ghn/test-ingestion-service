from fastapi import FastAPI
from app.ingest import run_elt

app = FastAPI()

@app.get("/")
def health():
    return {"status": "ok"}

@app.post("/run-elt")
def trigger_elt():
    result = run_elt()
    return {"message": "ELT finished", "result": result}