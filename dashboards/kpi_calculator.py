def calculate_kpis(deals):
    return {
        "conversion_rate": len([d for d in deals if d["stage"] == "Closed Won"]) / len(deals),
        "active_deals": len(deals)
    }
