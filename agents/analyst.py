from openai import OpenAI
import os

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

def analyst_agent(symbol, data, ma_50, rsi_val):
    """
    Analyzes technical indicators and returns a technical view.
    """
    if data is None:
        return "No data available for analysis."

    last_price = data['Close'].iloc[-1]
    
    prompt = f"""
    You are a Technical Analyst. Analyze {symbol} based on the following data:
    - Current Price: {last_price:.2f}
    - 50-day Moving Average: {ma_50.iloc[-1] if ma_50 is not None else 'N/A':.2f}
    - RSI (14): {rsi_val:.2f}
    
    Provide a concise technical analysis (max 3 sentences).
    Determine if the trend is Bullish, Bearish, or Neutral.
    """
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini", # or gpt-3.5-turbo
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error in Analyst Agent: {e}"
