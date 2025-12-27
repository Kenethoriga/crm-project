def qualify_lead(lead):
    score = 0
    if lead.get("budget"): score += 1
    if lead.get("decision_maker"): score += 1
    if lead.get("timeline"): score += 1

    return "Qualified" if score >= 2 else "Unqualified"
