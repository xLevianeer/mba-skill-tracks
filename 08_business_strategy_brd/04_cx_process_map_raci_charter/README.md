# Automation Charter — Proactive Airline Delay & Bag-Claim CX

```mermaid
flowchart LR
    A["Ops Delay / Lost Bag Event"] --> B["SMS Proactive Waiver & Self-Rebook"]
    B --> C{"Self-Resolved?"}
    C -- "Yes (30-40%)" --> D["Closed — Zero Agent Handle Cost"]
    C -- "No" --> E["NLP Severity + Theme Triage"]
    E --> F["LLM Agent-Assist Drafts Cited Reply"]
```

- **Target Outcome:** Capture **\$298.6K** addressable deflection savings against **\$933.5K** modeled complaint exposure (14,640 benchmark tweets).
- **Governance:** VP CX owns SLA; Ops Lead owns `z ≥ 1.8σ` hub spike escalations; Legal sets automated voucher caps.
