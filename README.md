# 🚀 AI MemeCoin Radar

A full-stack, multi-agent AI application designed to analyze tokenomics, social hype, and live on-chain data to detect potential rug-pulls and evaluate memecoin risk.

Built with a Next.js frontend and a FastAPI Python backend, this application utilizes **LangGraph** to orchestrate a team of specialized AI agents (powered by Google's Gemini 2.5 Flash) to debate and deliver structural financial reports.

## ✨ Features

- **Multi-Agent AI Architecture:** Requests are routed through specialized agents:
  - 🧮 *The Quant Agent:* Evaluates token distribution, liquidity locks, and contract parameters.
  - 📉 *The Market/Hype Agent:* Analyzes social volume or live DexScreener buy/sell pressure.
  - ⚖️ *The Judge Agent:* Consolidates notes into a definitive, JSON-structured risk report.
- **Simulator Mode:** Manually tweak token metrics (Top 10 holders, liquidity lock, etc.) via sliders to see how the AI evaluates different risk setups.
- **Live On-Chain Mode:** Paste any Solana, Ethereum, or Base contract address to pull live market data directly from the **DexScreener API** for real-time AI analysis.
- **Sleek Dark-Mode UI:** Built with Tailwind CSS and Lucide React icons for a premium, cyberpunk aesthetic.

## 🛠️ Tech Stack

**Frontend:**
- [Next.js](https://nextjs.org/) (App Router)
- React
- Tailwind CSS
- TypeScript

**Backend & AI Engine:**
- [FastAPI](https://fastapi.tiangolo.com/) (Python)
- [LangGraph](https://langchain-ai.github.io/langgraph/) (Multi-Agent State Machine)
- [Langchain Google GenAI](https://python.langchain.com/docs/integrations/chat/google_generative_ai) (Gemini 2.5 Flash)
- DexScreener API (Live On-Chain Data)

---

## 🚦 Local Setup Instructions

### 1. Clone the Repository
```bash
git clone [https://github.com/YOUR_USERNAME/ai-memecoin-radar.git](https://github.com/YOUR_USERNAME/ai-memecoin-radar.git)
cd ai-memecoin-radar