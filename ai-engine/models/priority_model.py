
def calculate_priority(report):
    """
    Classe un signalement selon des règles explicites.
    Ce classement est une aide au tri, pas une décision de secours.
    """

    score = 0
    reasons = []

    damage_type = report["damage_type"]
    people_affected = report["people_affected"]
    urgent_needs = report["urgent_needs"]
    road_blocked = report["road_blocked"]

    # Type de dégât
    if damage_type == "landslide":
        score += 3
        reasons.append("Glissement de terrain signalé")

    elif damage_type == "flood":
        score += 2
        reasons.append("Inondation signalée")

    elif damage_type == "road_damage":
        score += 1
        reasons.append("Route endommagée")

    # Besoins urgents déclarés
    if urgent_needs == 1:
        score += 3
        reasons.append("Besoin urgent déclaré")

    # Nombre de personnes concernées
    if people_affected >= 5:
        score += 2
        reasons.append("Plusieurs personnes concernées")
    elif people_affected >= 2:
        score += 1

    # Route bloquée
    if road_blocked == 1:
        score += 1
        reasons.append("Route bloquée signalée")

    # Niveau de priorité
    if score >= 6:
        priority = "high"
    elif score >= 3:
        priority = "medium"
    else:
        priority = "low"

    return {
        "priority": priority,
        "score": score,
        "reasons": reasons
    }
