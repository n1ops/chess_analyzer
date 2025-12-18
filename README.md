# ♟️ Chess Analyzer with LLM Coaching & Discord Summaries

A personal chess analysis pipeline that pulls Chess.com games, analyzes them with Stockfish, aggregates performance trends, and generates natural-language coaching insights via an LLM, delivered directly to Discord.

This project demonstrates **engine-based analysis**, **structured analytics**, **LLM reasoning**, and **automation-ready design**.

---

## ✨ Key Capabilities

### Game Ingestion
- Fetches recent **rapid games** from the Chess.com public API
- Extracts PGNs, metadata, ECO codes, and opening information

### Engine Analysis
- Uses **Stockfish** for move-by-move evaluation
- Detects:
  - evaluation swings
  - blunders, mistakes, inaccuracies
  - game loss points

### Aggregated Analytics
- Average evaluation drop by move number
- Opening performance comparison
- Top blunder motifs across recent games

### LLM Coaching Layer
- Feeds structured analytics into an LLM
- Produces concise coaching insights:
  - why certain openings underperform
  - common causes of evaluation loss
  - targeted training recommendations

### Discord Integration
- Posts summaries and coaching insights to Discord
- Automatically splits messages to respect Discord’s 2000-character limit

---

## 🗂️ Project Layout

```
chess_analyzer/
├── aggregate.py
├── analysis.py
├── build_full_eco.py
├── config.py
├── engine.py
├── fetch_games.py
├── parse_games.py
├── motifs.py
├── opening_detector.py
│
├── llm/
│   ├── client.py
│   └── build_prompt.py
│
├── discord/
│   └── send_discord.py
│
├── resources/
│   ├── eco_openings.json
│   └── *.tsv
│
├── run_init.py
├── send_summary.py
├── send_llm_insight.py
├── test_stockfish.py
└── README.md
```

---

## ⚙️ Requirements

- Python **3.10+**
- Stockfish (local binary)
- Chess.com public profile
- OpenAI API key
- Discord webhook URL

### Python Dependencies
```bash
pip install requests python-chess python-dotenv openai
```

---

## 🔐 Environment Configuration

Create a `.env` file in the project root:

```env
CHESS_USERNAME=your_chesscom_username
OPENAI_API_KEY=sk-...
DISCORD_WEBHOOK_URL=https://discord.com/api/webhooks/...
STOCKFISH_PATH=/absolute/path/to/stockfish
```

> The `.env` file is intentionally excluded from version control.

---

## ▶️ Running the Project

### 1️⃣ Analyze Games & Build Aggregates
Fetch games, run Stockfish analysis, and compute summary statistics:

```bash
python run_init.py
```

---

### 2️⃣ Send Aggregate Summary to Discord
Posts opening performance, blunder motifs, and evaluation trends:

```bash
python send_summary.py
```

---

### 3️⃣ Generate LLM Coaching Insight
Produces a natural-language coaching breakdown based on your data:

```bash
python send_llm_insight.py
```

---

## 🧠 Example Output

**Opening Performance**
- Petrov Defense — stable, low evaluation loss
- Vienna Game — higher volatility, early eval drops

**Top Blunder Motifs**
- Tactical oversights
- Time trouble
- Opening mistakes

**LLM Insight**
> “Your Vienna games tend to enter sharp middlegames early, where time pressure and calculation errors amplify evaluation loss…”

---

## 🧩 Design Principles

- Deterministic analysis first, LLM interpretation second
- LLMs are used for **explanation**, not calculation
- Cost-aware model usage (nano → larger models later)
- Clear separation between analysis, aggregation, and delivery layers

---

## 🛣️ Roadmap

Planned next steps:

- Weekly automated summaries (AWS EventBridge + Lambda)
- Opening-specific coaching insights
- Per-game LLM explanations
- Long-term trend tracking
- Optional AWS Bedrock integration

---

## 👤 Author

Built by **n1ops** as a hands-on project exploring:

- applied LLM systems
- engine-driven analytics
- automation-ready architecture
