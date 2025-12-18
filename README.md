# ♟️ Chess Analyzer with LLM Insights & Discord Summaries

A personal chess analysis system that pulls your Chess.com games, analyzes them with Stockfish, aggregates performance trends, and delivers natural-language coaching insights via an LLM to Discord.

This project demonstrates **data ingestion**, **engine-based analysis**, **LLM reasoning**, and **automation-ready architecture**.

---

## 🚀 Features

### Game Ingestion
- Fetches recent **rapid games** from the Chess.com public API
- Extracts PGNs, metadata, ECO codes, and opening information

### Engine Analysis
- Uses **Stockfish** for move-by-move evaluation
- Identifies:
  - evaluation swings
  - blunders, mistakes, inaccuracies
  - game loss points

### Aggregated Insights
- Average evaluation drop by move number
- Opening performance analysis
- Top blunder motifs across games

### LLM Coaching Layer
- Feeds structured analytics into an LLM
- Produces human-readable insights such as:
  - why certain openings underperform
  - common causes of evaluation loss
  - targeted training recommendations

### Discord Integration
- Posts summaries and coaching insights to Discord
- Automatically splits messages to respect Discord’s 2000-character limit

---

## 📁 Project Structure

chess_analyzer/
├── aggregate.py # Aggregate analytics across games
├── analysis.py # Evaluation annotation & loss detection
├── build_full_eco.py # Build ECO/opening reference data
├── config.py # Central configuration
├── engine.py # Stockfish integration
├── fetch_games.py # Chess.com API client
├── parse_games.py # PGN parsing & metadata extraction
├── motifs.py # Blunder motif classification
├── opening_detector.py # Resolve opening names from ECO
│
├── llm/
│ ├── client.py # OpenAI client wrapper
│ └── build_prompt.py # Prompt construction
│
├── discord/
│ └── send_discord.py # Discord webhook sender
│
├── resources/
│ ├── eco_openings.json # ECO → opening mapping
│ └── *.tsv # Opening reference data
│
├── run_init.py # Full analysis pipeline
├── send_summary.py # Discord aggregate summary
├── send_llm_insight.py # LLM coaching insight
├── test_stockfish.py # Stockfish sanity test
└── README.md

yaml
Copy code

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
🔐 Environment Variables
Create a .env file in the project root:

env
Copy code
CHESS_USERNAME=your_chesscom_username
OPENAI_API_KEY=sk-...
DISCORD_WEBHOOK_URL=https://discord.com/api/webhooks/...
STOCKFISH_PATH=/path/to/stockfish
.env is intentionally ignored by Git.

▶️ Usage
1️⃣ Run the Full Analysis Pipeline
Fetch games, analyze with Stockfish, and compute aggregates:

bash
Copy code
python run_init.py
2️⃣ Send Aggregate Summary to Discord
bash
Copy code
python send_summary.py
3️⃣ Generate LLM Coaching Insight
bash
Copy code
python send_llm_insight.py
This posts a natural-language coaching breakdown to Discord based on your aggregated data.

💬 Example Output
Opening Performance

Petrov Defense — stable, low evaluation loss

Vienna Game — higher volatility, early drops

Top Blunder Motifs

Tactical oversights

Time trouble

Opening mistakes

LLM Insight

“Your Vienna games tend to enter sharp middlegames early, where time pressure and calculation errors amplify evaluation loss…”

🧠 Design Philosophy
Deterministic analysis first, LLM interpretation second

LLMs are used for explanation, not calculation

Cost-controlled model selection (nano → larger models later)

Clear separation between data, analysis, and delivery layers

🗺️ Roadmap
Planned upgrades:

Weekly automated summaries via AWS EventBridge + Lambda

Opening-specific coaching insights

Per-game LLM explanations

Historical trend tracking

Optional AWS Bedrock integration

👤 Author
Built by n1ops as a learning project focused on:

applied LLM systems

cloud-ready architecture

personal performance analytics

