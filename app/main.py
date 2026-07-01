from pathlib import Path

from fastapi import FastAPI, Form, Query, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy import select
from app.services.audit_service import build_decision_audit_trail
from app.database import SessionLocal
from app.models import DecisionAuditLog, PortfolioProject, Site
from app.services.budget_service import build_budget_scenario

from app.services.lifecycle_risk_service import (
    build_lifecycle_risk_register,
)

from app.services.dashboard_service import (
    build_portfolio_dashboard,
    get_active_scenario,
)

from app.services.review_service import (
    build_portfolio_review_board,
    record_portfolio_decision,
)

from app.services.leadership_brief_service import (
    build_leadership_decision_brief,
)

APP_DIRECTORY = Path(__file__).resolve().parent

app = FastAPI(
    title="Meridian Portfolio Studio",
    description=(
        "A fictional international technology portfolio and budget "
        "planning application."
    ),
)

app.mount(
    "/static",
    StaticFiles(directory=APP_DIRECTORY / "static"),
    name="static",
)

templates = Jinja2Templates(
    directory=APP_DIRECTORY / "templates",
)


@app.get("/", response_class=HTMLResponse)
async def show_dashboard(request: Request) -> HTMLResponse:
    """Render the executive dashboard using fictional SQLite records."""
    database_session = SessionLocal()

    try:
        portfolio = build_portfolio_dashboard(database_session)
    finally:
        database_session.close()

    return templates.TemplateResponse(
        request=request,
        name="dashboard.html",
        context={
            "page_title": "Meridian Portfolio Studio",
            "portfolio": portfolio,
        },
    )

@app.get("/audit", response_class=HTMLResponse)
async def show_decision_audit_trail(request: Request) -> HTMLResponse:
    """Render the fictional Meridian decision-audit history."""
    database_session = SessionLocal()

    try:
        audit_trail = build_decision_audit_trail(database_session)
    finally:
        database_session.close()

    return templates.TemplateResponse(
        request=request,
        name="audit_trail.html",
        context={
            "page_title": "Decision Audit Trail | Meridian Portfolio Studio",
            "audit_trail": audit_trail,
        },
    )


@app.get("/review", response_class=HTMLResponse)
async def show_portfolio_review_board(
    request: Request,
) -> HTMLResponse:
    """Render the Meridian Portfolio Review Board."""
    database_session = SessionLocal()

    try:
        review_board = build_portfolio_review_board(database_session)
    finally:
        database_session.close()

    return templates.TemplateResponse(
        request=request,
        name="review_board.html",
        context={
            "page_title": "Portfolio Review Board | Meridian Portfolio Studio",
            "review_board": review_board,
        },
    )
    
    
@app.get("/budget", response_class=HTMLResponse)
async def show_budget_scenario_planner(
    request: Request,
    planning_budget_usd: int | None = Query(
        default=None,
        ge=100_000,
    ),
) -> HTMLResponse:
    """Render a read-only fictional budget funding scenario."""
    database_session = SessionLocal()

    try:
        budget_scenario = build_budget_scenario(
            database_session=database_session,
            planning_budget_usd=planning_budget_usd,
        )
    finally:
        database_session.close()

    return templates.TemplateResponse(
        request=request,
        name="budget_planner.html",
        context={
            "page_title": "Budget Scenario Planner | Meridian Portfolio Studio",
            "budget_scenario": budget_scenario,
        },
    )
    
@app.post("/review/decision")
async def submit_portfolio_decision(
    project_id: int = Form(...),
    decision_status: str = Form(...),
    decided_by: str = Form(...),
    rationale: str = Form(...),
) -> RedirectResponse:
    """
    Update a portfolio decision and write a linked audit-trail record.
    """
    database_session = SessionLocal()

    try:
        record_portfolio_decision(
            database_session=database_session,
            project_id=project_id,
            decision_status=decision_status,
            decided_by=decided_by,
            rationale=rationale,
        )
    finally:
        database_session.close()

    return RedirectResponse(
        url="/review",
        status_code=303,
    )

@app.get("/lifecycle-risk", response_class=HTMLResponse)
async def show_lifecycle_risk_register(
    request: Request,
) -> HTMLResponse:
    """Render the fictional Meridian Lifecycle & Risk Register."""
    database_session = SessionLocal()

    try:
        register = build_lifecycle_risk_register(database_session)
    finally:
        database_session.close()

    return templates.TemplateResponse(
        request=request,
        name="lifecycle_risk.html",
        context={
            "page_title": (
                "Lifecycle & Risk Register | Meridian Portfolio Studio"
            ),
            "register": register,
        },
    )

@app.get("/brief", response_class=HTMLResponse)
async def show_leadership_decision_brief(
    request: Request,
) -> HTMLResponse:
    """Render the fictional Meridian executive leadership brief."""
    database_session = SessionLocal()

    try:
        brief = build_leadership_decision_brief(database_session)
    finally:
        database_session.close()

    return templates.TemplateResponse(
        request=request,
        name="leadership_brief.html",
        context={
            "page_title": (
                "Leadership Decision Brief | Meridian Portfolio Studio"
            ),
            "brief": brief,
        },
    )

@app.get("/projects/new", response_class=HTMLResponse)
async def show_project_intake(request: Request) -> HTMLResponse:
    """Render the fictional technology project-intake form."""
    database_session = SessionLocal()

    try:
        sites = database_session.scalars(
            select(Site).order_by(Site.name)
        ).all()
    finally:
        database_session.close()

    return templates.TemplateResponse(
        request=request,
        name="project_intake.html",
        context={
            "page_title": "Propose Initiative | Meridian Portfolio Studio",
            "sites": sites,
        },
    )


@app.post("/projects/new")
async def create_project(
    title: str = Form(...),
    site_id: int = Form(...),
    category: str = Form(...),
    owner_name: str = Form(...),
    target_quarter: str = Form(...),
    estimated_cost_usd: int = Form(...),
    mission_impact: int = Form(...),
    lifecycle_urgency: int = Form(...),
    implementation_risk: int = Form(...),
    cost_efficiency: int = Form(...),
    description: str = Form(...),
) -> RedirectResponse:
    """
    Add a fictional initiative to the active Meridian planning scenario.
    """
    database_session = SessionLocal()

    try:
        scenario = get_active_scenario(database_session)

        new_project = PortfolioProject(
            scenario_id=scenario.id,
            site_id=site_id,
            title=title.strip(),
            category=category,
            owner_name=owner_name.strip(),
            status="Proposed",
            estimated_cost_usd=estimated_cost_usd,
            mission_impact=mission_impact,
            lifecycle_urgency=lifecycle_urgency,
            implementation_risk=implementation_risk,
            cost_efficiency=cost_efficiency,
            target_quarter=target_quarter,
            description=description.strip(),
        )

        database_session.add(new_project)

        # Flush sends the new project to SQLite so it receives an ID
        # before we create its related audit-log record.
        database_session.flush()

        audit_entry = DecisionAuditLog(
            project_id=new_project.id,
            action="Initiative proposed",
            decision_status="Proposed",
            decided_by=owner_name.strip(),
            notes=(
                "Fictional initiative added through the Meridian Project "
                "Intake workspace for initial portfolio review."
            ),
        )

        database_session.add(audit_entry)
        database_session.commit()

    finally:
        database_session.close()

    return RedirectResponse(
        url="/",
        status_code=303,
    )