from motifs import detect_motif

def classify_move(delta):
    if delta <= -2.0:
        return "blunder"
    elif delta <= -1.0:
        return "mistake"
    elif delta <= -0.5:
        return "inaccuracy"
    return "ok"


def annotate_evaluations(evaluations):
    for e in evaluations:
        e["classification"] = classify_move(e["delta"])
        e["motif"] = detect_motif(e)
    return evaluations


def find_loss_point(evaluations):
    for e in evaluations:
        if e["eval_after"] <= -1.5:
            return e["move_number"]
    return None
