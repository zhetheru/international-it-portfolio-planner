"""
lifecycle_risk_service.py

Builds lifecycle, risk-register, and site-exposure data for Meridian
Portfolio Studio.

All records are fictional and stored in the local SQLite planning scenario.
"""

from __future__ import annotations

from collections import defaultdict
from datetime import date

from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.models import LifecycleAsset, RiskRegisterEntry, Site


LIFECYCLE_ORDER = {
    "Critical Review": 1,
    "Support Ending": 2,
    "Replacement Window": 3,
    "Monitor": 4,
    "Stable": 5,
}

LIFECYCLE_EXPOSURE_POINTS = {
    "Critical Review": 30,
    "Support Ending": 25,
    "Replacement Window": 15,
    "Monitor": 7,
    "Stable": 0,
}

RISK_SEVERITY_ORDER = {
    "High": 1,
    "Medium": 2,
    "Low": 3,
}

RISK_EXPOSURE_POINTS = {
    "High": 25,
    "Medium": 12,
    "Low": 5,
}


def get_lifecycle_status_class(lifecycle_status: str) -> str:
    """Return a CSS-ready class name for lifecycle status."""
    status_classes = {
        "Critical Review": "lifecycle-critical",
        "Support Ending": "lifecycle-support-ending",
        "Replacement Window": "lifecycle-replacement-window",
        "Monitor": "lifecycle-monitor",
        "Stable": "lifecycle-stable",
    }

    return status_classes.get(
        lifecycle_status,
        "lifecycle-neutral",
    )


def get_risk_severity_class(severity: str) -> str:
    """Return a CSS-ready class name for risk severity."""
    severity_classes = {
        "High": "risk-high",
        "Medium": "risk-medium",
        "Low": "risk-low",
    }

    return severity_classes.get(
        severity,
        "risk-neutral",
    )


def get_mitigation_status_class(mitigation_status: str) -> str:
    """Return a CSS-ready class name for mitigation status."""
    status_classes = {
        "Planned": "mitigation-planned",
        "Monitoring": "mitigation-monitoring",
        "Under Review": "mitigation-review",
        "Open": "mitigation-open",
    }

    return status_classes.get(
        mitigation_status,
        "mitigation-neutral",
    )


def get_site_exposure_label(exposure_score: int) -> tuple[str, str]:
    """
    Translate a calculated site-exposure score into a readable label.

    The score is based on fictional lifecycle and risk signals only.
    """
    if exposure_score >= 50:
        return "Critical", "site-exposure-critical"

    if exposure_score >= 35:
        return "Priority", "site-exposure-priority"

    if exposure_score >= 15:
        return "Monitor", "site-exposure-monitor"

    return "Stable", "site-exposure-stable"


def format_support_timing(support_end_date: date) -> str:
    """Describe the time remaining until a fictional support deadline."""
    days_remaining = (support_end_date - date.today()).days

    if days_remaining < 0:
        return f"Expired {abs(days_remaining)} days ago"

    if days_remaining == 0:
        return "Support ends today"

    return f"Support ends in {days_remaining} days"


