from __future__ import annotations

from datetime import date, datetime

from sqlalchemy import (
    Boolean,
    Date,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class PlanningScenario(Base):
    """A fictional annual technology-planning scenario."""

    __tablename__ = "planning_scenarios"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    fiscal_year: Mapped[int] = mapped_column(Integer, nullable=False)
    budget_envelope_usd: Mapped[int] = mapped_column(Integer, nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )

    projects: Mapped[list[PortfolioProject]] = relationship(
        back_populates="scenario",
        cascade="all, delete-orphan",
    )


class Site(Base):
    """A fictional operating site supported by the technology portfolio."""

    __tablename__ = "sites"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    region: Mapped[str] = mapped_column(String(120), nullable=False)
    site_criticality: Mapped[int] = mapped_column(Integer, nullable=False)
    planning_utilization_percent: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )
    operational_note: Mapped[str] = mapped_column(Text, nullable=False)

    projects: Mapped[list[PortfolioProject]] = relationship(
        back_populates="site",
    )
    lifecycle_assets: Mapped[list[LifecycleAsset]] = relationship(
        back_populates="site",
        cascade="all, delete-orphan",
    )
    risks: Mapped[list[RiskRegisterEntry]] = relationship(
        back_populates="site",
        cascade="all, delete-orphan",
    )


class PortfolioProject(Base):
    """A fictional technology investment request or planned initiative."""

    __tablename__ = "portfolio_projects"

    id: Mapped[int] = mapped_column(primary_key=True)
    scenario_id: Mapped[int] = mapped_column(
        ForeignKey("planning_scenarios.id"),
        nullable=False,
    )
    site_id: Mapped[int] = mapped_column(
        ForeignKey("sites.id"),
        nullable=False,
    )
    title: Mapped[str] = mapped_column(String(180), nullable=False)
    category: Mapped[str] = mapped_column(String(100), nullable=False)
    owner_name: Mapped[str] = mapped_column(String(120), nullable=False)
    status: Mapped[str] = mapped_column(String(60), nullable=False)
    estimated_cost_usd: Mapped[int] = mapped_column(Integer, nullable=False)
    mission_impact: Mapped[int] = mapped_column(Integer, nullable=False)
    lifecycle_urgency: Mapped[int] = mapped_column(Integer, nullable=False)
    implementation_risk: Mapped[int] = mapped_column(Integer, nullable=False)
    cost_efficiency: Mapped[int] = mapped_column(Integer, nullable=False)
    target_quarter: Mapped[str] = mapped_column(String(20), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )

    scenario: Mapped[PlanningScenario] = relationship(
        back_populates="projects",
    )
    site: Mapped[Site] = relationship(back_populates="projects")
    risks: Mapped[list[RiskRegisterEntry]] = relationship(
        back_populates="project",
    )
    decisions: Mapped[list[DecisionAuditLog]] = relationship(
        back_populates="project",
        cascade="all, delete-orphan",
    )


class LifecycleAsset(Base):
    """A fictional technology asset used for lifecycle forecasting."""

    __tablename__ = "lifecycle_assets"

    id: Mapped[int] = mapped_column(primary_key=True)
    site_id: Mapped[int] = mapped_column(
        ForeignKey("sites.id"),
        nullable=False,
    )
    asset_name: Mapped[str] = mapped_column(String(150), nullable=False)
    asset_type: Mapped[str] = mapped_column(String(100), nullable=False)
    quantity: Mapped[int] = mapped_column(Integer, nullable=False)
    purchase_year: Mapped[int] = mapped_column(Integer, nullable=False)
    support_end_date: Mapped[date] = mapped_column(Date, nullable=False)
    replacement_cost_usd: Mapped[int] = mapped_column(Integer, nullable=False)
    lifecycle_status: Mapped[str] = mapped_column(String(60), nullable=False)
    criticality: Mapped[int] = mapped_column(Integer, nullable=False)
    notes: Mapped[str] = mapped_column(Text, nullable=False)

    site: Mapped[Site] = relationship(back_populates="lifecycle_assets")


class RiskRegisterEntry(Base):
    """A fictional risk related to a site or technology initiative."""

    __tablename__ = "risk_register_entries"

    id: Mapped[int] = mapped_column(primary_key=True)
    site_id: Mapped[int] = mapped_column(
        ForeignKey("sites.id"),
        nullable=False,
    )
    project_id: Mapped[int | None] = mapped_column(
        ForeignKey("portfolio_projects.id"),
        nullable=True,
    )
    risk_category: Mapped[str] = mapped_column(String(100), nullable=False)
    title: Mapped[str] = mapped_column(String(180), nullable=False)
    severity: Mapped[str] = mapped_column(String(30), nullable=False)
    likelihood: Mapped[str] = mapped_column(String(30), nullable=False)
    mitigation_status: Mapped[str] = mapped_column(String(60), nullable=False)
    owner_name: Mapped[str] = mapped_column(String(120), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)

    site: Mapped[Site] = relationship(back_populates="risks")
    project: Mapped[PortfolioProject | None] = relationship(
        back_populates="risks",
    )


class DecisionAuditLog(Base):
    """A fictional audit record for portfolio funding decisions."""

    __tablename__ = "decision_audit_logs"

    id: Mapped[int] = mapped_column(primary_key=True)
    project_id: Mapped[int] = mapped_column(
        ForeignKey("portfolio_projects.id"),
        nullable=False,
    )
    action: Mapped[str] = mapped_column(String(120), nullable=False)
    decision_status: Mapped[str] = mapped_column(String(60), nullable=False)
    decided_by: Mapped[str] = mapped_column(String(120), nullable=False)
    notes: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )

    project: Mapped[PortfolioProject] = relationship(
        back_populates="decisions",
    )