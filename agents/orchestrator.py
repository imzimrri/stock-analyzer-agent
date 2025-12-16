from tools.stock import get_data, get_ma, get_rsi, get_financials, volume_spike
from agents.analyst import analyst_agent
from agents.pm import pm_agent

def orchestrator(symbol):
    """
    Coordinating the flow: Tools -> Analyst -> PM.
    """
    # 1. Fetch Data
    data = get_data(symbol)
    if data is None:
        return {
            "error": f"Could not fetch data for {symbol}",
            "data": None
        }
    
    # 2. Calculate Indicators
    ma_50 = get_ma(data)
    rsi_val = get_rsi(data)
    vol_spike = volume_spike(data)
    financials = get_financials(symbol)
    
    # 3. Agent 1: Analyst
    analyst_output = analyst_agent(symbol, data, ma_50, rsi_val)
    
    # 4. Agent 2: PM
    pm_output = pm_agent(symbol, analyst_output, financials)
    
    return {
        "symbol": symbol,
        "data": data,
        "ma_50": ma_50,
        "rsi": rsi_val,
        "vol_spike": vol_spike,
        "financials": financials,
        "analyst_view": analyst_output,
        "pm_view": pm_output
    }
