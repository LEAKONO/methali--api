import json
import random
from pathlib import Path

from fastapi import FastAPI

DATA_FILE = Path(__file__).parent / "data" / "methali.json"

app = FastAPI(title="methali-api", description="Random Swahili proverbs")

with DATA_FILE.open(encoding="utf-8") as f:
    METHALI = json.load(f)


@app.get("/")
def root():
    return {"message": "Karibu! Try /random", "total": len(METHALI)}


@app.get("/random")
def random_methali():
    return random.choice(METHALI)



@app.get("/health")
def health():
    return {"status": "ok"}