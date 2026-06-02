import json
from typing import TypedDict
from pydantic import BaseModel, Field
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langgraph.graph import StateGraph, END

# --- 1. DATA CONTRACTS ---
class TokenInput(BaseModel):
    top_10_holders_percent: int
    liquidity_lock_months: int
    social_hype_score: int
    is_verified: bool
    mint_active: bool

class MemeCoinReport(BaseModel):
    risk_score: int = Field(description="Risk score from 0 to 100")
    verdict: str = Field(description="Short catchy title")
    quant_analysis: str = Field(description="Math evaluation")
    hype_analysis: str = Field(description="Social volume breakdown")
    final_warning: str = Field(description="Satirical warning")

class GraphState(TypedDict):
    token_data: TokenInput
    quant_notes: str
    hype_notes: str
    final_report: MemeCoinReport

# --- 2. INITIALIZE AGENTS ---
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)

def quant_agent(state: GraphState):
    data = state["token_data"]
    prompt = f"""
    You are an expert blockchain forensics quantitative analyst. Analyze this token's structural risk parameters:
    - Top 10 Wallets hold: {data.top_10_holders_percent}% of total supply
    - Liquidity is locked for: {data.liquidity_lock_months} months
    - Smart Contract is Verified: {data.is_verified}
    - Owner Mint Function is Active: {data.mint_active}
    
    Write a brief, sharp summary focusing strictly on math, dump exposure, and hidden exploit keys.
    """
    response = llm.invoke(prompt)
    return {"quant_notes": response.content}

def hype_agent(state: GraphState):
    data = state["token_data"]
    prompt = f"""
    You are a cynical crypto sentiment analyst tracking social manipulation. 
    The token has an engagement/hype metric score of: {data.social_hype_score}/100.
    
    Provide a brief breakdown explaining if this velocity is driven by organic community growth or coordinated bot farms looking to trap retail buyers.
    """
    response = llm.invoke(prompt)
    return {"hype_notes": response.content}

def judge_agent(state: GraphState):
    data = state["token_data"]
    quant = state["quant_notes"]
    hype = state["hype_notes"]
    
    prompt = f"""
    You are the final supreme arbitrator of the MemeCoin Radar. 
    Your sole job is to deliver a definitive score and verdict based on upstream expert notes. 
    
    Token Metrics: {data}
    Quant Assessment: {quant}
    Hype Assessment: {hype}
    
    You MUST output a raw JSON payload matching this exact schema. Do not include markdown code blocks, just output the raw JSON object:
    {{
        "risk_score": 50,
        "verdict": "Your catchy short phrase here",
        "quant_analysis": "Your 2-sentence quant evaluation here",
        "hype_analysis": "Your short hype analysis here",
        "final_warning": "Your witty satirical warning here"
    }}
    """
    
    response = llm.invoke(prompt)
    
    try:
        # Safe string cleaning that won't break your clipboard!
        raw_string = str(response.content)
        no_json_tag = raw_string.replace("`" * 3 + "json", "")
        clean_text = no_json_tag.replace("`" * 3, "").strip()
        
        report_data = json.loads(clean_text)
        report = MemeCoinReport(**report_data)
    except Exception as e:
        print("Parsing Error:", e)
        report = MemeCoinReport(
            risk_score=99,
            verdict="Parsing Error ⚠️",
            quant_analysis="The AI output formatting could not be read cleanly.",
            hype_analysis="Failed to translate model text into structured JSON.",
            final_warning="Try tweaking the sliders or resubmitting the request."
        )
        
    return {"final_report": report}

# --- 3. STATE GRAPH ORCHESTRATION ---
workflow = StateGraph(GraphState)

workflow.add_node("quant_node", quant_agent)
workflow.add_node("hype_node", hype_agent)
workflow.add_node("judge_node", judge_agent)

workflow.set_entry_point("quant_node")
workflow.add_edge("quant_node", "hype_node")
workflow.add_edge("hype_node", "judge_node")
workflow.add_edge("judge_node", END)

radar_graph = workflow.compile()