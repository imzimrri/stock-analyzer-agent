text
# Stock Analyzer Agent - Front-End Spec.md

## User Experience Overview
Single-page Streamlit dashboard delivers instant stock analysis through intuitive input → analyze → insights flow. Mobile-responsive, zero-learning-curve design prioritizes speed for traders. 3-click workflow: symbol → Analyze → actionable signals. [file:1]

## User Journeys

Primary Flow (15s):

Enter "AAPL" → Auto-complete symbols

CLICK "Analyze" → Loading spinner + chart renders

Read: Chart + Agent Signals + Buy/Sell Strength

Sidebar: History toggle + Multi-symbol compare

text

## UI Wireframes & Components

┌─────────────────────────────┐
│ STOCK ANALYZER AGENT │
├─────────────┬───────────────┤
│ AAPL │ [ANALYZE] │ ← Input + Primary CTA
│ │ │
├─────────────────────────────┤
│ 📈 1Y Chart + 50d MA │ ← Interactive Plotly
│ │
├─────────────────────────────┤
│ 🟢 BULLISH (85%) │ ← Agent Consensus
│ - MA Crossover: BUY │
│ - RSI 65: Neutral │
│ - Volume: +20% Spike │
│ │
├─────────────────────────────┤
│ 💬 Chat History │ ← Persistent Memory
│ > AAPL: Bullish (2min ago) │
└─────────────────────────────┘

text

## Component Specifications

| Component | Type | Props | Behavior |
|-----------|------|-------|----------|
| **Symbol Input** | `st.text_input` | placeholder="AAPL, TSLA...", autocomplete | Symbol validation, recent symbols dropdown |
| **Analyze Button** | `st.button` | "🚀 Analyze", primary=True, use_container_width | Full-width, green (#10B981), spinner on load |
| **Price Chart** | `plotly.line_chart` | data['Close'], overlay MA | Zoom, hover=price/date, responsive |
| **Signal Cards** | `st.metric`/`st.columns` | RSI, MA, Volume | Color-coded (🟢🟡🔴), strength % |
| **Agent Output** | `st.markdown` | analysis_text, danger_set() | Collapsible, copy-to-clipboard |
| **History Sidebar** | `st.sidebar` | session_state.history | Toggle symbols, clear all, export CSV |

## Design System

Colors:

Primary: #10B981 (Emerald) - Analyze, Bullish

Warning: #F59E0B (Amber) - Neutral

Danger: #EF4444 (Red) - Bearish

Background: #0F172A (Slate 900)

Card: #1E293B (Slate 800)

Typography:

Title: 24px bold

Signals: 18px semibold

Body: 14px regular

Spacing:

Sections: 2rem vertical padding

Cards: 1.5rem gap

Responsive: Mobile-first (320px min-width)

text

## Interaction Patterns

**Real-time Feedback**:
Input "AAPL" → Live symbol validation ✓/✗
Analyze CLICK → 2s spinner → Chart fade-in
Hover chart → Crosshair + price tooltip
Signal click → Copy recommendation to clipboard

text

**Micro-interactions**:
- Button pulse on hover
- Chart smooth zoom transitions
- Success toast: "Analysis copied!"
- Error shake: "Invalid symbol"

## Accessibility & Mobile

| Feature | Implementation |
|---------|----------------|
| Keyboard nav | Tab through input → button → history |
| Screen reader | ARIA labels on charts, signals |
| High contrast | WCAG AA compliant colors |
| Touch targets | 48px min button size |
| Responsive | Collapses to single column <768px |

## State Management Visual

st.session_state Flow:
User Input → {symbol: "AAPL"}
↓
Analysis → {history: [{symbol, analysis, timestamp}]}
↓
Render → Sidebar toggle + Multi-chart compare

text

## AI-Generated UI Prompt (v0.dev)

"Streamlit stock analyzer dashboard. Dark theme (#0F172A). Top: large search input + green Analyze button. Center: interactive 1Y stock chart with MA overlay. Below: 3 signal cards (RSI, MA, Volume) color-coded green/yellow/red with strength %. Sidebar: chat history list. Clean, trader-focused, mobile-responsive."

text

## Success Criteria
- **3-click analysis** complete
- **Mobile works** without zoom/pinch
- **Chart interactive** zoom + hover precise
- **History persists** across refreshes
- **Copy-to-clipboard** signals work
- **Zero config** styling (pure Streamlit)