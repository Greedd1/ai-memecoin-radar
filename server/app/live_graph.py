import json
import requests
from typing import TypedDict
from pydantic import BaseModel, Field
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph, END

# We reuse the exact same frontend contract so the UI doesn't break!
class MemeCoinReport(BaseModel):
    risk_score: int = Field(description="Risk score from 0 to 100")
    verdict: str = Field(description="Short catchy title")
    quant_analysis: str = Field(description="Math evaluation")
    hype_analysis: str = Field(description="Social volume breakdown")
    final_warning: str = Field(description="Satirical warning")

class LiveGraphState(TypedDict):
    contract_address: str
    onchain_data: str
    market_notes: str
    final_report: MemeCoinReport

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)

def fetch_dex_agent(state: LiveGraphState):
    """Node 1: Reaches out to the blockchain via DexScreener to get live token data."""
    address = state["contract_address"]
    url = f"https://api.dexscreener.com/latest/dex/tokens/{address}"
    
    try:
        response = requests.get(url).json()
        if response.get("pairs") and len(response["pairs"]) > 0:
            pair = response["pairs"][0] # Grab the most liquid trading pair
            
            # Extract the raw data into a readable summary for Gemini
            data_summary = f"""
            Token Name: {pair.get('baseToken', {}).get('name')} ({pair.get('baseToken', {}).get('symbol')})
            Blockchain: {pair.get('chainId')}
            Current Price: ${pair.get('priceUsd')}
            Total Liquidity: ${pair.get('liquidity', {}).get('usd')}
            Fully Diluted Valuation (FDV): ${pair.get('fdv')}
            24h Trading Volume: ${pair.get('volume', {}).get('h24')}
            24h Price Change: {pair.get('priceChange', {}).get('h24')}%
            24h Buy/Sell Ratio: {pair.get('txns', {}).get('h24', {}).get('buys')} Buys / {pair.get('txns', {}).get('h24', {}).get('sells')} Sells
            """
            return {"onchain_data": data_summary}
        else:
            return {"onchain_data": "ERROR: No liquidity pairs found. This might be a dead or fake contract."}
    except Exception as e:
        return {"onchain_data": f"API ERROR: {str(e)}"}

def market_agent(state: LiveGraphState):
    """Node 2: Evaluates the raw financial health of the token."""
    data = state["onchain_data"]
    
    prompt = f"""
    You are a ruthless crypto market analyst. Look at this live on-chain token data:
    {data}
    
    Write a brief, sharp 3-sentence summary evaluating its liquidity health, volume-to-market-cap ratio, and momentum. 
    If liquidity is super low compared to FDV, call it out as a high rug risk.
    """
    response = llm.invoke(prompt)
    return {"market_notes": response.content}

def live_judge_agent(state: LiveGraphState):
    """Node 3: Compiles the final JSON payload for the frontend."""
    onchain = state["onchain_data"]
    market = state["market_notes"]
    
    prompt = f"""
    You are the final supreme arbitrator of the MemeCoin Radar. Deliver a definitive risk score and verdict based on this live on-chain data.
    
    Raw Data: {onchain}
    Market Analyst Notes: {market}
    
    You MUST output a raw JSON payload matching this exact schema. Do not include markdown code blocks, just output the raw JSON object:
    {{
        "risk_score": 50,
        "verdict": "Your catchy short phrase here",
        "quant_analysis": "Your 2-sentence quant evaluation here",
        "hype_analysis": "Mention the buy/sell pressure and trading volume here",
        "final_warning": "Your witty satirical warning here"
    }}
    """
    
    response = llm.invoke(prompt)
    
    try:
        raw_string = str(response.content)
        no_json_tag = raw_string.replace("`" * 3 + "json", "")
        clean_text = no_json_tag.replace("`" * 3, "").strip()
        report_data = json.loads(clean_text)
        report = MemeCoinReport(**report_data)
    except Exception as e:
        print("Parsing Error:", e)
        report = MemeCoinReport(
            risk_score=99, verdict="Parsing Error", quant_analysis="Failed to read AI output.", hype_analysis="N/A", final_warning="Try again."
        )
        
    return {"final_report": report}

# Build the Graph
workflow = StateGraph(LiveGraphState)
workflow.add_node("fetch_node", fetch_dex_agent)
workflow.add_node("market_node", market_agent)
workflow.add_node("judge_node", live_judge_agent)

workflow.set_entry_point("fetch_node")
workflow.add_edge("fetch_node", "market_node")
workflow.add_edge("market_node", "judge_node")
workflow.add_edge("judge_node", END)

live_radar_graph = workflow.compile()