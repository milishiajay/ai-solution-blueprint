"""
Risk Assessment Framework — identify, score, mitigate, and track AI project risks.

Pre-built risk patterns for common AI project failure modes:
- Data quality & availability
- Model performance drift
- Security & privacy breaches
- Integration failures
- Vendor lock-in
- Regulatory non-compliance
- Cost overrun
- Stakeholder misalignment
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class Risk:
    """A single assessed risk."""
    id: str
    category: str
    description: str
    likelihood: float  # 0.0 to 1.0
    impact: float  # 0.0 to 1.0
    score: float = 0.0  # likelihood × impact × 100
    severity: str = "medium"  # critical, high, medium, low
    mitigation: str = ""
    owner: str = ""
    residual_risk: float = 0.0  # Score after mitigation

    def __post_init__(self):
        if self.score == 0.0:
            self.score = round(self.likelihood * self.impact * 100, 1)
        if not self.severity or self.severity == "medium":
            if self.score >= 70:
                self.severity = "critical"
            elif self.score >= 40:
                self.severity = "high"
            elif self.score >= 15:
                self.severity = "medium"
            else:
                self.severity = "low"
        if self.residual_risk == 0.0:
            # Default: mitigation reduces risk by 40-60%
            self.residual_risk = round(self.score * 0.5, 1)

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "category": self.category,
            "description": self.description,
            "likelihood": self.likelihood,
            "impact": self.impact,
            "score": self.score,
            "severity": self.severity,
            "mitigation": self.mitigation,
            "owner": self.owner,
            "residual_risk": self.residual_risk,
        }


# Pre-built risk patterns for AI projects
RISK_PATTERNS = [
    {
        "category": "data_quality",
        "description": "Training/input data is incomplete, biased, or of poor quality",
        "default_likelihood": 0.65,
        "default_impact": 0.80,
        "mitigation": "Implement data validation pipeline, data quality monitoring, "
                      "and regular audits. Establish minimum data quality thresholds.",
    },
    {
        "category": "model_drift",
        "description": "Model performance degrades over time due to data/concept drift",
        "default_likelihood": 0.75,
        "default_impact": 0.70,
        "mitigation": "Continuous monitoring with automated retraining triggers. "
                      "Set up drift detection and alerting.",
    },
    {
        "category": "security",
        "description": "Unauthorized access, prompt injection, or data exfiltration",
        "default_likelihood": 0.40,
        "default_impact": 0.90,
        "mitigation": "Input sanitization, output filtering, RBAC, encryption, "
                      "regular penetration testing.",
    },
    {
        "category": "integration",
        "description": "Failure to integrate with existing enterprise systems",
        "default_likelihood": 0.50,
        "default_impact": 0.60,
        "mitigation": "Early proof-of-concept integrations, API compatibility "
                      "testing, documented fallback patterns.",
    },
    {
        "category": "vendor_lockin",
        "description": "Over-reliance on a single AI vendor/platform creates switching costs",
        "default_likelihood": 0.55,
        "default_impact": 0.45,
        "mitigation": "Abstract model interfaces, multi-provider architecture, "
                      "open standards adoption.",
    },
    {
        "category": "regulatory",
        "description": "Non-compliance with PIPEDA, GDPR, or emerging AI regulations",
        "default_likelihood": 0.35,
        "default_impact": 0.85,
        "mitigation": "Regular compliance audits, privacy-by-design, legal review "
                      "of AI use cases.",
    },
    {
        "category": "cost_overrun",
        "description": "AI inference or infrastructure costs exceed budget projections",
        "default_likelihood": 0.60,
        "default_impact": 0.40,
        "mitigation": "Cost monitoring dashboards, budget alerts, model caching, "
                      "tiered model selection (small model for routine tasks).",
    },
    {
        "category": "stakeholder",
        "description": "Stakeholder expectations are misaligned with AI capabilities",
        "default_likelihood": 0.55,
        "default_impact": 0.55,
        "mitigation": "Regular stakeholder demos, expectation-setting workshops, "
                      "documented limitations and success criteria.",
    },
    {
        "category": "skill_gap",
        "description": "Team lacks required AI/ML expertise for implementation or maintenance",
        "default_likelihood": 0.45,
        "default_impact": 0.65,
        "mitigation": "Hire or contract ML expertise, invest in team training, "
                      "consider managed services for complex components.",
    },
]


class RiskAssessor:
    """Systematic risk assessment for AI solution designs.

    Applies pre-built risk patterns, allows customization, and
    computes aggregate risk scores.

    Usage:
        assessor = RiskAssessor()
        risks = assessor.assess(
            business_problem="Customer service automation",
            architecture="RAG-based chatbot...",
        )
        score = assessor.aggregate_score(risks)
        heatmap = assessor.heatmap(risks)
    """

    def assess(
        self,
        business_problem: str,
        architecture: str,
        data_pipeline: str = "",
        custom_risks: list[dict[str, Any]] | None = None,
    ) -> list[Risk]:
        """Assess all relevant risks for an AI solution.

        Args:
            business_problem: Description of the problem being solved.
            architecture: Architecture description.
            data_pipeline: Data pipeline description.
            custom_risks: Additional project-specific risks to assess.

        Returns:
            List of assessed Risk objects sorted by severity.
        """
        assessed: list[Risk] = []

        # Apply standard risk patterns
        for i, pattern in enumerate(RISK_PATTERNS):
            # Adjust likelihood/impact based on context
            likelihood = self._adjust_likelihood(
                pattern, business_problem, architecture, data_pipeline
            )
            impact = self._adjust_impact(
                pattern, business_problem, architecture
            )

            risk = Risk(
                id=f"RISK-{i+1:03d}",
                category=pattern["category"],
                description=pattern["description"],
                likelihood=likelihood,
                impact=impact,
                mitigation=pattern["mitigation"],
                owner="Solution Architect",
            )
            assessed.append(risk)

        # Add custom risks
        if custom_risks:
            for j, cr in enumerate(custom_risks):
                risk = Risk(
                    id=f"RISK-CUSTOM-{j+1:03d}",
                    category=cr.get("category", "custom"),
                    description=cr.get("description", ""),
                    likelihood=cr.get("likelihood", 0.5),
                    impact=cr.get("impact", 0.5),
                    mitigation=cr.get("mitigation", ""),
                    owner=cr.get("owner", "Project Manager"),
                )
                assessed.append(risk)

        # Sort by severity
        severity_order = {"critical": 0, "high": 1, "medium": 2, "low": 3}
        assessed.sort(key=lambda r: (severity_order.get(r.severity, 99), -r.score))
        return assessed

    def _adjust_likelihood(
        self,
        pattern: dict[str, Any],
        business_problem: str,
        architecture: str,
        data_pipeline: str,
    ) -> float:
        """Adjust default likelihood based on solution context."""
        base = pattern["default_likelihood"]
        context = (business_problem + " " + architecture + " " + data_pipeline).lower()

        # Reduce likelihood if mitigations are mentioned
        if pattern["category"] == "data_quality":
            if any(kw in context for kw in ("validation", "quality", "cleanse")):
                base *= 0.6
        elif pattern["category"] == "model_drift":
            if any(kw in context for kw in ("monitor", "drift", "retrain")):
                base *= 0.5
        elif pattern["category"] == "security":
            if any(kw in context for kw in ("rbac", "encrypt", "auth", "sanitiz")):
                base *= 0.4
        elif pattern["category"] == "vendor_lockin":
            if any(kw in context for kw in ("multi-provider", "abstract", "open")):
                base *= 0.4

        return min(base, 1.0)

    def _adjust_impact(
        self,
        pattern: dict[str, Any],
        business_problem: str,
        architecture: str,
    ) -> float:
        """Adjust default impact based on context."""
        base = pattern["default_impact"]

        # Customer-facing systems have higher impact
        if any(kw in business_problem.lower() for kw in (
            "customer", "public", "patient", "user-facing",
        )):
            base *= 1.2

        # Financial/health data has higher impact
        if any(kw in business_problem.lower() for kw in (
            "financial", "payment", "health", "medical", "pii",
        )):
            base *= 1.3

        return min(base, 1.0)

    def aggregate_score(self, risks: list[Risk]) -> float:
        """Compute weighted aggregate risk score (0-100, lower is better).

        Critical risks are weighted 3x, high 2x, medium 1x, low 0.5x.
        """
        if not risks:
            return 0.0

        weights = {"critical": 3.0, "high": 2.0, "medium": 1.0, "low": 0.5}
        weighted_sum = sum(
            r.score * weights.get(r.severity, 1.0) for r in risks
        )
        max_possible = sum(
            100 * weights.get(r.severity, 1.0) for r in risks
        )
        return round((weighted_sum / max_possible) * 100, 1) if max_possible > 0 else 0.0

    def heatmap(self, risks: list[Risk]) -> dict[str, list[dict[str, Any]]]:
        """Organize risks into a heatmap by category and severity."""
        heatmap: dict[str, list[dict[str, Any]]] = {
            "critical": [],
            "high": [],
            "medium": [],
            "low": [],
        }
        for r in risks:
            heatmap[r.severity].append(r.to_dict())
        return heatmap

    def summary(self, risks: list[Risk]) -> str:
        """One-paragraph risk summary."""
        critical = sum(1 for r in risks if r.severity == "critical")
        high = sum(1 for r in risks if r.severity == "high")
        medium = sum(1 for r in risks if r.severity == "medium")
        score = self.aggregate_score(risks)

        return (
            f"Risk assessment complete. {len(risks)} risks identified: "
            f"{critical} critical, {high} high, {medium} medium, "
            f"{len(risks) - critical - high - medium} low. "
            f"Aggregate score: {score}/100 (lower is better)."
        )


class RiskMatrix:
    """5x5 risk matrix visualization helper."""

    @staticmethod
    def plot(risks: list[Risk]) -> str:
        """ASCII risk matrix showing risk positions.

        Returns an ASCII grid where position = likelihood × impact.
        """
        grid = [["." for _ in range(5)] for _ in range(5)]

        for r in risks:
            col = min(int(r.likelihood * 5), 4)
            row = 4 - min(int(r.impact * 5), 4)  # Flip Y axis
            severity_char = {
                "critical": "C", "high": "H", "medium": "M", "low": "L",
            }.get(r.severity, "?")
            grid[row][col] = severity_char

        lines = [
            "  Impact",
            "  ↑",
            "5 |" + " ".join(grid[0]),
            "4 |" + " ".join(grid[1]),
            "3 |" + " ".join(grid[2]),
            "2 |" + " ".join(grid[3]),
            "1 |" + " ".join(grid[4]),
            "  +----------→ Likelihood",
            "    1 2 3 4 5",
        ]
        return "\n".join(lines)
