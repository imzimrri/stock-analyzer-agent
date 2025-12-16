import yfinance as yf
import pandas as pd

def get_data(symbol, period='1y'):
    """Fetches historical data for the symbol."""
    try:
        data = yf.Ticker(symbol).history(period=period)
        if data.empty:
            return None
        return data
    except Exception as e:
        print(f"Error fetching data for {symbol}: {e}")
        return None

def get_ma(data, window=50):
    """Calculates Moving Average."""
    if data is None or len(data) < window:
        return None
    return data['Close'].rolling(window=window).mean()

def get_rsi(data, window=14):
    """Calculates RSI."""
    if data is None or len(data) < window:
        return None
    
    delta = data['Close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=window).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=window).mean()
    
    rs = gain / loss
    rsi = 100 - (100 / (1 + rs))
    return rsi.iloc[-1] # Return latest RSI value

def get_financials(symbol):
    """Fetches basic valuation metrics."""
    try:
        ticker = yf.Ticker(symbol)
        info = ticker.info
        return {
            'market_cap': info.get('marketCap'),
            'pe_ratio': info.get('trailingPE'),
            'forward_pe': info.get('forwardPE'),
            'sector': info.get('sector'),
            'summary': info.get('longBusinessSummary')
        }
    except Exception as e:
        print(f"Error fetching financials for {symbol}: {e}")
        return None

def volume_spike(data, window=20):
    """Checks for volume spike (current volume vs avg)."""
    if data is None or len(data) < window:
        return None
    avg_vol = data['Volume'].rolling(window=window).mean()
    current_vol = data['Volume'].iloc[-1]
    last_avg = avg_vol.iloc[-1]
    
    if last_avg == 0: return 0
    return (current_vol / last_avg) - 1 # Percentage above average
