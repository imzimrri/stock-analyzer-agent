import os
from dotenv import load_dotenv

# Load env variables including OPENAI_API_KEY from .env
load_dotenv()

from agents.orchestrator import orchestrator

def test_orchestrator():
    print("Testing Orchestrator with AAPL...")
    try:
        # We might fail on OpenAI call if no key, but we want to see if it reaches that point
        # or if tools fail.
        result = orchestrator("AAPL")
        
        if "error" in result:
            print(f"Orchestrator returned error: {result['error']}")
        else:
            print("Orchestrator successful!")
            print(f"Symbol: {result['symbol']}")
            print(f"Price: {result['data']['Close'].iloc[-1]:.2f}")
            print(f"RSI: {result['rsi']:.2f}")
            print("Analyst View (Preview):", result['analyst_view'][:50] + "...")
            
    except Exception as e:
        print(f"Test failed with exception: {e}")

if __name__ == "__main__":
    test_orchestrator()
