"""
dashboard_service.py

Transforms fictional Meridian SQLite records into dashboard-ready data.

This module keeps database queries and view-specific calculations out of
FastAPI route files, making the application easier to test and maintain.
"""

from __future__ import annotations

from collections import Counter, defaultdict

from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.models import (
    LifecycleAsset,
    PlanningScenario,
    PortfolioProject,
    RiskRegisterEntry,
    Site,
)
from app.services.portfolio_engine import build_project_recommendation


CATEGORY_ORDER = {
    "Network Modernization": 1,
    "Cybersecurity": 2,
    "Field Communications": 3,
    "Workplace Technology": 4,
    "Continuity Operations": 5,
    "Digital Services": 6,
}


def format_currency(amount_usd: int) -> str:
    """Format fictional USD values for presentation in the dashboard."""
    if amount_usd >= 1_000_000:
        return f"${amount_usd / 1_000_000:.2f}M"

    return f"${amount_usd / 1_000:.0f}K"


def get_active_scenario(database_session: Session) -> PlanningScenario:
    """Return the active fictional planning scenario."""
    statement = (
        select(PlanningScenario)
        .where(PlanningScenario.is_active.is_(True))
        .order_by(PlanningScenario.fiscal_year.desc())
    )

    scenario = database_session.scalar(statement)

    if scenario is None:
        raise ValueError(
            "No active Meridian planning scenario is available. "
            "Run data/seed_data.py to create the fictional sample data."
        )

    return scenario


def get_site_signal(
    site: Site,
    lifecycle_assets: list[LifecycleAsset],
    risks: list[RiskRegisterEntry],
) -> tuple[str, str]:
    """
    Assign a clear planning signal to a fictional operating site.

    Priority:
    - High-severity risks
    - Assets with Support Ending or Critical Review lifecycle status

    Monitor:
    - Higher-criticality sites
    - Assets in Replacement Window or Monitor lifecycle status

    Stable:
    - No immediate lifecycle or high-risk escalation signal
    """
    lifecycle_statuses = {
        asset.lifecycle_status
        for asset in lifecycle_assets
    }

    has_high_risk = any(
        risk.severity == "High"
        for risk in risks
    )

    urgent_lifecycle_statuses = {
        "Support Ending",
        "Critical Review",
    }

    monitor_lifecycle_statuses = {
        "Replacement Window",
        "Monitor",
    }

    if has_high_risk or lifecycle_statuses.intersection(
        urgent_lifecycle_statuses
    ):
        return "Priority", "status-priority"

    if (
        site.site_criticality >= 4
        or lifecycle_statuses.intersection(monitor_lifecycle_statuses)
    ):
        return "Monitor", "status-monitor"

    return "Stable", "status-stable"


def build_portfolio_dashboard(
    database_session: Session,
) -> dict[str, object]:
    """
    Build all data needed for the Meridian executive portfolio overview.

    This function uses actual fictional SQLite records rather than static
    example values in the FastAPI route.
    """
    scenario = get_active_scenario(database_session)

    project_statement = (
        select(PortfolioProject)
        .where(PortfolioProject.scenario_id == scenario.id)
        .options(joinedload(PortfolioProject.site))
    )

    projects = database_session.scalars(
        project_statement
    ).unique().all()

    sites = database_session.scalars(
        select(Site).order_by(Site.name)
    ).all()

    lifecycle_assets = database_session.scalars(
        select(LifecycleAsset)
    ).all()

    risks = database_session.scalars(
        select(RiskRegisterEntry)
    ).all()

    lifecycle_assets_by_site: dict[int, list[LifecycleAsset]] = defaultdict(
        list
    )

    for asset in lifecycle_assets:
        lifecycle_assets_by_site[asset.site_id].append(asset)

    risks_by_site: dict[int, list[RiskRegisterEntry]] = defaultdict(list)

    for risk in risks:
        risks_by_site[risk.site_id].append(risk)

    recommendation_pairs = [
        (
            project,
            build_project_recommendation(project),
        )
        for project in projects
    ]

    recommendation_pairs.sort(
        key=lambda pair: pair[1].priority_score,
        reverse=True,
    )

    priority_projects = [
        {
            "name": recommendation.title,
            "site": recommendation.site_name,
            "category": recommendation.category,
            "score": recommendation.priority_score,
            "cost": format_currency(
                recommendation.estimated_cost_usd
            ),
            "recommendation": recommendation.recommendation,
            "reason": recommendation.reason,
        }
        for _, recommendation in recommendation_pairs
    ]

    recommended_allocation = sum(
        project.estimated_cost_usd
        for project, _ in recommendation_pairs
        if project.status != "Deferred"
    )

    high_risk_count = sum(
        risk.severity == "High"
        for risk in risks
    )

    lifecycle_signal_count = sum(
        asset.lifecycle_status != "Stable"
        for asset in lifecycle_assets
    )

    project_counts_by_category = Counter(
        project.category
        for project in projects
    )

    total_project_count = len(projects)

    portfolio_mix = [
        {
            "label": category,
            "count": project_counts_by_category[category],
            "percentage": round(
                (project_counts_by_category[category] / total_project_count)
                * 100
            ),
        }
        for category in sorted(
            project_counts_by_category,
            key=lambda category: CATEGORY_ORDER.get(category, 99),
        )
    ]

    site_signals = []

    for site in sites:
        status, status_class = get_site_signal(
            site,
            lifecycle_assets_by_site[site.id],
            risks_by_site[site.id],
        )

        site_signals.append(
            {
                "name": site.name,
                "region": site.region,
                "status": status,
                "status_class": status_class,
                "utilization": site.planning_utilization_percent,
                "note": site.operational_note,
            }
        )

    remaining_budget = (
        scenario.budget_envelope_usd - recommended_allocation
    )

    allocation_percentage = round(
        (recommended_allocation / scenario.budget_envelope_usd) * 100
    )

    return {
        "organization_name": "Meridian Global Services",
        "planning_cycle": (
            f"FY {scenario.fiscal_year} Planning Scenario"
        ),
        "metrics": [
            {
                "label": "Annual planning envelope",
                "value": format_currency(scenario.budget_envelope_usd),
                "detail": (
                    "Fictional budget available for annual "
                    "technology-planning decisions"
                ),
                "accent": "accent-gold",
            },
            {
                "label": "Proposed allocation",
                "value": format_currency(recommended_allocation),
                "detail": (
                    f"{allocation_percentage}% of the fictional planning "
                    "envelope, excluding deferred work"
                ),
                "accent": "accent-blue",
            },
            {
                "label": "High-risk signals",
                "value": str(high_risk_count),
                "detail": (
                    "Fictional risk-register entries requiring "
                    "leadership attention"
                ),
                "accent": "accent-coral",
            },
            {
                "label": "Lifecycle signals",
                "value": str(lifecycle_signal_count),
                "detail": (
                    "Fictional technology assets outside Stable "
                    "lifecycle status"
                ),
                "accent": "accent-mint",
            },
        ],
        "priority_projects": priority_projects,
        "portfolio_mix": portfolio_mix,
        "sites": site_signals,
        "funding_summary": {
            "recommended_allocation": format_currency(
                recommended_allocation
            ),
            "remaining_budget": format_currency(remaining_budget),
            "allocation_percentage": allocation_percentage,
            "total_projects": total_project_count,
        },
    }
