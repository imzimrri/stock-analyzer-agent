import streamlit as st
from dotenv import load_dotenv

# Load env variables BEFORE importing agents
load_dotenv()

import plotly.graph_objects as go
from agents.orchestrator import orchestrator
import pandas as pd

# Page Config
st.set_page_config(page_title="Stock Analyzer Agent", page_icon="📈", layout="wide")

# Session State for History
if 'history' not in st.session_state:
    st.session_state.history = []

def render_chart(symbol, data, ma_50):
    """Renders the price chart with MA overlay."""
    fig = go.Figure()
    
    # Candlestick
    fig.add_trace(go.Scatter(x=data.index, y=data['Close'], mode='lines', name='Price', line=dict(color='#10B981')))
    
    # MA 50
    if ma_50 is not None:
        fig.add_trace(go.Scatter(x=ma_50.index, y=ma_50, mode='lines', name='50d MA', line=dict(color='orange', width=1)))
        
    fig.update_layout(
        title=f"{symbol} 1Y Price Chart",
        template='plotly_dark',
        height=500,
        margin=dict(l=0, r=0, t=40, b=0)
    )
    return fig

# Sidebar - History
st.sidebar.title("💬 Analysis History")
if st.session_state.history:
    for item in reversed(st.session_state.history):
        with st.sidebar.expander(f"{item['symbol']} - {item['time']}"):
            st.markdown(f"**Signal:** {item['recommendation']}")

# Main UI
st.title("📈 Stock Analyzer Agent")

col1, col2 = st.columns([3, 1])
with col1:
    symbol = st.text_input("Enter Stock Symbol", placeholder="AAPL, TSLA, NVDA...").upper()
with col2:
    st.write("") # Spacer
    st.write("")
    analyze_btn = st.button("🚀 Analyze", type="primary", use_container_width=True)

if analyze_btn and symbol:
    with st.spinner(f"Analyzing {symbol}... (Agents: Analyst → PM)"):
        # Run Orchestrator
        result = orchestrator(symbol)
        
        if "error" in result:
            st.error(result['error'])
        else:
            # Display Metrics
            m1, m2, m3 = st.columns(3)
            current_price = result['data']['Close'].iloc[-1]
            prev_price = result['data']['Close'].iloc[-2]
            delta = current_price - prev_price
            
            m1.metric("Price", f"${current_price:.2f}", f"{delta:.2f}")
            m1.metric("RSI (14)", f"{result['rsi']:.1f}", None)
            m3.metric("Vol Spike", f"{result['vol_spike']*100:.1f}%", None)
            
            # Chart
            st.plotly_chart(render_chart(symbol, result['data'], result['ma_50']), use_container_width=True)
            
            # Agent Outputs
            with st.container():
                st.subheader("🤖 Agent Insights")
                
                tab1, tab2 = st.tabs(["🏛️ Portfolio Manager", "📊 Technical Analyst"])
                
                with tab1:
                    st.markdown(result['pm_view'])
                    
                with tab2:
                    st.markdown(result['analyst_view'])
                    if result['financials']:
                        st.markdown("---")
                        st.json(result['financials'])
            
            # Save to History (Simplified for MVP)
            import datetime
            recommendation = "View Report" # In a real app, parse "BUY/SELL" from PM output
            st.session_state.history.append({
                "symbol": symbol,
                "time": datetime.datetime.now().strftime("%H:%M:%S"),
                "recommendation": recommendation
            })
