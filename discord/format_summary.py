def format_discord_summary(aggregates, username):
    lines = []
    lines.append(f"♟️ **Chess Summary — {username}**\n")

    # ------------------------
    # Openings
    # ------------------------
    lines.append("📚 **Opening Performance**")
    for opening, stats in aggregates["opening_performance"].items():
        lines.append(
            f"• **{opening}** — {stats['games']} games | "
            f"Avg eval drop: {stats['avg_eval_drop']:.2f}"
        )

    # ------------------------
    # Blunders
    # ------------------------
    lines.append("\n🚨 **Top Blunder Motifs**")
    for motif, count in aggregates["top_blunder_motifs"].items():
        lines.append(f"• {motif.replace('_', ' ').title()}: {count}")

    # ------------------------
    # Eval Trend
    # ------------------------
    lines.append("\n📉 **Average Eval Drop by Move**")
    eval_trend = aggregates["average_eval_drop_by_move"]
    for move, drop in list(eval_trend.items())[:5]:
        lines.append(f"• Move {move}: {drop:.2f}")

    return "\n".join(lines)
