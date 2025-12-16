# Stock Analyzer Agent 📈

An AI-powered stock analysis dashboard that provides instant technical and fundamental insights using a multi-agent architecture.

## 🚀 How It Works
The application uses a **Sequential Multi-Agent** pattern to analyze stocks:

1. **User Input**: You enter a stock symbol (e.g., AAPL).
2. **Orchestrator**: The central controller fetches real-time market data via `yfinance`.
3. **Analyst Agent**:
   - Analyzes technical indicators (Price, 50-day SMA, RSI, Volume).
   - Generates a "Bullish", "Bearish", or "Neutral" signal.
4. **Portfolio Manager (PM) Agent**:
   - Reviews the Analyst's signal.
   - Considers fundamental metrics (PE Ratio, Market Cap).
   - issuing a final trading recommendation.

## 🛠️ Architecture
- **Frontend**: Streamlit (Python)
- **Backend Agents**: OpenAI GPT-4o-mini
- **Data Source**: Yahoo Finance API
- **Visualization**: Plotly Interactive Charts

## 🚦 Getting Started

### 1. Prerequisites
- Python 3.10+
- An OpenAI API Key

### 2. Setup
1. **Clone/Download** the repository.
2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Configure Environment**:
   - Ensure your `.env` file contains your OpenAI key:
     ```
     OPENAI_API_KEY=sk-...
     ```

### 3. Run the App
Launch the dashboard:
```bash
python3 -m streamlit run app.py
```

## 📂 Project Structure
- `app.py`: Main UI application.
- `agents/`: Contains agent logic (`analyst.py`, `pm.py`, `orchestrator.py`).
- `tools/`: Data fetching functions (`stock.py`).
- `.env`: Environment configuration.
