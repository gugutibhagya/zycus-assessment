import json
import os
from triage_agent import analyze_ticket
from tam_summary import summarize_account

current_dir = os.path.dirname(__file__)

tickets_path = os.path.join(current_dir, "..", "data", "tickets.json")
accounts_path = os.path.join(current_dir, "..", "data", "accounts.json")

with open(tickets_path, "r", encoding="utf-8") as file:
    tickets = json.load(file)

with open(accounts_path, "r", encoding="utf-8") as file:
    accounts = json.load(file)

print("Total Tickets:", len(tickets))
print("Total Accounts:", len(accounts))

print("\nFirst Ticket:")
print(tickets[0])

print("\nFirst Account:")
print(accounts[0])

all_ticket_analysis = []

for ticket in tickets:
    result = analyze_ticket(ticket)
    all_ticket_analysis.append(result)

all_account_summaries = []

for account in accounts:
    result = summarize_account(account)
    all_account_summaries.append(result)

print("Processed", len(all_ticket_analysis), "tickets")
print("Processed", len(all_account_summaries), "accounts")
evaluation_report = {
    "ticket_analysis": all_ticket_analysis,
    "account_summary": all_account_summaries
}

output_path = os.path.join(current_dir, "..", "output", "eval_report.json")

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(evaluation_report, file, indent=4)

print("\nEvaluation report saved successfully!")