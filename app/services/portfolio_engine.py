"""
portfolio_engine.py

Explainable investment-priority logic for Meridian Portfolio Studio.

The scoring model is intentionally rule-based and transparent. It is an
educational portfolio example, not a replacement for formal budgeting,
procurement, security, or leadership decision processes.
"""

from __future__ import annotations

from dataclasses import dataclass

from app.models import PortfolioProject


@dataclass
class ProjectRecommendation:
    """A calculated funding recommendation for one portfolio project."""

    project_id: int
    title: str
    site_name: str
    category: str
    estimated_cost_usd: int
    priority_score: int
    recommendation: str
    reason: str


def calculate_priority_score(project: PortfolioProject) -> int:
    """
    Calculate a transparent score from 0 to 100.

    Weighting:
    - Mission impact: 30 points
    - Lifecycle urgency: 25 points
    - Site criticality: 20 points
    - Cost efficiency: 15 points
    - Implementation feasibility: 10 points

    Implementation feasibility rewards lower implementation risk.
    A project with risk level 1 receives 10 points, while a project with
    risk level 5 receives 2 points.
    """
    mission_impact_score = project.mission_impact * 6
    lifecycle_urgency_score = project.lifecycle_urgency * 5
    site_criticality_score = project.site.site_criticality * 4
    cost_efficiency_score = project.cost_efficiency * 3
    implementation_feasibility_score = (
        6 - project.implementation_risk
    ) * 2

    return (
        mission_impact_score
        + lifecycle_urgency_score
        + site_criticality_score
        + cost_efficiency_score
        + implementation_feasibility_score
    )


def get_recommendation_label(priority_score: int) -> str:
    """Convert a numeric priority score into a funding recommendation."""
    if priority_score >= 85:
        return "Fund Next"

    if priority_score >= 70:
        return "Fund This Cycle"

    if priority_score >= 55:
        return "Validate Scope"

    return "Defer or Sequence"


def build_recommendation_reason(project: PortfolioProject) -> str:
    """
    Explain the strongest signals behind a project's recommendation.

    The wording is generated from the same source fields used by the score,
    making the recommendation auditable and understandable.
    """
    reasons: list[str] = []

    if project.mission_impact >= 4:
        reasons.append("high mission impact")

    if project.lifecycle_urgency >= 4:
        reasons.append("urgent lifecycle timing")

    if project.site.site_criticality >= 4:
        reasons.append("high site criticality")

    if project.cost_efficiency >= 4:
        reasons.append("strong cost efficiency")

    if project.implementation_risk >= 4:
        reasons.append("implementation complexity requiring validation")

    if not reasons:
        return (
            "The project has moderate planning signals and should be "
            "sequenced against higher-priority investments."
        )

    return (
        "Recommendation supported by "
        + ", ".join(reasons)
        + "."
    )


def build_project_recommendation(
    project: PortfolioProject,
) -> ProjectRecommendation:
    """Create one complete, explainable recommendation record."""
    priority_score = calculate_priority_score(project)

    return ProjectRecommendation(
        project_id=project.id,
        title=project.title,
        site_name=project.site.name,
        category=project.category,
        estimated_cost_usd=project.estimated_cost_usd,
        priority_score=priority_score,
        recommendation=get_recommendation_label(priority_score),
        reason=build_recommendation_reason(project),
    )