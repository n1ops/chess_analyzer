from collections import defaultdict, Counter

def average_eval_drop_by_move(all_evals):
    buckets = defaultdict(list)

    for evals in all_evals:
        for e in evals:
            buckets[e["move_number"]].append(e["delta"])

    return {
        move: round(sum(deltas) / len(deltas), 3)
        for move, deltas in sorted(buckets.items())
    }


def top_blunder_motifs(all_evals, min_delta=-1.5):
    counter = Counter()

    for evals in all_evals:
        for e in evals:
            if e["delta"] <= min_delta:
                motif = e.get("motif", "unknown")
                counter[motif] += 1

    return dict(counter.most_common())


def opening_performance(games):
    openings = defaultdict(lambda: {
        "games": 0,
        "losses": 0,
        "total_eval_drop": 0.0
    })

    for g in games:
        opening = g["opening"] or "Unknown"
        openings[opening]["games"] += 1

        if g["result"] == "loss":
            openings[opening]["losses"] += 1

        total_delta = sum(e["delta"] for e in g["evaluations"])
        openings[opening]["total_eval_drop"] += total_delta

    return {
        opening: {
            "games": v["games"],
            "loss_rate": round(v["losses"] / v["games"], 2),
            "avg_eval_drop": round(v["total_eval_drop"] / v["games"], 2)
        }
        for opening, v in openings.items()
    }
