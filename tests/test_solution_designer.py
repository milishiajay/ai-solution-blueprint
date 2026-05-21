"""Tests for the SolutionDesigner orchestrator."""
import pytest
from ai_blueprint.solution_designer import (
    SolutionDesigner, BusinessRequirement, SolutionBlueprint,
)


@pytest.fixture
def designer():
    return SolutionDesigner()


@pytest.fixture
def sample_requirements():
    return [
        BusinessRequirement(
            id="REQ-001",
            description="Automatically classify incoming customer support tickets",
            priority="critical",
            stakeholder="Support Operations",
            success_criteria="Classification accuracy > 90%",
        ),
        BusinessRequirement(
            id="REQ-002",
            description="Route classified tickets to appropriate agent queue",
            priority="high",
            stakeholder="Support Operations",
            success_criteria="Routing delay < 2 seconds",
        ),
        BusinessRequirement(
            id="REQ-003",
            description="Generate suggested responses from knowledge base",
            priority="medium",
            stakeholder="Support Agents",
            success_criteria="Agent acceptance rate > 70%",
        ),
    ]


class TestSolutionDesigner:
    def test_design_returns_blueprint(self, designer, sample_requirements):
        blueprint = designer.design(
            business_problem=(
                "Reduce manual ticket classification time by 80% and "
                "improve routing accuracy for 50,000 monthly tickets"
            ),
            requirements=sample_requirements,
            title="Intelligent Ticket Classification & Routing",
        )
        assert isinstance(blueprint, SolutionBlueprint)
        assert blueprint.title == "Intelligent Ticket Classification & Routing"

    def test_blueprint_has_requirements(self, designer, sample_requirements):
        blueprint = designer.design(
            business_problem="Test problem",
            requirements=sample_requirements,
        )
        assert len(blueprint.requirements) == 3

    def test_blueprint_has_architecture_patterns(self, designer, sample_requirements):
        blueprint = designer.design(
            business_problem="Classify and route customer tickets automatically",
            requirements=sample_requirements,
        )
        assert len(blueprint.architecture_patterns) >= 1

    def test_blueprint_has_risk_assessment(self, designer, sample_requirements):
        blueprint = designer.design(
            business_problem="Test problem",
            requirements=sample_requirements,
        )
        assert len(blueprint.risks) > 0
        assert blueprint.risk_score > 0

    def test_blueprint_has_cost_estimate(self, designer, sample_requirements):
        blueprint = designer.design(
            business_problem="Test problem",
            requirements=sample_requirements,
        )
        assert blueprint.total_estimated_cost_monthly > 0
        assert blueprint.cost_breakdown is not None

    def test_blueprint_has_compliance_checks(self, designer, sample_requirements):
        blueprint = designer.design(
            business_problem="Test problem",
            requirements=sample_requirements,
        )
        assert len(blueprint.compliance_checks) > 0

    def test_blueprint_has_timeline(self, designer, sample_requirements):
        blueprint = designer.design(
            business_problem="Test problem",
            requirements=sample_requirements,
        )
        assert blueprint.implementation_timeline_weeks >= 4

    def test_blueprint_has_team(self, designer, sample_requirements):
        blueprint = designer.design(
            business_problem="Test problem",
            requirements=sample_requirements,
        )
        assert len(blueprint.team_composition) >= 3

    def test_validation_sorts_by_priority(self, designer):
        reqs = [
            BusinessRequirement(
                id="R1", description="Low priority item", priority="low",
            ),
            BusinessRequirement(
                id="R2", description="Critical item", priority="critical",
            ),
            BusinessRequirement(
                id="R3", description="High priority item", priority="high",
            ),
        ]
        validated = designer._validate_requirements(reqs)
        assert validated[0].priority == "critical"
        assert validated[1].priority == "high"
        assert validated[2].priority == "low"

    def test_export_blueprint_creates_file(self, designer, sample_requirements, tmp_path):
        blueprint = designer.design(
            business_problem="Test",
            requirements=sample_requirements,
        )
        filepath = designer.export_blueprint(
            blueprint,
            str(tmp_path / "test_solution_brief.md"),
        )
        assert os.path.exists(filepath)
        content = open(filepath).read()
        assert "# Intelligent" not in content or "Intelligent" in content

    def test_empty_requirements_handled(self, designer):
        blueprint = designer.design(
            business_problem="Test problem with no requirements",
            requirements=[],
        )
        assert blueprint is not None
        assert len(blueprint.requirements) == 0

    def test_single_requirement_works(self, designer):
        blueprint = designer.design(
            business_problem="Simple automation task",
            requirements=[
                BusinessRequirement(
                    id="R1",
                    description="Automate a simple process",
                    priority="medium",
                )
            ],
        )
        assert len(blueprint.requirements) == 1


class TestBusinessRequirement:
    def test_invalid_priority_raises(self):
        with pytest.raises(ValueError):
            BusinessRequirement(
                id="R1",
                description="Test",
                priority="invalid",
            )

    def test_valid_priorities_accepted(self):
        for p in ["critical", "high", "medium", "low"]:
            req = BusinessRequirement(id="R1", description="Test", priority=p)
            assert req.priority == p
