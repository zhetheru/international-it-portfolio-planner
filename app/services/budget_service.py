"""
budget_service.py

Builds funding scenarios for Meridian Portfolio Studio.

The service evaluates fictional technology initiatives against a selected
annual budget and returns transparent funding, sequencing, and deferral
recommendations.
"""

from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.models import PortfolioProject
from app.services.dashboard_service import (
    format_currency,
    get_active_scenario,
)
from app.services.portfolio_engine import build_project_recommendation


FUNDING_PRIORITY = {
    "Fund Next": 1,
    "Recommended": 2,
    "Under Review": 3,
    "Proposed": 4,
    "Deferred": 5,
}


def build_budget_scenario(
    database_session: Session,
    planning_budget_usd: int | None = None,
) -> dict[str, object]:
    """
    Build a transparent funding scenario for the active planning cycle.

    Projects are ordered first by leadership decision status, then by their
    explainable priority-engine score. Each project is either funded within
    the fictional budget envelope or placed in the unfunded queue.
    """
    scenario = get_active_scenario(database_session)

    budget_envelope = (
        planning_budget_usd
        if planning_budget_usd is not None
        else scenario.budget_envelope_usd
    )

    statement = (
        select(PortfolioProject)
        .where(PortfolioProject.scenario_id == scenario.id)
        .options(joinedload(PortfolioProject.site))
    )

    projects = database_session.scalars(statement).unique().all()

    evaluated_projects = []

    for project in projects:
        recommendation = build_project_recommendation(project)

        evaluated_projects.append(
            {
                "id": project.id,
                "title": project.title,
                "site_name": project.site.name,
                "category": project.category,
                "decision_status": project.status,
                "estimated_cost_usd": project.estimated_cost_usd,
                "estimated_cost": format_currency(
                    project.estimated_cost_usd
                ),
                "priority_score": recommendation.priority_score,
                "engine_recommendation": recommendation.recommendation,
                "engine_reason": recommendation.reason,
            }
        )

    evaluated_projects.sort(
        key=lambda project: (
            FUNDING_PRIORITY.get(project["decision_status"], 99),
            -project["priority_score"],
            project["estimated_cost_usd"],
        )
    )

    remaining_budget = budget_envelope
    funded_projects = []
    unfunded_projects = []

    for project in evaluated_projects:
        is_deferred = project["decision_status"] == "Deferred"

        if (
            not is_deferred
            and project["estimated_cost_usd"] <= remaining_budget
        ):
            project["scenario_status"] = "Funded in scenario"
            project["scenario_status_class"] = "scenario-funded"
            funded_projects.append(project)
            remaining_budget -= project["estimated_cost_usd"]
        else:
            project["scenario_status"] = "Not funded in scenario"
            project["scenario_status_class"] = "scenario-unfunded"
            unfunded_projects.append(project)

    total_funded = sum(
        project["estimated_cost_usd"]
        for project in funded_projects
    )

    total_unfunded = sum(
        project["estimated_cost_usd"]
        for project in unfunded_projects
    )

    return {
        "scenario_name": scenario.name,
        "fiscal_year": scenario.fiscal_year,
        "planning_budget": format_currency(budget_envelope),
        "planning_budget_usd": budget_envelope,
        "total_funded": format_currency(total_funded),
        "total_funded_usd": total_funded,
        "remaining_budget": format_currency(remaining_budget),
        "remaining_budget_usd": remaining_budget,
        "total_unfunded": format_currency(total_unfunded),
        "funded_count": len(funded_projects),
        "unfunded_count": len(unfunded_projects),
        "funded_projects": funded_projects,
        "unfunded_projects": unfunded_projects,
    }