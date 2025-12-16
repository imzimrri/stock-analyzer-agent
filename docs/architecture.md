text
# Stock Analyzer Agent - Architecture.md

## System Overview
Single-file Streamlit app (50 LOC) orchestrates sequential BMad agents with yfinance backend. Session state provides persistent memory. Deployable in 60s via `streamlit run app.py`. Scales to production with Redis + Docker. [file:1]

┌─────────────────┐ ┌──────────────────┐ ┌─────────────────┐
│ Streamlit UI │───▶│ Orchestrator │───▶│ yfinance API │
│ (app.py) │ │ (Sequential) │ │ (Custom Tools) │
└─────────┬───────┘ └──────┬──────────┘ └─────────────────┘
│ │
▼ ▼
┌─────────────────┐ ┌──────────────────┐
│ Session State │◀──▶│ Agent Memory │
│ (Chat History) │ │ (Analysis Log) │
└─────────────────┘ └──────────────────┘

text

## Tech Stack Decision Matrix

| Component | Selected | Alternatives | Rationale |
|-----------|----------|--------------|-----------|
| Framework | Streamlit | Gradio, Dash | Zero-config, reactive, charts native |
| Data | yfinance | Alpha Vantage | Free, real-time, Python native |
| Agents | BMad Sequential | LangChain | 30-min MVP, proven handoff pattern |
| Charts | plotly | Matplotlib | Interactive, Streamlit optimized |
| Memory | st.session_state | Redis | MVP simple, scales later |
| Deploy | Railway | Vercel, Render | Streamlit native, $5/mo |

## Data Flow & Agent Pipeline

User: "AAPL" → st.text_input

CLICK → orchestrator(symbol)
↓ Sequential Agents
Analyst → get_ma(data), get_rsi(data) → "Bullish crossover"
PM → prioritize_signals() → "High conviction BUY"
Orchestrator → format_output() → render

st.line_chart(data) + st.write(analysis)

st.session_state.history.append(analysis)

text

## Key Implementation Files

stock-analyzer/
├── app.py # 50 LOC: UI + orchestrator
├── tools/
│ └── stock.py # get_ma(), get_rsi(), volume_spike()
├── agents/
│ ├── orchestrator.py # Sequential delegation
│ ├── analyst.py # Technical analysis
│ └── pm.py # Signal prioritization
├── requirements.txt # streamlit yfinance pandas plotly
└── docs/
├── prd.md # This project validated
└── architecture.md # Current doc

text

## Core Agent Functions

tools/stock.py - Custom Tools
def get_ma(symbol, period="50d"):
data = yf.Ticker(symbol).history(period=period)
return data['Close'].mean()

def get_rsi(symbol, period=14):
data = yf.download(symbol, period="3mo")
return talib.RSI(data['Close'], timeperiod=period)[-1]

agents/orchestrator.py - Sequential Pipeline
def orchestrator(symbol):
analyst_output = analyst_agent(symbol) # Agent 1
pm_output = pm_agent(analyst_output) # Agent 2
return f"{pm_output}\nTechnical: {analyst_output}"

text

## Session State Schema
st.session_state = {
"chat_history": [], # [{"symbol": "AAPL", "analysis": "..."}]
"symbols": [], # ["AAPL", "TSLA"]
"current_analysis": {} # {"ma": 150.2, "rsi": 65.3}
}

text

## Deployment & Constraints

**Local**: `pip install -r requirements.txt && streamlit run app.py`
**Production**:
Dockerfile:
FROM python:3.11-slim
COPY . /app
RUN pip install -r requirements.txt
EXPOSE 8501
CMD ["streamlit", "run", "app.py", "--server.port=8501"]

text

**Rate Limits**: yfinance 2000 calls/day → Cache in Redis for prod
**Memory**: st.session_state 200MB → Prune history > 50 analyses

## Technical Debt & Gotchas
- No error handling for invalid symbols (yfinance fails silently)
- Single-threaded → 1 analysis at a time
- No caching → Rate limit risk at scale
- Hardcoded periods (50d MA, 14d RSI)

## Development Commands
npm install -g streamlit # or pip
streamlit run app.py # Port 8501
streamlit run app.py --server.port 3000 # Custom port

text

## Scaling Path
1. **MVP+**: Redis for session state, caching
2. **Prod**: Docker + Railway/Heroku, parallel agents
3. **Enterprise**: Multi-region yfinance proxies, user auth