"""Libraries"""
from fastapi import FastAPI
import pandas as pd
import pickle
from pathlib import Path

# Load Model — absolute path so it works on Render too
BASE_DIR = Path(__file__).resolve().parent
df = pd.read_csv(BASE_DIR / 'vessels_parts.csv', dtype={'imo': str})

# set app for endpoints
app = FastAPI()

@app.get("/vessels")
def get_parts(imo:str):
    row = df[df['imo']==imo]
    if row.empty:
        return {"461": "IMO not found"}
    return {
        'mmsi': row['mmsi'].item(),
        'draft': row['draft'].item(),
        'loa': row['loa'].item(),
        'teu': row['teu'].item()
    }