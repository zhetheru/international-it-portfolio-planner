# Meridian Portfolio Studio

**Meridian Portfolio Studio** is a full-stack technology investment planning system built around a fictional international organization. It helps leadership compare technology initiatives, document decisions, simulate constrained budgets, assess lifecycle and operational risks, and produce an executive-ready planning brief.

The project is designed as a portfolio demonstration for roles involving technology strategy, IT operations, business systems, digital transformation, governance, and mission-oriented technology planning.

> All organizations, sites, projects, budgets, lifecycle assets, risk records, and decisions in this application are fictional and illustrative.

---

## Why this project exists

Technology leaders often need to make investment decisions across competing priorities:

- Which initiatives should be funded first?
- Which technology assets are approaching end of support?
- Which sites have the highest operational exposure?
- What can realistically fit within an annual budget?
- How can leadership decisions be documented clearly and revisited later?

Meridian Portfolio Studio provides one connected workspace for answering those questions with transparent, explainable planning logic.

---

## Core capabilities

### Executive portfolio dashboard

The dashboard brings together budget position, portfolio priorities, investment composition, lifecycle signals, site readiness, and leadership decision support.

![Meridian Portfolio Studio dashboard](docs/images/dashboard-overview.png)

### Project intake workspace

Users can enter a fictional technology initiative with its operating site, category, owner, estimated cost, target quarter, business case, and priority inputs.

The system uses those inputs to calculate an explainable planning recommendation when the dashboard reloads.

![Project intake workspace](docs/images/project-intake.png)

### Portfolio Review Board

The Portfolio Review Board separates the system-generated recommendation from the current leadership decision. This makes the planning process more transparent: the engine can recommend a priority, but leadership retains the final decision.

Leadership can record an initiative as:

- Fund Next
- Recommended
- Under Review
- Deferred

Each recorded decision becomes part of the audit trail.

![Portfolio Review Board](docs/images/review-board.png)

### Budget Scenario Planner

The Budget Scenario Planner lets leadership test how a fictional annual planning envelope changes the funding sequence.

The planner:

1. Sequences work using recorded leadership status.
2. Uses the explainable priority score within each decision group.
3. Funds an initiative only when its full cost fits within the remaining scenario budget.
4. Identifies initiatives that do not fit in the selected scenario.

The scenario is read-only and does not change the underlying project decisions.

![Constrained $1M budget scenario](docs/images/budget-scenario-1m.png)

### Lifecycle and Risk Register

The Lifecycle & Risk Register connects aging technology assets, support deadlines, operational risks, mitigation activity, related portfolio initiatives, and site-level exposure signals.

Site exposure is intentionally illustrative. It combines fictional lifecycle-status points and risk-severity points into a transparent score capped at 100. It is not a real security rating.

![Lifecycle and Risk Register](docs/images/lifecycle-risk-register.png)

### Leadership Decision Brief

The Leadership Decision Brief combines investment priorities, budget position, lifecycle urgency, site exposure, and governance history into an executive-friendly summary.

The brief includes a browser-based print option for creating a shareable planning summary.

![Leadership Decision Brief](docs/images/leadership-decision-brief.png)

### Decision Audit Trail

The audit trail preserves the reasoning behind recorded portfolio decisions, including the project, operating site, decision status, responsible role, timestamp, and supporting note.

![Decision Audit Trail](docs/images/decision-audit-trail.png)

---

## Explainable priority model

Meridian uses a rule-based priority model rather than a black-box recommendation system.

Each portfolio initiative receives a score out of 100 based on five factors:

| Factor | Maximum contribution | Purpose |
|---|---:|---|
| Mission impact | 30 points | Prioritizes work with stronger operational value |
| Lifecycle urgency | 25 points | Prioritizes assets nearing support deadlines or replacement needs |
| Site criticality | 20 points | Recognizes the importance of the operating location |
| Cost efficiency | 15 points | Rewards initiatives with stronger expected value |
| Implementation feasibility | 10 points | Gives higher credit to lower-risk implementation paths |

The recommendation engine uses these signals to produce one of four planning recommendations:

- **Fund Next**
- **Fund This Cycle**
- **Validate Scope**
- **Defer or Sequence**

Leadership decisions remain separate from these recommendations so that the application can preserve both the analytical signal and the human decision.

---

## Application architecture

```text
international-it-portfolio-planner/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   │
│   ├── services/
│   │   ├── portfolio_engine.py
│   │   ├── dashboard_service.py
│   │   ├── review_service.py
│   │   ├── budget_service.py
│   │   ├── lifecycle_risk_service.py
│   │   ├── audit_service.py
│   │   └── leadership_brief_service.py
│   │
│   ├── templates/
│   │   ├── dashboard.html
│   │   ├── project_intake.html
│   │   ├── review_board.html
│   │   ├── budget_planner.html
│   │   ├── lifecycle_risk.html
│   │   ├── audit_trail.html
│   │   └── leadership_brief.html
│   │
│   └── static/
│       ├── css/
│       │   ├── styles.css
│       │   └── presentation.css
│       └── js/
│           └── app.js
│
├── data/
│   └── seed_data.py
│
├── docs/
│   └── images/
│
├── tests/
│   └── test_meridian_services.py
│
├── requirements.txt
└── README.md