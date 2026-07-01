from collections.abc import Generator

import pytest
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.services.budget_service import build_budget_scenario
from fastapi.testclient import TestClient

from app.main import app

from app.services.leadership_brief_service import (
    build_leadership_decision_brief,
)
from app.services.lifecycle_risk_service import (
    build_lifecycle_risk_register,
)


@pytest.fixture
def database_session() -> Generator[Session, None, None]:
    """Provide a read-only-style session for Meridian service tests."""
    session = SessionLocal()

    try:
        yield session
    finally:
        session.close()


def test_budget_scenario_has_consistent_project_counts(
    database_session: Session,
) -> None:
    scenario = build_budget_scenario(database_session)

    assert scenario["planning_budget_usd"] >= 100_000
    assert scenario["funded_count"] == len(
        scenario["funded_projects"]
    )
    assert scenario["unfunded_count"] == len(
        scenario["unfunded_projects"]
    )

    total_projects = (
        scenario["funded_count"]
        + scenario["unfunded_count"]
    )

    assert total_projects > 0

    assert all(
    project["scenario_status"] == "Funded in scenario"
    for project in scenario["funded_projects"]
    )


def test_lifecycle_register_metrics_match_records(
    database_session: Session,
) -> None:
    register = build_lifecycle_risk_register(database_session)

    assert register["metrics"]["tracked_assets"] == len(
        register["lifecycle_assets"]
    )

    assert register["metrics"]["high_risk_entries"] == sum(
        risk["severity"] == "High"
        for risk in register["risks"]
    )

    exposure_scores = [
        site["exposure_score"]
        for site in register["site_exposure"]
    ]

    assert exposure_scores == sorted(
        exposure_scores,
        reverse=True,
    )


def test_leadership_brief_contains_executive_sections(
    database_session: Session,
) -> None:
    brief = build_leadership_decision_brief(database_session)

    assert brief["organization_name"] == "Meridian Global Services"

    assert brief["budget"]["funded_count"] >= 0
    assert brief["budget"]["unfunded_count"] >= 0

    assert len(brief["executive_insights"]) == 4
    assert len(brief["top_projects"]) > 0
    assert len(brief["urgent_assets"]) > 0
    assert len(brief["highest_exposure_sites"]) > 0
    assert len(brief["recent_decisions"]) > 0
    
def test_core_meridian_pages_return_success() -> None:
    """Confirm each primary Meridian page is available to users."""
    core_routes = [
        "/",
        "/projects/new",
        "/review",
        "/budget",
        "/lifecycle-risk",
        "/brief",
        "/audit",
    ]

    with TestClient(app) as client:
        for route in core_routes:
            response = client.get(route)

            assert response.status_code == 200, (
                f"Expected {route} to return 200, "
                f"but received {response.status_code}."
            )