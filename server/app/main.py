import os
from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel # <-- Added this

# Import BOTH graphs
from app.meme_graph import radar_graph, TokenInput
from app.live_graph import live_radar_graph # <-- Added this

app = FastAPI(title="AI MemeCoin Radar API")

app.add_middleware(
    CORSMiddleware, allow_origins=["http://localhost:3000"],
    allow_credentials=True, allow_methods=["*"], allow_headers=["*"],
)

# Contract payload for the live scanner
class LiveInput(BaseModel):
    contract_address: str

# Existing Simulator Endpoint
@app.post("/api/scan")
def run_radar_scan(payload: TokenInput):
    try:
        initial_state = {"token_data": payload}
        execution_output = radar_graph.invoke(initial_state)
        return execution_output["final_report"].model_dump()
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

# NEW Live On-Chain Endpoint
@app.post("/api/scan-live")
def run_live_scan(payload: LiveInput):
    try:
        initial_state = {"contract_address": payload.contract_address}
        execution_output = live_radar_graph.invoke(initial_state)
        return execution_output["final_report"].model_dump()
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
def health_check():
    return {"status": "Radar Engine Active"}