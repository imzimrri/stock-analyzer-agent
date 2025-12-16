# Stock Analyzer Agent - PRD.md

## Product Overview
**Stock Analyzer Agent** provides instant, AI-powered stock analysis through a Streamlit dashboard. Combines real-time market data (yfinance) with sequential LLM agents (Analyst → PM → Orchestrator) for actionable trading insights. Targets retail traders and AI developers prototyping agent systems. MVP delivers core analysis in <30s with persistent chat memory. [file:1]

## Target Users
- Retail day traders needing quick technical signals
- Portfolio managers monitoring multiple symbols
- AI/ML developers prototyping multi-agent Streamlit apps
- Finance students learning technical analysis

## Key Value Propositions
1. **Speed**: Analysis in seconds vs manual charting
2. **Intelligence**: Multi-agent reasoning (technical + strategic)
3. **Persistence**: Chat history + session memory
4. **Extensible**: Custom tools + agent pipeline

## MVP Epics & Stories

### Epic 1: Core Analysis Engine (P0)
**Business Value**: Primary user workflow  
**Technical Effort**: 15 min

| Story | Description | AC | Status |
|-------|-------------|----|--------|
| 1.1 | As trader, input AAPL → see 1Y price chart + 50d MA overlay | Chart renders, MA accurate, responsive | Draft |
| 1.2 | As user, click Analyze → get 3-agent breakdown (technical/market/strategy) | Sequential agents execute, results displayed | Draft |
| 1.3 | As user, see RSI/MACD signals with buy/sell strength | Indicators computed correctly, color-coded | Draft |

### Epic 2: Multi-Agent Pipeline (P0)
**Business Value**: AI differentiation  
**Technical Effort**: 10 min

| Story | Description | AC | Status |
|-------|-------------|----|--------|
| 2.1 | Orchestrator delegates Analyst → PM → final recommendation | Agent handoff logged, coherent output | Draft |
| 2.2 | Custom tools: get_ma(), get_rsi(), volume_spike() | Tools return correct values, error handling | Draft |

### Epic 3: Session Memory (P1)
**Business Value**: UX persistence  
**Technical Effort**: 5 min

| Story | Description | AC | Status |
|-------|-------------|----|--------|
| 3.1 | Chat history persists across page refreshes | st.session_state stores analysis | Pending |
| 3.2 | Multi-symbol comparison history | Toggle between symbols in sidebar | Pending |

## Non-Functional Requirements
| Category | Requirement | Metric |
|----------|-------------|--------|
| Performance | Analysis complete | <30s |
| Availability | Uptime | 95% |
| Scale | Concurrent users | 100 |
| Data | Symbol support | 5000+ |

## Technical Constraints
- yfinance rate limits: 2000 calls/day
- Streamlit session_state: 200MB max
- No user auth (MVP)

## Success Metrics
- **Engagement**: 5+ analyses/session
- **Retention**: 70% return in 7 days  
- **Performance**: 95% <30s response
- **Adoption**: 100 weekly active users

## Out of Scope (MVP)
- Real-time alerts/notifications
- Backtesting/portfolio simulation
- Social sentiment analysis
- User authentication
- Mobile optimization

## Dependencies
- yfinance API (free)
- LLM provider (Grok/OpenAI)
- Streamlit hosting (Railway/Render)

**Next Steps**: Architect creates architecture.md → PO validates → Shard for dev stories [file:1]
