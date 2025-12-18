def detect_motif(evaluation):
    """
    Heuristic motif detection based on eval swing and game phase.
    This will later be replaced or augmented by an LLM.
    """

    delta = evaluation["delta"]
    move_number = evaluation["move_number"]

    # Big eval drop early = opening mistake
    if move_number <= 12 and delta <= -1.5:
        return "opening_mistake"

    # Big drop late = time trouble / fatigue
    if move_number >= 25 and delta <= -2.0:
        return "time_trouble"

    # Medium-large drop midgame
    if 12 < move_number < 25 and delta <= -1.5:
        return "tactical_oversight"

    # Small but consistent drops
    if -1.0 >= delta > -2.0:
        return "positional_inaccuracy"

    return "unknown"