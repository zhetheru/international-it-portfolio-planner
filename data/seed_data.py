from __future__ import annotations

import sys
from datetime import date
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app.database import Base, SessionLocal, engine
from app.models import (
    DecisionAuditLog,
    LifecycleAsset,
    PlanningScenario,
    PortfolioProject,
    RiskRegisterEntry,
    Site,
)


def reset_and_seed_database() -> None:
    """
    Rebuild the local SQLite database with fictional Meridian planning data.

    This function is safe to rerun during development. It removes the
    previous local database tables and recreates the same sample scenario.
    """
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    database_session = SessionLocal()

    try:
        scenario = PlanningScenario(
            name="FY 2027 Meridian Planning Scenario",
            fiscal_year=2027,
            budget_envelope_usd=4_250_000,
            description=(
                "Fictional annual technology planning scenario for a "
                "multi-site international services organization."
            ),
            is_active=True,
        )

        sites = [
            Site(
                name="Aurora Regional Hub",
                region="Northern operating region",
                site_criticality=5,
                planning_utilization_percent=84,
                operational_note=(
                    "Core network equipment is approaching support "
                    "expiration."
                ),
            ),
            Site(
                name="Harborpoint Operations Center",
                region="Coastal operating region",
                site_criticality=4,
                planning_utilization_percent=71,
                operational_note=(
                    "Endpoint replacement is scheduled for the next "
                    "planning cycle."
                ),
            ),
            Site(
                name="Solstice Field Office",
                region="Remote operating region",
                site_criticality=5,
                planning_utilization_percent=76,
                operational_note=(
                    "Continuity power capacity requires staged investment."
                ),
            ),
            Site(
                name="Northstar Service Center",
                region="Central operating region",
                site_criticality=3,
                planning_utilization_percent=58,
                operational_note=(
                    "Planned technology capacity remains within target range."
                ),
            ),
            Site(
                name="Orchid Technology Hub",
                region="Southeast operating region",
                site_criticality=4,
                planning_utilization_percent=67,
                operational_note=(
                    "Identity modernization scope is under review."
                ),
            ),
        ]

        database_session.add(scenario)
        database_session.add_all(sites)
        database_session.flush()

        site_by_name = {site.name: site for site in sites}

        projects = [
            PortfolioProject(
                scenario_id=scenario.id,
                site_id=site_by_name["Aurora Regional Hub"].id,
                title="Aurora Network Edge Refresh",
                category="Network Modernization",
                owner_name="Network Services Lead",
                status="Recommended",
                estimated_cost_usd=485_000,
                mission_impact=5,
                lifecycle_urgency=5,
                implementation_risk=3,
                cost_efficiency=4,
                target_quarter="Q1 FY27",
                description=(
                    "Replace fictional edge devices approaching the end of "
                    "vendor support at the Aurora Regional Hub."
                ),
            ),
            PortfolioProject(
                scenario_id=scenario.id,
                site_id=site_by_name["Harborpoint Operations Center"].id,
                title="Harborpoint Endpoint Modernization",
                category="Workplace Technology",
                owner_name="Workplace Technology Manager",
                status="Recommended",
                estimated_cost_usd=362_000,
                mission_impact=4,
                lifecycle_urgency=4,
                implementation_risk=2,
                cost_efficiency=5,
                target_quarter="Q2 FY27",
                description=(
                    "Modernize fictional endpoint inventory to reduce "
                    "lifecycle and secure remote-work risk."
                ),
            ),
            PortfolioProject(
                scenario_id=scenario.id,
                site_id=site_by_name["Solstice Field Office"].id,
                title="Solstice Emergency Power Upgrade",
                category="Continuity Operations",
                owner_name="Continuity Planning Lead",
                status="Recommended",
                estimated_cost_usd=275_000,
                mission_impact=5,
                lifecycle_urgency=4,
                implementation_risk=3,
                cost_efficiency=4,
                target_quarter="Q2 FY27",
                description=(
                    "Increase fictional backup-power capacity for a remote "
                    "operating site with limited resilience coverage."
                ),
            ),
            PortfolioProject(
                scenario_id=scenario.id,
                site_id=site_by_name["Orchid Technology Hub"].id,
                title="Orchid Identity Resilience Program",
                category="Cybersecurity",
                owner_name="Identity Security Manager",
                status="Under Review",
                estimated_cost_usd=198_000,
                mission_impact=4,
                lifecycle_urgency=3,
                implementation_risk=4,
                cost_efficiency=4,
                target_quarter="Q3 FY27",
                description=(
                    "Strengthen fictional identity-service resilience and "
                    "privileged-access recovery procedures."
                ),
            ),
            PortfolioProject(
                scenario_id=scenario.id,
                site_id=site_by_name["Northstar Service Center"].id,
                title="Northstar Service Desk Consolidation",
                category="Digital Services",
                owner_name="Service Delivery Manager",
                status="Proposed",
                estimated_cost_usd=145_000,
                mission_impact=3,
                lifecycle_urgency=2,
                implementation_risk=2,
                cost_efficiency=4,
                target_quarter="Q3 FY27",
                description=(
                    "Consolidate fictional service workflows and reporting "
                    "for the Northstar Service Center."
                ),
            ),
            PortfolioProject(
                scenario_id=scenario.id,
                site_id=site_by_name["Aurora Regional Hub"].id,
                title="Aurora Secure Radio Lifecycle Replacement",
                category="Field Communications",
                owner_name="Communications Systems Lead",
                status="Proposed",
                estimated_cost_usd=510_000,
                mission_impact=5,
                lifecycle_urgency=5,
                implementation_risk=4,
                cost_efficiency=3,
                target_quarter="Q4 FY27",
                description=(
                    "Replace fictional field radio assets nearing a support "
                    "and reliability threshold."
                ),
            ),
            PortfolioProject(
                scenario_id=scenario.id,
                site_id=site_by_name["Harborpoint Operations Center"].id,
                title="Harborpoint Wireless Coverage Expansion",
                category="Network Modernization",
                owner_name="Network Services Lead",
                status="Deferred",
                estimated_cost_usd=220_000,
                mission_impact=3,
                lifecycle_urgency=2,
                implementation_risk=3,
                cost_efficiency=3,
                target_quarter="Q4 FY27",
                description=(
                    "Expand fictional wireless coverage after higher-priority "
                    "lifecycle investments are addressed."
                ),
            ),
            PortfolioProject(
                scenario_id=scenario.id,
                site_id=site_by_name["Orchid Technology Hub"].id,
                title="Orchid Collaboration Platform Review",
                category="Workplace Technology",
                owner_name="Collaboration Services Manager",
                status="Proposed",
                estimated_cost_usd=170_000,
                mission_impact=3,
                lifecycle_urgency=2,
                implementation_risk=3,
                cost_efficiency=4,
                target_quarter="Q4 FY27",
                description=(
                    "Assess fictional collaboration-platform replacement "
                    "options and vendor-transition effort."
                ),
            ),
        ]

        database_session.add_all(projects)
        database_session.flush()

        project_by_title = {project.title: project for project in projects}

        lifecycle_assets = [
            LifecycleAsset(
                site_id=site_by_name["Aurora Regional Hub"].id,
                asset_name="Aurora Edge Router Cluster",
                asset_type="Network Infrastructure",
                quantity=6,
                purchase_year=2020,
                support_end_date=date(2027, 3, 31),
                replacement_cost_usd=485_000,
                lifecycle_status="Support Ending",
                criticality=5,
                notes="Fictional core network equipment.",
            ),
            LifecycleAsset(
                site_id=site_by_name["Harborpoint Operations Center"].id,
                asset_name="Harborpoint Endpoint Fleet",
                asset_type="Workplace Technology",
                quantity=180,
                purchase_year=2021,
                support_end_date=date(2027, 9, 30),
                replacement_cost_usd=362_000,
                lifecycle_status="Replacement Window",
                criticality=4,
                notes="Fictional employee endpoint inventory.",
            ),
            LifecycleAsset(
                site_id=site_by_name["Solstice Field Office"].id,
                asset_name="Solstice Backup Power Units",
                asset_type="Continuity Operations",
                quantity=4,
                purchase_year=2019,
                support_end_date=date(2026, 12, 31),
                replacement_cost_usd=275_000,
                lifecycle_status="Critical Review",
                criticality=5,
                notes="Fictional continuity-power assets.",
            ),
            LifecycleAsset(
                site_id=site_by_name["Aurora Regional Hub"].id,
                asset_name="Aurora Secure Radio Fleet",
                asset_type="Field Communications",
                quantity=90,
                purchase_year=2018,
                support_end_date=date(2027, 6, 30),
                replacement_cost_usd=510_000,
                lifecycle_status="Support Ending",
                criticality=5,
                notes="Fictional field communications inventory.",
            ),
            LifecycleAsset(
                site_id=site_by_name["Orchid Technology Hub"].id,
                asset_name="Orchid Identity Service Appliances",
                asset_type="Cybersecurity",
                quantity=3,
                purchase_year=2022,
                support_end_date=date(2028, 12, 31),
                replacement_cost_usd=198_000,
                lifecycle_status="Monitor",
                criticality=4,
                notes="Fictional identity-service infrastructure.",
            ),
            LifecycleAsset(
                site_id=site_by_name["Northstar Service Center"].id,
                asset_name="Northstar Service Desk Workstations",
                asset_type="Digital Services",
                quantity=35,
                purchase_year=2023,
                support_end_date=date(2029, 6, 30),
                replacement_cost_usd=145_000,
                lifecycle_status="Stable",
                criticality=3,
                notes="Fictional support-center equipment.",
            ),
            LifecycleAsset(
                site_id=site_by_name["Harborpoint Operations Center"].id,
                asset_name="Harborpoint Wireless Access Points",
                asset_type="Network Infrastructure",
                quantity=45,
                purchase_year=2023,
                support_end_date=date(2029, 12, 31),
                replacement_cost_usd=220_000,
                lifecycle_status="Stable",
                criticality=3,
                notes="Fictional wireless network equipment.",
            ),
            LifecycleAsset(
                site_id=site_by_name["Orchid Technology Hub"].id,
                asset_name="Orchid Collaboration Platform Licenses",
                asset_type="Workplace Technology",
                quantity=240,
                purchase_year=2022,
                support_end_date=date(2028, 6, 30),
                replacement_cost_usd=170_000,
                lifecycle_status="Monitor",
                criticality=3,
                notes="Fictional collaboration-service licensing.",
            ),
        ]

        database_session.add_all(lifecycle_assets)

        risks = [
            RiskRegisterEntry(
                site_id=site_by_name["Aurora Regional Hub"].id,
                project_id=project_by_title["Aurora Network Edge Refresh"].id,
                risk_category="Lifecycle",
                title="Core network support expiration",
                severity="High",
                likelihood="High",
                mitigation_status="Planned",
                owner_name="Network Services Lead",
                description=(
                    "Fictional network support coverage ends during the "
                    "planning period."
                ),
            ),
            RiskRegisterEntry(
                site_id=site_by_name["Solstice Field Office"].id,
                project_id=project_by_title[
                    "Solstice Emergency Power Upgrade"
                ].id,
                risk_category="Continuity",
                title="Limited backup-power capacity",
                severity="High",
                likelihood="Medium",
                mitigation_status="Planned",
                owner_name="Continuity Planning Lead",
                description=(
                    "Fictional remote-site resilience depends on limited "
                    "backup-power capacity."
                ),
            ),
            RiskRegisterEntry(
                site_id=site_by_name["Orchid Technology Hub"].id,
                project_id=project_by_title[
                    "Orchid Identity Resilience Program"
                ].id,
                risk_category="Cybersecurity",
                title="Identity recovery design gap",
                severity="High",
                likelihood="Medium",
                mitigation_status="Under Review",
                owner_name="Identity Security Manager",
                description=(
                    "Fictional identity-service recovery scope requires "
                    "technical validation."
                ),
            ),
            RiskRegisterEntry(
                site_id=site_by_name["Harborpoint Operations Center"].id,
                project_id=project_by_title[
                    "Harborpoint Endpoint Modernization"
                ].id,
                risk_category="Implementation",
                title="Endpoint migration scheduling pressure",
                severity="Medium",
                likelihood="Medium",
                mitigation_status="Monitoring",
                owner_name="Workplace Technology Manager",
                description=(
                    "Fictional endpoint refresh requires careful deployment "
                    "sequencing to limit disruption."
                ),
            ),
            RiskRegisterEntry(
                site_id=site_by_name["Aurora Regional Hub"].id,
                project_id=project_by_title[
                    "Aurora Secure Radio Lifecycle Replacement"
                ].id,
                risk_category="Vendor",
                title="Communications-device lead-time uncertainty",
                severity="Medium",
                likelihood="High",
                mitigation_status="Open",
                owner_name="Communications Systems Lead",
                description=(
                    "Fictional communications hardware may have extended "
                    "procurement lead times."
                ),
            ),
            RiskRegisterEntry(
                site_id=site_by_name["Northstar Service Center"].id,
                project_id=project_by_title[
                    "Northstar Service Desk Consolidation"
                ].id,
                risk_category="Operational",
                title="Service-reporting fragmentation",
                severity="Medium",
                likelihood="Medium",
                mitigation_status="Planned",
                owner_name="Service Delivery Manager",
                description=(
                    "Fictional service metrics are distributed across "
                    "multiple reporting workflows."
                ),
            ),
        ]

        database_session.add_all(risks)

        audit_entries = [
            DecisionAuditLog(
                project_id=project_by_title["Aurora Network Edge Refresh"].id,
                action="Priority recommendation generated",
                decision_status="Fund Next",
                decided_by="Meridian Planning Engine",
                notes=(
                    "Illustrative recommendation based on mission impact, "
                    "lifecycle urgency, site criticality, and cost efficiency."
                ),
            ),
            DecisionAuditLog(
                project_id=project_by_title[
                    "Harborpoint Endpoint Modernization"
                ].id,
                action="Leadership review prepared",
                decision_status="Recommended",
                decided_by="Portfolio Review Team",
                notes=(
                    "Illustrative review packet prepared for annual planning."
                ),
            ),
            DecisionAuditLog(
                project_id=project_by_title[
                    "Solstice Emergency Power Upgrade"
                ].id,
                action="Continuity investment flagged",
                decision_status="Recommended",
                decided_by="Continuity Planning Lead",
                notes=(
                    "Illustrative continuity requirement elevated for "
                    "leadership discussion."
                ),
            ),
            DecisionAuditLog(
                project_id=project_by_title[
                    "Harborpoint Wireless Coverage Expansion"
                ].id,
                action="Investment deferred",
                decision_status="Deferred",
                decided_by="Portfolio Review Team",
                notes=(
                    "Illustrative deferral pending completion of "
                    "higher-priority lifecycle investments."
                ),
            ),
        ]

        database_session.add_all(audit_entries)
        database_session.commit()

        print("Meridian fictional database seeded successfully.")
        print(f"Planning scenarios: {database_session.query(PlanningScenario).count()}")
        print(f"Sites: {database_session.query(Site).count()}")
        print(f"Portfolio projects: {database_session.query(PortfolioProject).count()}")
        print(f"Lifecycle assets: {database_session.query(LifecycleAsset).count()}")
        print(f"Risk register entries: {database_session.query(RiskRegisterEntry).count()}")
        print(f"Decision audit records: {database_session.query(DecisionAuditLog).count()}")

    except Exception:
        database_session.rollback()
        raise

    finally:
        database_session.close()


if __name__ == "__main__":
    reset_and_seed_database()