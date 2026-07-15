# Zycus Product Support Intern Assessment - Design Notes

## Approach

The solution consists of three modules:

1. Ticket Triage Agent
2. TAM Account Health Summary
3. Evaluation Harness

The Ticket Triage Agent analyzes support tickets and identifies ticket type, priority, category, and recommended team.

The TAM Account Health Summary analyzes customer account health and recommends actions for TAM teams.

The Evaluation Harness processes all records and stores results in eval_report.json.

## Technologies Used

- Python
- JSON
- VS Code

## Assumptions

- Tickets containing "request" are treated as feature requests.
- Tickets containing "error" or "failed" are treated as bug reports.
- Accounts marked "At Risk" require immediate TAM intervention.

## Future Improvements

- Integrate AI models for smarter ticket classification.
- Connect recommendations with knowledge base articles.
- Add confidence scores for predictions.
- Introduce semantic search and embeddings.