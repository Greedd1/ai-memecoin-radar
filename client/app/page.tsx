"use client";

import { useState } from "react";
import { Activity, ShieldAlert, Rocket, Skull, Search } from "lucide-react";

export default function MemeRadar() {
  const [loading, setLoading] = useState(false);
  const [report, setReport] = useState<any>(null);
  const [error, setError] = useState("");
  const [mode, setMode] = useState<"simulator" | "live">("live"); // Default to live!
  const [contractAddress, setContractAddress] = useState("");

  const [formData, setFormData] = useState({
    top_10_holders_percent: 50,
    liquidity_lock_months: 6,
    social_hype_score: 50,
    is_verified: true,
    mint_active: false,
  });

  const runScan = async () => {
    setLoading(true);
    setError("");
    setReport(null);

    const endpoint = mode === "live" ? "/api/scan-live" : "/api/scan";
    const payload = mode === "live" ? { contract_address: contractAddress } : formData;

    try {
      const response = await fetch(`http://localhost:8000${endpoint}`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });

      if (!response.ok) throw new Error("Backend failed to process request");
      const data = await response.json();
      setReport(data);
    } catch (err: any) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-neutral-950 text-neutral-200 p-8 font-sans selection:bg-purple-500/30">
      <div className="max-w-5xl mx-auto space-y-8">
        
        {/* Header & Mode Toggle */}
        <div className="flex flex-col md:flex-row md:items-center justify-between border-b border-neutral-800 pb-6 gap-4">
          <div className="flex items-center space-x-3">
            <Activity className="text-purple-500 w-8 h-8" />
            <h1 className="text-3xl font-bold tracking-tight text-white">AI MemeCoin Radar</h1>
          </div>
          
          <div className="flex bg-neutral-900 p-1 rounded-lg border border-neutral-800 w-fit">
            <button 
              onClick={() => setMode("simulator")}
              className={`px-4 py-2 rounded-md text-sm font-medium transition-all ${mode === "simulator" ? "bg-purple-600 text-white" : "text-neutral-400 hover:text-white"}`}
            >
              Simulator
            </button>
            <button 
              onClick={() => setMode("live")}
              className={`px-4 py-2 rounded-md text-sm font-medium transition-all ${mode === "live" ? "bg-purple-600 text-white" : "text-neutral-400 hover:text-white"}`}
            >
              Live On-Chain
            </button>
          </div>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-12">
          
          {/* LEFT: Control Panel */}
          <div className="space-y-8 bg-neutral-900 p-8 rounded-2xl border border-neutral-800 shadow-xl">
            
            {mode === "simulator" ? (
              // --- SIMULATOR UI ---
              <>
                <h2 className="text-xl font-semibold text-white mb-4">Tokenomics Simulator</h2>
                <div className="space-y-3">
                  <label className="flex justify-between text-sm font-medium text-neutral-400">
                    <span>Top 10 Holders Concentration</span>
                    <span className="text-purple-400">{formData.top_10_holders_percent}%</span>
                  </label>
                  <input type="range" min="0" max="100" value={formData.top_10_holders_percent} onChange={(e) => setFormData({...formData, top_10_holders_percent: parseInt(e.target.value)})} className="w-full accent-purple-500" />
                </div>
                {/* Simplified Simulator Controls for brevity */}
                <div className="grid grid-cols-2 gap-4 pt-4">
                  <label className="flex items-center space-x-3 cursor-pointer">
                    <input type="checkbox" checked={formData.is_verified} onChange={(e) => setFormData({...formData, is_verified: e.target.checked})} className="w-5 h-5 rounded border-neutral-700 text-purple-500 bg-neutral-950 focus:ring-purple-500 focus:ring-offset-neutral-900" />
                    <span className="text-sm font-medium text-neutral-300">Contract Verified</span>
                  </label>
                  <label className="flex items-center space-x-3 cursor-pointer">
                    <input type="checkbox" checked={formData.mint_active} onChange={(e) => setFormData({...formData, mint_active: e.target.checked})} className="w-5 h-5 rounded border-neutral-700 text-purple-500 bg-neutral-950 focus:ring-purple-500 focus:ring-offset-neutral-900" />
                    <span className="text-sm font-medium text-neutral-300">Mint Active</span>
                  </label>
                </div>
              </>
            ) : (
              // --- LIVE ON-CHAIN UI ---
              <>
                <h2 className="text-xl font-semibold text-white mb-4 flex items-center gap-2">
                  <Search className="w-5 h-5 text-purple-400"/> Live DexScreener Scan
                </h2>
                <div className="space-y-3">
                  <label className="block text-sm font-medium text-neutral-400">Contract Address</label>
                  <input 
                    type="text" 
                    placeholder="e.g., 7gcYE1C589ySrxP2z2g..."
                    value={contractAddress}
                    onChange={(e) => setContractAddress(e.target.value)}
                    className="w-full bg-neutral-950 border border-neutral-800 rounded-lg p-4 text-white focus:ring-2 focus:ring-purple-500 outline-none font-mono text-sm"
                  />
                  <p className="text-xs text-neutral-500">Supports Solana, Ethereum, Base, and more.</p>
                </div>
              </>
            )}

            <button 
              onClick={runScan}
              disabled={loading || (mode === "live" && !contractAddress)}
              className="w-full py-4 mt-6 bg-purple-600 hover:bg-purple-700 text-white font-bold rounded-xl transition-all shadow-[0_0_20px_rgba(168,85,247,0.4)] disabled:opacity-50"
            >
              {loading ? "Agents Fetching On-Chain Data..." : "Run Multi-Agent Scan"}
            </button>
            {error && <p className="text-red-400 text-sm mt-2">{error}</p>}
          </div>

          {/* RIGHT: Results Panel (Unchanged) */}
          <div className="bg-neutral-900 p-8 rounded-2xl border border-neutral-800 shadow-xl flex flex-col justify-center min-h-[500px]">
            {!report && !loading && (
              <div className="text-center text-neutral-500">
                <ShieldAlert className="w-16 h-16 mx-auto mb-4 opacity-20" />
                <p>Enter a contract address to pull live DexScreener data.</p>
              </div>
            )}

            {loading && (
              <div className="text-center text-purple-400 animate-pulse">
                <Activity className="w-16 h-16 mx-auto mb-4 animate-spin-slow" />
                <p className="text-lg font-medium">Quant & Hype Agents analyzing blockchain...</p>
              </div>
            )}

            {report && !loading && (
              <div className="space-y-6 animate-in fade-in slide-in-from-bottom-4 duration-500">
                <div className="text-center mb-8">
                  <div className={`text-6xl font-black mb-2 ${report.risk_score > 70 ? 'text-red-500' : report.risk_score > 40 ? 'text-yellow-500' : 'text-green-500'}`}>
                    {report.risk_score}/100
                  </div>
                  <div className="text-sm tracking-widest uppercase text-neutral-500 font-bold">Risk Score</div>
                  <h3 className="text-2xl font-bold text-white mt-4 flex items-center justify-center gap-2">
                    {report.risk_score > 70 ? <Skull className="text-red-500"/> : <Rocket className="text-green-500"/>}
                    {report.verdict}
                  </h3>
                </div>

                <div className="space-y-4">
                  <div className="bg-neutral-950 p-4 rounded-lg border border-neutral-800/50">
                    <span className="text-xs uppercase font-bold text-purple-500 mb-1 block">On-Chain Quant Analysis</span>
                    <p className="text-sm text-neutral-300 leading-relaxed">{report.quant_analysis}</p>
                  </div>
                  <div className="bg-neutral-950 p-4 rounded-lg border border-neutral-800/50">
                    <span className="text-xs uppercase font-bold text-blue-500 mb-1 block">Market & Volume Analysis</span>
                    <p className="text-sm text-neutral-300 leading-relaxed">{report.hype_analysis}</p>
                  </div>
                  <div className="bg-red-950/20 p-4 rounded-lg border border-red-900/30">
                    <span className="text-xs uppercase font-bold text-red-400 mb-1 block">Final Warning</span>
                    <p className="text-sm text-red-200/80 leading-relaxed italic">{report.final_warning}</p>
                  </div>
                </div>
              </div>
            )}
          </div>

        </div>
      </div>
    </div>
  );
}