def build_lifecycle_risk_register(
    database_session: Session,
) -> dict[str, object]:
    """
    Build dashboard-ready lifecycle and risk-register information.

    Site exposure is intentionally transparent:
    - Lifecycle-status points identify equipment nearing support deadlines.
    - Risk-severity points identify operational, security, or vendor risk.
    - The combined result is capped at 100 for easier review.
    """
    lifecycle_statement = (
        select(LifecycleAsset)
        .options(joinedload(LifecycleAsset.site))
    )

    risk_statement = (
        select(RiskRegisterEntry)
        .options(
            joinedload(RiskRegisterEntry.site),
            joinedload(RiskRegisterEntry.project),
        )
    )

    lifecycle_assets = database_session.scalars(
        lifecycle_statement
    ).unique().all()

    risks = database_session.scalars(
        risk_statement
    ).unique().all()

    sites = database_session.scalars(
        select(Site).order_by(Site.name)
    ).all()

    lifecycle_assets.sort(
        key=lambda asset: (
            LIFECYCLE_ORDER.get(asset.lifecycle_status, 99),
            asset.support_end_date,
            asset.asset_name,
        )
    )

    risks.sort(
        key=lambda risk: (
            RISK_SEVERITY_ORDER.get(risk.severity, 99),
            risk.title,
        )
    )

    lifecycle_records = [
        {
            "asset_name": asset.asset_name,
            "asset_type": asset.asset_type,
            "site_name": asset.site.name,
            "quantity": asset.quantity,
            "purchase_year": asset.purchase_year,
            "support_end_date": asset.support_end_date.strftime(
                "%b %d, %Y"
            ),
            "support_timing": format_support_timing(
                asset.support_end_date
            ),
            "replacement_cost_usd": asset.replacement_cost_usd,
            "replacement_cost": (
                f"${asset.replacement_cost_usd / 1_000:,.0f}K"
                if asset.replacement_cost_usd < 1_000_000
                else f"${asset.replacement_cost_usd / 1_000_000:.2f}M"
            ),
            "lifecycle_status": asset.lifecycle_status,
            "status_class": get_lifecycle_status_class(
                asset.lifecycle_status
            ),
            "criticality": asset.criticality,
            "notes": asset.notes,
        }
        for asset in lifecycle_assets
    ]

    risk_records = [
        {
            "title": risk.title,
            "risk_category": risk.risk_category,
            "site_name": risk.site.name,
            "related_project": (
                risk.project.title
                if risk.project is not None
                else "Site-level risk"
            ),
            "severity": risk.severity,
            "severity_class": get_risk_severity_class(risk.severity),
            "likelihood": risk.likelihood,
            "mitigation_status": risk.mitigation_status,
            "mitigation_class": get_mitigation_status_class(
                risk.mitigation_status
            ),
            "owner_name": risk.owner_name,
            "description": risk.description,
        }
        for risk in risks
    ]

    assets_by_site: dict[int, list[LifecycleAsset]] = defaultdict(list)
    risks_by_site: dict[int, list[RiskRegisterEntry]] = defaultdict(list)

    for asset in lifecycle_assets:
        assets_by_site[asset.site_id].append(asset)

    for risk in risks:
        risks_by_site[risk.site_id].append(risk)

    site_exposure = []

    for site in sites:
        lifecycle_points = sum(
            LIFECYCLE_EXPOSURE_POINTS.get(
                asset.lifecycle_status,
                0,
            )
            for asset in assets_by_site[site.id]
        )

        risk_points = sum(
            RISK_EXPOSURE_POINTS.get(risk.severity, 0)
            for risk in risks_by_site[site.id]
        )

        exposure_score = min(lifecycle_points + risk_points, 100)

        exposure_label, exposure_class = get_site_exposure_label(
            exposure_score
        )

        site_exposure.append(
            {
                "site_name": site.name,
                "region": site.region,
                "exposure_score": exposure_score,
                "exposure_label": exposure_label,
                "exposure_class": exposure_class,
                "asset_count": len(assets_by_site[site.id]),
                "risk_count": len(risks_by_site[site.id]),
                "operational_note": site.operational_note,
            }
        )

    site_exposure.sort(
        key=lambda site: site["exposure_score"],
        reverse=True,
    )

    urgent_lifecycle_count = sum(
        asset.lifecycle_status in {
            "Critical Review",
            "Support Ending",
        }
        for asset in lifecycle_assets
    )

    high_risk_count = sum(
        risk.severity == "High"
        for risk in risks
    )

    open_or_review_risk_count = sum(
        risk.mitigation_status in {"Open", "Under Review"}
        for risk in risks
    )

    return {
        "metrics": {
            "tracked_assets": len(lifecycle_assets),
            "urgent_lifecycle_assets": urgent_lifecycle_count,
            "high_risk_entries": high_risk_count,
            "open_or_review_risks": open_or_review_risk_count,
        },
        "lifecycle_assets": lifecycle_records,
        "risks": risk_records,
        "site_exposure": site_exposure,
    }