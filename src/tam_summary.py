def summarize_account(account):
    summary = {
        "account_id": account["account_id"],
        "company": account["company"],
        "tam": account["tam"],
        "health_status": account["health_status"],
        "usage_trend": account["usage_trend"],
        "open_tickets": account["open_tickets"]
    }

    if account["health_status"] == "At Risk":
        summary["recommended_action"] = "Immediate TAM outreach required"

    elif account["health_status"] == "Healthy":
        summary["recommended_action"] = "Maintain engagement"

    else:
        summary["recommended_action"] = "Monitor account"

    return summary