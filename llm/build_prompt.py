def build_llm_prompt(aggregates, username):
    opening_perf = aggregates["opening_performance"]
    blunders = aggregates["top_blunder_motifs"]
    eval_trend = aggregates["average_eval_drop_by_move"]

    prompt = f"""
You are a chess coach analyzing games for player "{username}".

Here is the player's recent performance data:

Opening Performance:
"""

    for opening, stats in opening_perf.items():
        prompt += (
            f"- {opening}: {stats['games']} games, "
            f"average eval drop {stats['avg_eval_drop']:.2f}\n"
        )

    prompt += "\nTop Blunder Motifs:\n"
    for motif, count in blunders.items():
        prompt += f"- {motif.replace('_', ' ')}: {count}\n"

    prompt += "\nAverage Evaluation Drop by Move Number:\n"
    for move, drop in list(eval_trend.items())[:10]:
        prompt += f"- Move {move}: {drop:.2f}\n"

    prompt += """
Based on this data:
1. Explain why some openings perform worse than others.
2. Identify the main underlying causes of evaluation loss.
3. Give 2–3 concrete training recommendations tailored to this player.

Keep the response concise, practical, and instructional.
"""

    return prompt.strip()
