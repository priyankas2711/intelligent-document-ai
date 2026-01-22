def compute_confidence(fields):
    score = 0
    total = 6

    for key in ["dealer_name", "model_name", "horse_power", "asset_cost"]:
        if fields.get(key):
            score += 1

    if fields["signature"]["present"]:
        score += 1
    if fields["stamp"]["present"]:
        score += 1

    return round(score / total, 2)
