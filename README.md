♟️ Chess Analyzer with LLM Insights & Discord Summaries

A personal chess analysis system that pulls your Chess.com games, analyzes them with Stockfish, aggregates performance trends, and delivers human-readable coaching insights via an LLM to Discord.

This project combines data engineering, engine-based analysis, LLM reasoning, and automation-ready architecture.

🚀 Features
✅ Game Ingestion

Fetches recent rapid games from the Chess.com public API

Extracts PGN, metadata, ECO codes, and openings

♞ Engine Analysis

Uses Stockfish for move-by-move evaluation

Detects:

evaluation swings

blunders, mistakes, inaccuracies

loss points in games

📊 Aggregated Insights

Average evaluation drop by move number

Opening performance analysis

Top blunder motifs across games

🧠 LLM Coach Layer

Feeds structured analytics into an LLM

Generates natural-language coaching insights such as:

why certain openings perform worse

common causes of evaluation loss

targeted training recommendations

💬 Discord Integration

Automatically posts summaries and insights to Discord

Handles Discord’s 2000-character message limit safely

🗂️ Project Structure
chess_analyzer/
├── aggregate.py           # Aggregate analytics across games
├── analysis.py            # Evaluation annotation & loss detection
├── build_full_eco.py      # Build ECO/opening reference data
├── config.py              # Central configuration
├── engine.py              # Stockfish integration
├── fetch_games.py         # Chess.com API client
├── parse_games.py         # PGN parsing & metadata extraction
├── motifs.py              # Blunder motif classification
├── opening_detector.py   # Resolve opening names from ECO
│
├── llm/
│   ├── client.py          # OpenAI client wrapper
│   ├── build_prompt.py    # Prompt construction
│
├── discord/
│   └── send_discord.py    # Discord webhook sender
│
├── resources/
│   ├── eco_openings.json  # ECO → opening mapping
│   └── *.tsv              # Opening reference data
│
├── run_init.py            # Full analysis pipeline
├── send_summary.py        # Discord summary sender
├── send_llm_insight.py    # LLM coach insight sender
├── test_stockfish.py      # Stockfish sanity test
├── .gitignore
└── README.md

⚙️ Requirements

Python 3.10+

Stockfish (local binary)

Chess.com public profile

OpenAI API key

Discord webhook URL

Python dependencies
pip install requests python-chess python-dotenv openai

🔐 Environment Variables

Create a .env file in the project root:

CHESS_USERNAME=your_chesscom_username
OPENAI_API_KEY=sk-...
DISCORD_WEBHOOK_URL=https://discord.com/api/webhooks/...
STOCKFISH_PATH=/path/to/stockfish


⚠️ .env is intentionally gitignored.

▶️ How to Run
1️⃣ Run Full Analysis Pipeline

Fetch games, analyze with Stockfish, and compute aggregates:

python run_init.py


This generates:

raw game data

per-game evaluations

aggregated analytics

2️⃣ Send Aggregate Summary to Discord
python send_summary.py

3️⃣ Generate LLM Coaching Insight
python send_llm_insight.py


This sends a natural-language coaching breakdown to Discord based on your data.

🧠 Example Output (Discord)

Opening Performance

Petrov Defense — stable, low eval loss

Vienna Game — higher volatility, early drops

Blunder Motifs

Tactical oversights

Time trouble

Opening mistakes

LLM Insight

“Your Vienna games tend to enter sharp middlegames early, where time pressure and calculation errors amplify evaluation loss…”

🛠️ Design Philosophy

Deterministic analysis first, LLM second

LLM used for interpretation, not raw calculation

Cost-controlled model selection (nano → larger models later)

Clean separation of data, analysis, and delivery layers

🔮 Roadmap

Planned upgrades:

Weekly automated summaries via AWS EventBridge + Lambda

Opening-specific coaching threads

Per-game LLM explanations

Historical trend tracking

Optional AWS Bedrock integration

📌 Notes

Chess.com API is public and rate-limited

LLM model is configurable (currently optimized for low-cost testing)

Discord messages are auto-split to respect platform limits

👤 Author

Built by n1ops as a learning project focused on:

AWS-ready architecture

applied LLM systems

personal data analytics