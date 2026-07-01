"""
review_service.py

Builds decision-ready portfolio data and records leadership decisions for
Meridian Portfolio Studio.

All data used by this project is fictional and stored locally in SQLite.
"""

from __future__ import annotations

from collections import Counter

from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.models import DecisionAuditLog, PortfolioProject
from app.services.dashboard_service import format_currency, get_active_scenario
from app.services.portfolio_engine import build_project_recommendation


ALLOWED_DECISIONS = {
    "Fund Next",
    "Recommended",
    "Under Review",
    "Deferred",
}


def get_decision_status_class(decision_status: str) -> str:
    """Return a CSS-ready class name for a project decision status."""
    status_classes = {
        "Fund Next": "review-status-fund-next",
        "Recommended": "review-status-recommended",
        "Under Review": "review-status-under-review",
        "Deferred": "review-status-deferred",
        "Proposed": "review-status-proposed",
    }

    return status_classes.get(
        decision_status,
        "review-status-neutral",
    )


def build_portfolio_review_board(
    database_session: Session,
) -> dict[str, object]:
    """
    Build review-ready data for every project in the active scenario.

    The engine recommendation is kept separate from the current leadership
    decision. That distinction makes the platform more realistic:

    - Engine signal: rule-based priority output
    - Current decision: a recorded leadership review outcome
    """
    scenario = get_active_scenario(database_session)

    statement = (
        select(PortfolioProject)
        .where(PortfolioProject.scenario_id == scenario.id)
        .options(joinedload(PortfolioProject.site))
    )

    projects = database_session.scalars(statement).unique().all()

    review_projects = []

    for project in projects:
        engine_recommendation = build_project_recommendation(project)

        review_projects.append(
            {
                "id": project.id,
                "title": project.title,
                "site_name": project.site.name,
                "category": project.category,
                "owner_name": project.owner_name,
                "target_quarter": project.target_quarter,
                "estimated_cost": format_currency(
                    project.estimated_cost_usd
                ),
                "current_status": project.status,
                "status_class": get_decision_status_class(
                    project.status
                ),
                "priority_score": engine_recommendation.priority_score,
                "engine_recommendation": (
                    engine_recommendation.recommendation
                ),
                "engine_reason": engine_recommendation.reason,
                "mission_impact": project.mission_impact,
                "lifecycle_urgency": project.lifecycle_urgency,
                "implementation_risk": project.implementation_risk,
                "cost_efficiency": project.cost_efficiency,
                "description": project.description,
            }
        )

    review_projects.sort(
        key=lambda project: project["priority_score"],
        reverse=True,
    )

    status_counts = Counter(
        project["current_status"]
        for project in review_projects
    )

    return {
        "scenario_name": scenario.name,
        "fiscal_year": scenario.fiscal_year,
        "metrics": {
            "total_projects": len(review_projects),
            "fund_next": status_counts["Fund Next"],
            "recommended": status_counts["Recommended"],
            "under_review": status_counts["Under Review"],
            "deferred": status_counts["Deferred"],
            "proposed": status_counts["Proposed"],
        },
        "projects": review_projects,
    }


def record_portfolio_decision(
    database_session: Session,
    project_id: int,
    decision_status: str,
    decided_by: str,
    rationale: str,
) -> PortfolioProject:
    """
    Update a project decision and create a linked audit record.

    Each submission writes a new DecisionAuditLog record. This keeps an
    auditable history even when a leader reaffirms an existing decision.
    """
    cleaned_status = decision_status.strip()
    cleaned_decided_by = decided_by.strip()
    cleaned_rationale = rationale.strip()

    if cleaned_status not in ALLOWED_DECISIONS:
        raise ValueError("The selected decision status is not valid.")

    if not cleaned_decided_by:
        raise ValueError("A decision maker is required.")

    if not cleaned_rationale:
        raise ValueError("A decision rationale is required.")

    project = database_session.get(
        PortfolioProject,
        project_id,
    )

    if project is None:
        raise ValueError("The selected portfolio project was not found.")

    previous_status = project.status
    project.status = cleaned_status

    action = (
        "Portfolio decision recorded"
        if previous_status != cleaned_status
        else "Portfolio decision reaffirmed"
    )

    audit_entry = DecisionAuditLog(
        project_id=project.id,
        action=action,
        decision_status=cleaned_status,
        decided_by=cleaned_decided_by,
        notes=cleaned_rationale,
    )

    database_session.add(audit_entry)
    database_session.commit()
    database_session.refresh(project)

    return project