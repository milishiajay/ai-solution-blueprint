"""Tests for the Governance Framework."""
import pytest
from ai_blueprint.governance import GovernanceFramework, ComplianceCheck


@pytest.fixture
def framework():
    return GovernanceFramework()


class TestGovernanceFramework:
    def test_run_checks_returns_results(self, framework):
        results = framework.run_checks(
            business_problem="Customer service automation with RAG",
            architecture="RAG chatbot with API gateway, RBAC, encryption",
        )
        assert len(results) > 0

    def test_some_checks_pass_with_good_architecture(self, framework):
        results = framework.run_checks(
            business_problem="Test",
            architecture=(
                "API gateway with OAuth, TLS encryption, RBAC, "
                "model versioning, drift monitoring, human-in-the-loop, "
                "audit logging, PII encryption, data validation"
            ),
        )
        passed = sum(1 for r in results if r["passed"])
        assert passed > len(results) * 0.3  # At least 30% should pass

    def test_compliance_score_calculation(self, framework):
        results = [
            {"passed": True, "check": "A"},
            {"passed": True, "check": "B"},
            {"passed": False, "check": "C"},
            {"passed": True, "check": "D"},
        ]
        score = framework.compliance_score(results)
        assert score == 75.0

    def test_compliance_score_empty(self, framework):
        assert framework.compliance_score([]) == 0.0

    def test_get_gaps(self, framework):
        results = [
            {"passed": True, "check": "A"},
            {"passed": False, "check": "B", "remediation": "Fix B"},
            {"passed": False, "check": "C", "remediation": "Fix C"},
        ]
        gaps = framework.get_gaps(results)
        assert len(gaps) == 2
        assert gaps[0]["check"] == "B"

    def test_generate_report(self, framework):
        results = framework.run_checks(
            business_problem="Test",
            architecture="API gateway, RBAC, encryption",
        )
        report = framework.generate_report(results)
        assert "Governance" in report
        assert "Score" in report

    def test_all_categories_covered(self, framework):
        results = framework.run_checks(
            business_problem="Test",
            architecture="Basic architecture",
        )
        categories = set(r["category"] for r in results)
        assert "ethical_ai" in categories
        assert "privacy" in categories
        assert "security" in categories
        assert "model_governance" in categories
        assert "bias_fairness" in categories

    def test_privacy_checks_exist(self, framework):
        results = framework.run_checks(
            business_problem="Test",
            architecture="Test",
        )
        privacy_checks = [r for r in results if r["category"] == "privacy"]
        assert len(privacy_checks) >= 3  # PIPEDA-aligned checks
