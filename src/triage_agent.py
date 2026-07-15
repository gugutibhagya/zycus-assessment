def analyze_ticket(ticket):
    result = {
        "ticket_id": ticket["ticket_id"],
        "company": ticket["company"],
        "product": ticket["product"],
        "priority": ticket["urgency"],
        "category": ticket["category"]
    }

    subject = ticket["subject"].lower()
    body = ticket["body"].lower()

    if "request" in subject:
        result["ticket_type"] = "Feature Request"
        result["recommended_team"] = "Product Team"

    elif "error" in body or "failed" in body:
        result["ticket_type"] = "Bug Report"
        result["recommended_team"] = "Engineering Team"

    else:
        result["ticket_type"] = "General Support"
        result["recommended_team"] = "Support Team"

    return result