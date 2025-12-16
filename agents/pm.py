from openai import OpenAI
import os

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

def pm_agent(symbol, analyst_output, financials):
    """
    Synthesizes technical analysis with fundamentals to give a recommendation.
    """
    financials_str = "N/A"
    if financials:
        financials_str = f"""
        - Market Cap: {financials.get('market_cap', 'N/A')}
        - PE Ratio: {financials.get('pe_ratio', 'N/A')}
        - Sector: {financials.get('sector', 'N/A')}
        """

    prompt = f"""
    You are a Portfolio Manager. Make a trading decision for {symbol} based on:
    
    1. Technical Analysis (from Analyst):
    {analyst_output}
    
    2. Fundamentals:
    {financials_str}
    
    Provide a final recommendation (BUY, SELL, HOLD) and a brief reasoning (max 3 sentences).
    Format the output as Markdown.
    """
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error in PM Agent: {e}"
