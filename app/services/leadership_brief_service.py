"""
leadership_brief_service.py

Builds a concise, leadership-ready briefing for Meridian Portfolio Studio.

The brief combines fictional portfolio priorities, budget position,
lifecycle exposure, risk signals, and recent governance decisions.
"""

from __future__ import annotations

from datetime import datetime

from sqlalchemy.orm import Session

from app.services.audit_service import build_decision_audit_trail
from app.services.budget_service import build_budget_scenario
from app.services.dashboard_service import build_portfolio_dashboard
from app.services.lifecycle_risk_service import (
    build_lifecycle_risk_register,
)
from app.services.review_service import build_portfolio_review_board


def build_leadership_decision_brief(
    database_session: Session,
) -> dict[str, object]:
    """
    Create a leadership-ready summary from the fictional Meridian scenario.

    This service intentionally reuses the same trusted project services that
    power the dashboard, review board, budget planner, audit trail, and
    lifecycle-risk register.
    """
    portfolio = build_portfolio_dashboard(database_session)
    budget = build_budget_scenario(database_session)
    lifecycle_register = build_lifecycle_risk_register(database_session)
    audit_trail = build_decision_audit_trail(database_session)
    review_board = build_portfolio_review_board(database_session)

    urgent_assets = [
        asset
        for asset in lifecycle_register["lifecycle_assets"]
        if asset["lifecycle_status"]
        in {"Critical Review", "Support Ending"}
    ][:3]

    top_projects = review_board["projects"][:3]
    highest_exposure_sites = lifecycle_register["site_exposure"][:3]
    recent_decisions = audit_trail["records"][:4]

    executive_insights = [
        {
            "title": "Portfolio funding position",
            "detail": (
                f"{budget['funded_count']} fictional initiatives fit "
                f"within the current {budget['planning_budget']} planning "
                f"envelope, leaving {budget['remaining_budget']} "
                f"unallocated."
            ),
            "accent": "brief-insight-gold",
        },
        {
            "title": "Lifecycle urgency",
            "detail": (
                f"{lifecycle_register['metrics']['urgent_lifecycle_assets']} "
                "fictional technology assets are in Critical Review or "
                "Support Ending lifecycle status."
            ),
            "accent": "brief-insight-coral",
        },
        {
            "title": "Risk oversight",
            "detail": (
                f"{lifecycle_register['metrics']['high_risk_entries']} "
                "high-severity fictional risk entries require visible "
                "leadership attention."
            ),
            "accent": "brief-insight-blue",
        },
        {
            "title": "Decision governance",
            "detail": (
                f"{audit_trail['metrics']['total_records']} fictional "
                "portfolio decision events are currently retained in the "
                "Meridian audit trail."
            ),
            "accent": "brief-insight-mint",
        },
    ]

    return {
        "organization_name": portfolio["organization_name"],
        "planning_cycle": portfolio["planning_cycle"],
        "generated_at": datetime.now().strftime(
            "%b %d, %Y · %I:%M %p"
        ),
        "budget": {
            "planning_budget": budget["planning_budget"],
            "total_funded": budget["total_funded"],
            "remaining_budget": budget["remaining_budget"],
            "funded_count": budget["funded_count"],
            "unfunded_count": budget["unfunded_count"],
        },
        "executive_insights": executive_insights,
        "top_projects": top_projects,
        "urgent_assets": urgent_assets,
        "highest_exposure_sites": highest_exposure_sites,
        "recent_decisions": recent_decisions,
    }