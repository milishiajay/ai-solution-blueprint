"""Tests for the Risk Assessment Framework."""
import pytest
from ai_blueprint.risk import Risk, RiskAssessor, RiskMatrix


@pytest.fixture
def assessor():
    return RiskAssessor()


class TestRisk:
    def test_risk_score_calculation(self):
        risk = Risk(
            id="R-001",
            category="data_quality",
            description="Test risk",
            likelihood=0.8,
            impact=0.7,
        )
        assert risk.score == 56.0  # 0.8 * 0.7 * 100

    def test_risk_severity_critical(self):
        risk = Risk(
            id="R-001",
            category="test",
            description="Critical risk",
            likelihood=0.9,
            impact=0.9,
        )
        assert risk.severity == "critical"

    def test_risk_severity_low(self):
        risk = Risk(
            id="R-001",
            category="test",
            description="Low risk",
            likelihood=0.1,
            impact=0.1,
        )
        assert risk.severity == "low"

    def test_risk_to_dict(self):
        risk = Risk(
            id="R-001",
            category="security",
            description="Test",
            likelihood=0.5,
            impact=0.5,
            mitigation="Apply encryption",
        )
        d = risk.to_dict()
        assert d["score"] == 25.0
        assert d["mitigation"] == "Apply encryption"
        assert d["residual_risk"] > 0

    def test_residual_risk_lower_than_score(self):
        risk = Risk(
            id="R-001",
            category="test",
            description="Test",
            likelihood=0.8,
            impact=0.8,
        )
        assert risk.residual_risk < risk.score


class TestRiskAssessor:
    def test_assess_returns_risks(self, assessor):
        risks = assessor.assess(
            business_problem="Customer service automation",
            architecture="RAG-based chatbot",
        )
        assert len(risks) > 0

    def test_assess_sorts_by_severity(self, assessor):
        risks = assessor.assess(
            business_problem="Test",
            architecture="Basic architecture",
        )
        severity_order = {"critical": 0, "high": 1, "medium": 2, "low": 3}
        for i in range(len(risks) - 1):
            current = severity_order[risks[i].severity]
            next_sev = severity_order[risks[i + 1].severity]
            assert current <= next_sev

    def test_aggregate_score_in_range(self, assessor):
        risks = assessor.assess(
            business_problem="Test",
            architecture="Test",
        )
        score = assessor.aggregate_score(risks)
        assert 0 <= score <= 100

    def test_custom_risks_added(self, assessor):
        custom = [
            {
                "category": "vendor",
                "description": "Custom vendor risk",
                "likelihood": 0.3,
                "impact": 0.6,
                "mitigation": "Dual-source",
            }
        ]
        risks = assessor.assess(
            business_problem="Test",
            architecture="Test",
            custom_risks=custom,
        )
        assert any(r.category == "vendor" for r in risks)

    def test_heatmap_organizes(self, assessor):
        risks = assessor.assess(
            business_problem="Test",
            architecture="Test",
        )
        heatmap = assessor.heatmap(risks)
        assert "critical" in heatmap
        assert "high" in heatmap
        assert "medium" in heatmap
        assert "low" in heatmap

    def test_summary_is_string(self, assessor):
        risks = assessor.assess(
            business_problem="Test",
            architecture="Test",
        )
        summary = assessor.summary(risks)
        assert isinstance(summary, str)
        assert "risk" in summary.lower()


class TestRiskMatrix:
    def test_plot_returns_string(self):
        risks = [
            Risk(
                id="R-001",
                category="test",
                description="Test",
                likelihood=0.5,
                impact=0.5,
            ),
            Risk(
                id="R-002",
                category="test",
                description="Critical test",
                likelihood=0.9,
                impact=0.9,
            ),
        ]
        plot = RiskMatrix.plot(risks)
        assert isinstance(plot, str)
        assert "Impact" in plot
        assert "Likelihood" in plot
