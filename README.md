# CopilotFrame — GenAI Governance Toolkit

> Enterprise governance framework for Microsoft 365 Copilot deployment in regulated financial environments.  
> **247 validated prompt templates · UCITS/MiFID II guardrails · 847 active users · ~30% manual task reduction**

---

## Overview

CopilotFrame is a structured governance layer built on top of Microsoft 365 Copilot for large-scale enterprise rollout across Investment Management, Distribution, and Risk & Compliance business units at a major asset manager.

The core problem: most enterprise GenAI rollouts fail at adoption, not technology. Users don't know how to prompt, managers can't measure ROI, and compliance teams can't sign off without guardrails. CopilotFrame solves all three.

```
Business Unit Needs
        │
        ▼
┌────────────────────┐
│  Prompt Template   │  → 247 templates organized by BU × use case
│  Library           │    6-dimension quality scoring per template
└────────────────────┘
        │
        ▼
┌────────────────────┐
│  Compliance        │  → UCITS/MiFID II guardrail layer
│  Guardrails        │    Hallucination detection · Output validation
└────────────────────┘
        │
        ▼
┌────────────────────┐
│  Adoption          │  → Power BI dashboard: DAU/MAU, time-saved,
│  Analytics         │    prompt quality scores, BU leaderboard
└────────────────────┘
        │
        ▼
   Power Automate     →   Copilot Studio   →   M365 Copilot
```

## Template Quality Framework

Each prompt template is scored on 6 dimensions (0–10 per dimension):

| Dimension | What it measures |
|-----------|-----------------|
| **Clarity** | Unambiguous instruction with defined scope |
| **Specificity** | Concrete output format and constraints specified |
| **Compliance** | No PII exposure, UCITS/MiFID II safe language |
| **Reproducibility** | Consistent output across repeated runs |
| **Business Value** | Documented time-saving vs. manual baseline |
| **Adoption Risk** | Likelihood of misuse or output misinterpretation |

Templates scoring <35/60 are rejected. Templates scoring 50+ are promoted to the curated library.

## Repository Structure

```
copilot-frame/
├── src/
│   ├── scoring/
│   │   └── quality_scorer.py       # 6-dimension automated scoring
│   ├── guardrails/
│   │   ├── compliance_checker.py   # UCITS/MiFID II rule engine
│   │   └── pii_detector.py         # PII / sensitive data detection
│   ├── templates/
│   │   └── template_validator.py   # Schema validation for templates
│   └── analytics/
│       └── adoption_tracker.py     # Usage KPI aggregation
├── templates/
│   ├── investment/                 # Investment management prompts
│   ├── distribution/               # Distribution team prompts
│   └── risk_compliance/            # Risk & compliance prompts
├── config/
│   └── config.yaml
├── requirements.txt
└── README.md
```

## Use Case Examples (by BU)

### Investment Management
- Fund commentary drafting (quarterly, monthly letters)
- ESG data summarization from multiple sources
- Regulatory filing review & gap analysis
- Competitor fund analysis structuring

### Distribution
- Client meeting prep (portfolio summary, key talking points)
- RFP response generation from template + fund data
- Email drafting (client enquiries, document requests)

### Risk & Compliance
- Risk report summarization
- Regulatory change impact assessment
- Policy document Q&A (internal knowledge base RAG)
- Audit trail generation from Copilot interaction logs

## Adoption Analytics (Power BI KPIs)

- **DAU / MAU** — Daily and monthly active users per BU
- **Prompt quality score** — Average 6-dimension score per user
- **Time saved (hours)** — Self-reported vs. AI-measured baseline
- **Adoption funnel** — Activated → Weekly active → Power user
- **Top templates** — Most used, highest rated, most time-saving
- **Risk flags** — Templates with low reproducibility scores, PII alerts

## Stack

`Python 3.11` · `Azure OpenAI` · `Microsoft 365 Copilot` · `Copilot Studio` · `Power Automate` · `Power BI` · `SharePoint` · `Microsoft Graph API`

---

*Portfolio project · Framework and scoring engine are fully functional · User metrics and adoption figures are illustrative.*
