# Meridian Portfolio Studio

> A full-stack technology investment planning, budget scenario, lifecycle-risk, and decision-governance system for a fictional international organization.

![Python](https://img.shields.io/badge/Python-3.12-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Web%20Application-009688)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-ORM-red)
![SQLite](https://img.shields.io/badge/SQLite-Local%20Database-003B57)
![Pytest](https://img.shields.io/badge/Tests-Pytest-success)
![Status](https://img.shields.io/badge/Status-Portfolio%20Project-gold)

## Overview

**Meridian Portfolio Studio** is a full-stack decision-support application designed to help technology leaders plan, prioritize, govern, and communicate technology investments across a fictional international operating environment.

The system brings together project intake, explainable prioritization, leadership review, audit logging, constrained-budget analysis, lifecycle planning, operational risk visibility, and executive reporting in one connected workspace.

This project was built as a public portfolio demonstration for roles involving:

- Technology strategy
- Business systems analysis
- IT operations
- Digital transformation
- Technology portfolio management
- AI and technology governance
- Data-informed decision support
- International or mission-oriented technology planning

> **Fictional-data notice:** All organizations, sites, budgets, projects, technology assets, risk records, operational conditions, decision makers, and planning outcomes shown in this application are fictional and illustrative.

---

## Business problem

Technology leaders often need to make difficult investment decisions with limited funding and competing operational priorities.

Typical questions include:

- Which technology investments should be funded first?
- Which initiatives have the strongest operational impact?
- Which assets are approaching end of support?
- Which sites have the highest lifecycle or operational exposure?
- What can fit within a fixed annual budget?
- Which investments must be deferred when funding is constrained?
- How can leadership decisions and supporting rationale be retained for later review?

Meridian Portfolio Studio provides a structured planning workspace for answering those questions transparently.

---

## Core capabilities

### 1. Executive Portfolio Dashboard

The dashboard presents a high-level view of the active planning scenario, including:

- Annual planning budget
- Proposed allocation
- Remaining funding capacity
- High-risk signals
- Lifecycle signals
- Priority initiatives
- Portfolio composition
- Technology decision-support guidance
- Distributed site-readiness signals

![Executive Portfolio Dashboard](docs/images/dashboard-overview.png)

---

### 2. Technology Project Intake

The Project Intake workspace allows a user to create a fictional technology initiative and submit it to the active planning scenario.

Each project record includes:

- Initiative title
- Operating site
- Investment category
- Project owner
- Target quarter
- Estimated cost
- Mission impact
- Lifecycle urgency
- Implementation risk
- Cost efficiency
- Business-case summary

When a project is submitted, it becomes available for leadership review and can generate an audit-history record.

![Technology Project Intake](docs/images/project-intake.png)

---

### 3. Portfolio Review Board

The Portfolio Review Board helps leadership compare initiatives using their recorded characteristics and a transparent priority score.

The page intentionally separates:

1. The **system-generated recommendation**
2. The **recorded leadership decision**

This distinction is important because analytical recommendations should inform decisions, not replace accountable human judgment.

Leadership can assign one of four portfolio decisions:

- **Fund Next**
- **Recommended**
- **Under Review**
- **Deferred**

Each decision is stored with a decision-maker role, rationale, timestamp, and related initiative.

![Portfolio Review Board](docs/images/review-board.png)

---

### 4. Budget Scenario Planner

The Budget Scenario Planner allows a user to test a fictional annual planning envelope without changing the active database records.

The planner:

1. Uses recorded leadership decisions to establish sequencing priority.
2. Uses the explainable priority score within each decision group.
3. Funds projects only when their full estimated cost fits inside the remaining budget.
4. Identifies projects that do not fit in the selected scenario.
5. Keeps the simulation read-only so users can explore tradeoffs safely.

The example below demonstrates a constrained `$1,000,000` planning scenario.

![Budget Scenario Planner](docs/images/budget-scenario-1m.png)

---

### 5. Lifecycle and Risk Register

The Lifecycle & Risk Register connects technology lifecycle planning with operational risk oversight.

It includes:

- Technology assets and support deadlines
- Replacement cost estimates
- Asset criticality
- Lifecycle-status classifications
- Operational and technology risk records
- Risk severity and likelihood
- Mitigation posture
- Related portfolio initiatives
- Site-level exposure signals

The site-exposure score is intentionally illustrative. It combines lifecycle urgency and risk severity into a transparent planning signal. It is **not** presented as a real cybersecurity rating.

![Lifecycle and Risk Register](docs/images/lifecycle-risk-register.png)

---

### 6. Leadership Decision Brief

The Leadership Decision Brief consolidates key planning information into an executive-ready report.

It includes:

- Current budget position
- Funded and unfunded initiative counts
- Top portfolio priorities
- Lifecycle urgency
- Highest-exposure sites
- Recent governance events
- Executive insights
- Browser-based print support

The brief is designed to demonstrate how a technology planning system can transform operational data into a readable leadership summary.

![Leadership Decision Brief](docs/images/leadership-decision-brief.png)

---

### 7. Decision Audit Trail

The Decision Audit Trail provides governance and traceability for the fictional portfolio planning process.

Each audit record connects a decision to:

- A specific initiative
- Operating site
- Investment category
- Decision status
- Responsible role
- Timestamp
- Supporting rationale or note

This makes it easier to understand not only **what** was decided, but also **why** the decision was made.

![Decision Audit Trail](docs/images/decision-audit-trail.png)

---

## Explainable priority model

Meridian uses a deterministic rule-based prioritization model rather than a black-box recommendation system.

Each initiative receives an explainable score out of 100.

| Planning factor | Maximum contribution | Why it matters |
|---|---:|---|
| Mission impact | 30 points | Prioritizes initiatives with stronger operational value |
| Lifecycle urgency | 25 points | Prioritizes work tied to aging technology or support deadlines |
| Site criticality | 20 points | Recognizes the importance of the operating location |
| Cost efficiency | 15 points | Rewards initiatives with stronger expected value |
| Implementation feasibility | 10 points | Gives additional credit to lower-risk implementation paths |

### Priority-score calculation

```text
priority_score =
    (mission_impact × 6)
    + (lifecycle_urgency × 5)
    + (site_criticality × 4)
    + (cost_efficiency × 3)
    + ((6 - implementation_risk) × 2)
```

A lower implementation-risk score contributes more positively to the final score.

### Recommendation bands

| Score range | System recommendation |
|---:|---|
| 85–100 | Fund Next |
| 70–84 | Fund This Cycle |
| 55–69 | Validate Scope |
| Below 55 | Defer or Sequence |

The recommendation remains separate from the leadership decision so that the system preserves both the analytical signal and the accountable human outcome.

---

## Budget-scenario logic

The Budget Scenario Planner applies a transparent funding sequence.

### Decision priority order

| Priority order | Recorded leadership decision |
|---:|---|
| 1 | Fund Next |
| 2 | Recommended |
| 3 | Under Review |
| 4 | Proposed |
| 5 | Deferred |

Within each decision group, projects are prioritized by:

1. Higher explainable priority score
2. Lower project cost when scores are otherwise comparable

A project is marked **Funded in scenario** only when its entire estimated cost fits within the remaining fictional planning budget.

Projects marked **Deferred** are not funded by the planner unless their recorded decision changes through the Portfolio Review Board.

---

## Lifecycle and site-exposure model

The Lifecycle & Risk Register uses a simple, transparent exposure model for planning discussion.

### Lifecycle exposure points

| Lifecycle status | Exposure points |
|---|---:|
| Critical Review | 30 |
| Support Ending | 25 |
| Replacement Window | 15 |
| Monitor | 7 |
| Stable | 0 |

### Risk exposure points

| Risk severity | Exposure points |
|---|---:|
| High | 25 |
| Medium | 12 |
| Low | 5 |

### Site-exposure interpretation

The system adds the lifecycle and risk points associated with a fictional site and caps the result at 100.

| Exposure score | Planning signal |
|---:|---|
| 50 or higher | Critical |
| 35–49 | Priority |
| 15–34 | Monitor |
| Below 15 | Stable |

> These labels are illustrative planning signals. They are not real security ratings, compliance assessments, or operational readiness certifications.

---

## Application workflow

```text
Technology project intake
          ↓
Explainable priority recommendation
          ↓
Leadership review and recorded decision
          ↓
Decision audit-trail entry
          ↓
Budget scenario simulation
          ↓
Lifecycle and risk context
          ↓
Leadership Decision Brief
```

---

## Architecture

```text
international-it-portfolio-planner/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   │
│   ├── routers/
│   │   └── __init__.py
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
│   ├── static/
│   │   ├── css/
│   │   │   ├── styles.css
│   │   │   └── presentation.css
│   │   └── js/
│   │       └── app.js
│   │
│   └── templates/
│       ├── base.html
│       ├── dashboard.html
│       ├── project_intake.html
│       ├── review_board.html
│       ├── budget_planner.html
│       ├── lifecycle_risk.html
│       ├── audit_trail.html
│       └── leadership_brief.html
│
├── data/
│   └── seed_data.py
│
├── database/
│   └── meridian_portfolio.db        # Local only; ignored by Git
│
├── docs/
│   └── images/
│       ├── dashboard-overview.png
│       ├── project-intake.png
│       ├── review-board.png
│       ├── budget-scenario-1m.png
│       ├── lifecycle-risk-register.png
│       ├── leadership-decision-brief.png
│       └── decision-audit-trail.png
│
├── tests/
│   └── test_meridian_services.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Data model

The application uses a local SQLite database with SQLAlchemy ORM models.

### Primary planning entities

| Entity | Purpose |
|---|---|
| `PlanningScenario` | Stores the fictional annual planning scenario and budget envelope |
| `Site` | Represents a fictional operating site and its planning characteristics |
| `PortfolioProject` | Stores a technology initiative, cost, score inputs, status, and target quarter |
| `LifecycleAsset` | Stores technology-asset lifecycle information and support timing |
| `RiskRegisterEntry` | Stores fictional risk records, severity, mitigation status, and ownership |
| `DecisionAuditLog` | Stores governance events and decision rationale |

---

## Service layer

| Service | Responsibility |
|---|---|
| `portfolio_engine.py` | Calculates transparent initiative-priority scores and recommendations |
| `dashboard_service.py` | Builds executive dashboard metrics and portfolio summaries |
| `review_service.py` | Creates review-board data and records leadership decisions |
| `budget_service.py` | Simulates budget scenarios and funding tradeoffs |
| `lifecycle_risk_service.py` | Builds lifecycle, risk, and site-exposure views |
| `audit_service.py` | Retrieves decision-history records and audit metrics |
| `leadership_brief_service.py` | Combines data from the other services into an executive brief |

---

## Technology stack

| Area | Technology |
|---|---|
| Backend framework | FastAPI |
| Server-side templates | Jinja2 |
| Database ORM | SQLAlchemy |
| Database | SQLite |
| Frontend | HTML, CSS, JavaScript |
| Styling | Custom CSS with responsive layouts |
| Testing | Pytest |
| Route testing | FastAPI TestClient / Starlette |
| Dependency management | pip and `requirements.txt` |
| Version control | Git and GitHub |

---

## Local setup

### Prerequisites

- Python 3.12 or later
- Git
- A terminal or command prompt
- A modern web browser

### 1. Clone the repository

```bash
git clone https://github.com/zhetheru/international-it-portfolio-planner.git
cd international-it-portfolio-planner
```

### 2. Create a virtual environment

**Windows Command Prompt**

```bat
py -3.12 -m venv .venv
```

### 3. Install dependencies

```bat
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 4. Seed the fictional demonstration database

```bat
.\.venv\Scripts\python.exe data\seed_data.py
```

> Running the seed script recreates the local SQLite database and restores the foundational fictional planning records.

### 5. Start the application

```bat
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

Open the application in a browser:

```text
http://127.0.0.1:8000
```

---

## Main routes

| Route | Description |
|---|---|
| `/` | Executive Portfolio Dashboard |
| `/projects/new` | Technology Project Intake |
| `/review` | Portfolio Review Board |
| `/budget` | Budget Scenario Planner |
| `/lifecycle-risk` | Lifecycle and Risk Register |
| `/audit` | Decision Audit Trail |
| `/brief` | Leadership Decision Brief |

### Constrained budget example

To open the `$1,000,000` scenario shown in the screenshots:

```text
http://127.0.0.1:8000/budget?planning_budget_usd=1000000
```

---

## Automated testing

Run the test suite from the project root:

```bat
.\.venv\Scripts\python.exe -m pytest -q
```

Current automated tests verify:

- Budget-scenario project-count consistency
- Funded-project status consistency
- Lifecycle-register metrics against available records
- High-risk entry counts
- Site-exposure sorting
- Leadership Brief data assembly
- Availability of core FastAPI routes

Expected result:

```text
4 passed
```

---

## Design decisions

### Transparent over opaque

The prioritization logic is deliberately explainable. Users can understand why an initiative is ranked highly because its score is connected to visible planning inputs.

### Leadership remains accountable

The system does not treat a recommendation as a final decision. Leadership can approve, defer, or request additional review while preserving the original analytical recommendation.

### Scenarios should not overwrite operational records

Budget analysis is intentionally read-only. Users can test different planning envelopes without unintentionally changing project or governance data.

### Public portfolio safety

All demonstration data is fictional. The application avoids real organization names, real operational sites, real budgets, real vendors, real risk conditions, and proprietary planning records.

### Responsive visual design

The application uses custom responsive CSS to keep cards, metrics, forms, audit records, and planning views readable across different browser widths.

---

## Current limitations

This project is designed as a local portfolio application and does not yet include:

- User authentication
- Role-based access control
- Cloud database hosting
- Multi-user collaboration
- Persistent saved budget scenarios
- PDF file generation
- API authentication
- Production deployment configuration
- Real-time notifications
- Integration with external asset-management or finance systems

---

## Future enhancements

Potential future iterations include:

- Authentication and role-based access control
- Saved and comparable budget scenarios
- PDF export for the Leadership Decision Brief
- Portfolio filtering, searching, and sorting
- Trend visualizations for risk and lifecycle exposure
- More advanced lifecycle forecasting
- Data import and export workflows
- REST API endpoints for external integrations
- Containerization with Docker
- Cloud deployment
- CI/CD automation through GitHub Actions

---

## Author

**Zarita Lee Hetheru**  
M.S. Computer Science Candidate, Case Western Reserve University  
Expected Graduation: August 2026  

B.S. Business Administration  
Dual Major: Information Systems and International Business  
Cleveland State University  

GitHub: [@zhetheru](https://github.com/zhetheru)

---

## Portfolio relevance

Meridian Portfolio Studio demonstrates practical skills in:

- Full-stack Python development
- FastAPI application design
- SQLAlchemy data modeling
- SQLite database integration
- Business systems analysis
- Technology portfolio planning
- Budget scenario analysis
- IT lifecycle planning
- Risk-register design
- Governance and audit workflows
- Explainable decision support
- Responsive frontend development
- Automated testing
- Technical documentation
- Git and GitHub project management

---

## Disclaimer

Meridian Portfolio Studio is an educational and professional portfolio project.

All names, organizations, sites, budgets, decisions, risks, lifecycle assets, operational details, and planning scenarios are fictional. The application should not be interpreted as a real government, diplomatic, corporate, security, financial, or operational system.

© 2026 Zarita Lee Hetheru