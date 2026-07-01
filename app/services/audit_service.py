"""
audit_service.py

Builds leadership-ready decision-audit data for Meridian Portfolio Studio.

All records are fictional and come from the local SQLite portfolio scenario.
"""

from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.models import DecisionAuditLog

from app.models import DecisionAuditLog, PortfolioProject

def format_audit_timestamp(timestamp) -> str:
    """Format an audit timestamp for the web interface."""
    return timestamp.strftime("%b %d, %Y · %I:%M %p")


def get_status_class(decision_status: str) -> str:
    """Return a CSS class for an audit decision status."""
    status_classes = {
        "Fund Next": "audit-status-fund-next",
        "Recommended": "audit-status-recommended",
        "Proposed": "audit-status-proposed",
        "Deferred": "audit-status-deferred",
        "Under Review": "audit-status-review",
    }

    return status_classes.get(
        decision_status,
        "audit-status-neutral",
    )


def build_decision_audit_trail(
    database_session: Session,
) -> dict[str, object]:
    """
    Return audit records and summary metrics for the Decision Audit Trail.

    Each record is joined to its related project and operating site so the
    page can explain what changed, who made the decision, and which
    fictional initiative was affected.
    """
    statement = (
        select(DecisionAuditLog)
        .options(
            joinedload(DecisionAuditLog.project).joinedload(
                PortfolioProject.site
            )
        )
        .order_by(
            DecisionAuditLog.created_at.desc(),
            DecisionAuditLog.id.desc(),
        )
    )

    audit_entries = database_session.scalars(statement).unique().all()

    records = [
        {
            "id": entry.id,
            "action": entry.action,
            "decision_status": entry.decision_status,
            "status_class": get_status_class(entry.decision_status),
            "project_title": entry.project.title,
            "site_name": entry.project.site.name,
            "category": entry.project.category,
            "decided_by": entry.decided_by,
            "notes": entry.notes,
            "created_at": format_audit_timestamp(entry.created_at),
        }
        for entry in audit_entries
    ]

    total_records = len(records)

    recommended_records = sum(
        record["decision_status"] in {"Fund Next", "Recommended"}
        for record in records
    )

    proposed_records = sum(
        record["decision_status"] == "Proposed"
        for record in records
    )

    deferred_records = sum(
        record["decision_status"] == "Deferred"
        for record in records
    )

    return {
        "metrics": {
            "total_records": total_records,
            "recommended_records": recommended_records,
            "proposed_records": proposed_records,
            "deferred_records": deferred_records,
        },
        "records": records,
    }