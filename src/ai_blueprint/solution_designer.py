"""
Core Solution Designer — the central orchestrator for AI solution design.

Takes business requirements through a structured methodology:
  1. Gather & Validate Requirements
  2. Design Target Architecture
  3. Assess Risks & Compliance
  4. Estimate Costs & Effort
  5. Produce Solution Blueprint

Designed for enterprise Solution Designer roles like those at JDI IT.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Optional

from pydantic import BaseModel, Field, field_validator

from ai_blueprint.governance import GovernanceFramework, ComplianceCheck
from ai_blueprint.risk import RiskAssessor, Risk
from ai_blueprint.architecture import PatternLibrary, ArchitecturePattern
from ai_blueprint.cost import CostEstimator, CostBreakdown


class BusinessRequirement(BaseModel):
    """A single business requirement with metadata."""
    id: str
    description: str
    priority: str = "medium"  # critical, high, medium, low
    stakeholder: str = ""
    success_criteria: str = ""
    constraints: list[str] = Field(default_factory=list)
    related_requirements: list[str] = Field(default_factory=list)

    @field_validator("priority")
    @classmethod
    def validate_priority(cls, v: str) -> str:
        valid = {"critical", "high", "medium", "low"}
        if v.lower() not in valid:
            raise ValueError(f"Priority must be one of {valid}")
        return v.lower()


class SolutionBlueprint(BaseModel):
    """Complete AI solution blueprint — the final deliverable."""

    title: str
    version: str = "1.0"
    created_at: str = Field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )
    business_problem: str
    stakeholders: list[str] = Field(default_factory=list)
    requirements: list[BusinessRequirement] = Field(default_factory=list)
    architecture_summary: str = ""
    architecture_patterns: list[str] = Field(default_factory=list)
    data_pipeline_summary: str = ""
    model_selection: dict[str, str] = Field(default_factory=dict)
    risks: list[dict[str, Any]] = Field(default_factory=list)
    risk_score: float = 0.0
    compliance_checks: list[dict[str, Any]] = Field(default_factory=list)
    cost_breakdown: Optional[dict[str, Any]] = None
    total_estimated_cost_monthly: float = 0.0
    total_estimated_cost_yearly: float = 0.0
    implementation_timeline_weeks: int = 0
    team_composition: list[str] = Field(default_factory=list)
    success_metrics: list[str] = Field(default_factory=list)
    recommendations: list[str] = Field(default_factory=list)
    next_steps: list[str] = Field(default_factory=list)

    def summary(self) -> str:
        """One-paragraph executive summary."""
        lines = [
            f"Solution Blueprint: {self.title}",
            f"Business Problem: {self.business_problem}",
            f"Architecture: {self.architecture_summary}",
            f"Risk Score: {self.risk_score:.1f}/100 (lower is better)",
            f"Estimated Monthly Cost: ${self.total_estimated_cost_monthly:,.2f}",
            f"Timeline: {self.implementation_timeline_weeks} weeks",
        ]
        return "\n".join(lines)


class SolutionDesigner:
    """Orchestrates the end-to-end AI solution design process.

    This is the central class a Solution Designer uses to translate
    business needs into a complete, governed, costed blueprint.

    Usage:
        designer = SolutionDesigner()
        blueprint = designer.design(
            business_problem="Reduce manual ticket routing time by 80%",
            requirements=[...],
        )
        designer.export_blueprint(blueprint, "solution_brief.md")
    """

    def __init__(self) -> None:
        self.governance = GovernanceFramework()
        self.risk_assessor = RiskAssessor()
        self.pattern_library = PatternLibrary()
        self.cost_estimator = CostEstimator()

    def design(
        self,
        business_problem: str,
        requirements: list[BusinessRequirement],
        stakeholders: Optional[list[str]] = None,
        title: str = "AI Solution Blueprint",
        constraints: Optional[list[str]] = None,
    ) -> SolutionBlueprint:
        """Execute the full solution design methodology.

        Args:
            business_problem: Clear statement of the problem to solve.
            requirements: Prioritized list of business requirements.
            stakeholders: Key stakeholders involved.
            title: Solution title.
            constraints: Known constraints (budget, timeline, tech stack).

        Returns:
            A complete SolutionBlueprint ready for stakeholder review.
        """
        # Phase 1: Validate requirements
        validated_reqs = self._validate_requirements(requirements)

        # Phase 2: Architecture design
        patterns = self._select_architecture_patterns(
            business_problem, validated_reqs
        )
        arch_summary = self._synthesize_architecture(patterns, validated_reqs)
        data_summary = self._design_data_pipeline(validated_reqs)

        # Phase 3: Risk assessment
        risks = self.risk_assessor.assess(
            business_problem=business_problem,
            architecture=arch_summary,
            data_pipeline=data_summary,
        )
        risk_score = self.risk_assessor.aggregate_score(risks)

        # Phase 4: Compliance & governance
        compliance = self.governance.run_checks(
            business_problem=business_problem,
            architecture=arch_summary,
        )

        # Phase 5: Cost estimation
        cost = self.cost_estimator.estimate(
            architecture=arch_summary,
            data_pipeline=data_summary,
            patterns=patterns,
        )

        # Phase 6: Timeline & team
        timeline = self._estimate_timeline(validated_reqs, patterns)
        team = self._recommend_team(validated_reqs)

        # Phase 7: Success metrics
        success_metrics = self._define_success_metrics(validated_reqs)

        # Phase 8: Recommendations
        recommendations = self._generate_recommendations(
            risks, compliance, cost
        )

        return SolutionBlueprint(
            title=title,
            business_problem=business_problem,
            stakeholders=stakeholders or [],
            requirements=validated_reqs,
            architecture_summary=arch_summary,
            architecture_patterns=[p.name for p in patterns],
            data_pipeline_summary=data_summary,
            model_selection=self._select_models(business_problem),
            risks=[r.to_dict() for r in risks],
            risk_score=round(risk_score, 1),
            compliance_checks=compliance,
            cost_breakdown=cost.to_dict(),
            total_estimated_cost_monthly=cost.monthly_total,
            total_estimated_cost_yearly=cost.monthly_total * 12,
            implementation_timeline_weeks=timeline,
            team_composition=team,
            success_metrics=success_metrics,
            recommendations=recommendations,
            next_steps=[
                "Review blueprint with key stakeholders",
                "Prioritize Phase 1 requirements for sprint planning",
                "Initiate data readiness assessment",
                "Set up governance review board meeting",
                "Begin vendor/technology selection process",
            ],
        )

    def _validate_requirements(
        self, requirements: list[BusinessRequirement]
    ) -> list[BusinessRequirement]:
        """Validate and prioritize requirements.

        Ensures each requirement has a description and flags any
        that lack success criteria.
        """
        validated = []
        for req in requirements:
            if not req.description.strip():
                continue  # Skip empty requirements
            if not req.success_criteria:
                req.success_criteria = (
                    f"Stakeholder confirms {req.description[:50]}..."                )
            validated.append(req)
        # Sort by priority
        priority_order = {"critical": 0, "high": 1, "medium": 2, "low": 3}
        validated.sort(key=lambda r: priority_order.get(r.priority, 99))
        return validated

    def _select_architecture_patterns(
        self,
        business_problem: str,
        requirements: list[BusinessRequirement],
    ) -> list[ArchitecturePattern]:
        """Select appropriate architecture patterns based on requirements."""
        problem_lower = business_problem.lower()

        selected: list[ArchitecturePattern] = []

        # Detect pattern needs from problem statement
        if any(kw in problem_lower for kw in (
            "chat", "conversation", "assistant", "support",
            "question", "answer", "customer service", "help",
        )):
            selected.append(self.pattern_library.get("rag_chatbot"))

        if any(kw in problem_lower for kw in (
            "classification", "categorize", "routing", "triage",
            "sort", "label", "tag",
        )):
            selected.append(self.pattern_library.get("classification"))

        if any(kw in problem_lower for kw in (
            "predict", "forecast", "trend", "anomaly",
            "detect", "predictive",
        )):
            selected.append(self.pattern_library.get("predictive_analytics"))

        if any(kw in problem_lower for kw in (
            "automate", "workflow", "agent", "autonomous",
            "orchestrate", "pipeline",
        )):
            selected.append(self.pattern_library.get("agent_orchestration"))

        if any(kw in problem_lower for kw in (
            "document", "extract", "ocr", "scan",
            "form", "invoice", "contract",
        )):
            selected.append(self.pattern_library.get("document_intelligence"))

        if any(kw in problem_lower for kw in (
            "recommend", "personalize", "suggest", "match",
        )):
            selected.append(self.pattern_library.get("recommendation"))

        # Always include data pipeline if not already covered
        if not selected:
            selected.append(self.pattern_library.get("rag_chatbot"))
            selected.append(self.pattern_library.get("classification"))

        return selected

    def _synthesize_architecture(
        self,
        patterns: list[ArchitecturePattern],
        requirements: list[BusinessRequirement],
    ) -> str:
        """Synthesize selected patterns into an architecture description."""
        pattern_names = [p.name for p in patterns]
        return (
            f"Hybrid architecture combining: {', '.join(pattern_names)}. "
            f"Data flows through a managed pipeline with API gateway "
            f"for external integrations. Model serving via containerized "
            f"endpoints with auto-scaling. Monitoring and observability "
            f"integrated at every layer."
        )

    def _design_data_pipeline(
        self, requirements: list[BusinessRequirement]
    ) -> str:
        """Design the data pipeline architecture."""
        return (
            "Batch ingestion from source systems → data validation & "
            "cleansing layer → feature store → model input preparation → "
            "inference pipeline → results storage → analytics dashboard. "
            "All stages logged for audit trail and governance."
        )

    def _select_models(self, business_problem: str) -> dict[str, str]:
        """Select appropriate AI models based on the problem domain."""
        problem_lower = business_problem.lower()

        models: dict[str, str] = {
            "primary_llm": "Claude 3.5 Sonnet (Anthropic)",
            "fallback_llm": "GPT-4o (OpenAI)",
        }

        if any(kw in problem_lower for kw in ("embed", "search", "retrieval", "rag")):
            models["embedding"] = "text-embedding-3-large (OpenAI)"

        if any(kw in problem_lower for kw in ("classify", "categorize")):
            models["classification"] = "Fine-tuned BERT-based classifier"

        if any(kw in problem_lower for kw in ("image", "vision", "document", "ocr")):
            models["vision"] = "Claude 3.5 Sonnet (vision capable)"

        return models

    def _estimate_timeline(
        self,
        requirements: list[BusinessRequirement],
        patterns: list[ArchitecturePattern],
    ) -> int:
        """Estimate implementation timeline in weeks."""
        base = 4  # Minimum: 4 weeks
        critical_count = sum(1 for r in requirements if r.priority == "critical")
        high_count = sum(1 for r in requirements if r.priority == "high")

        # Each critical requirement adds 1-2 weeks
        weeks = base + critical_count * 1.5 + high_count * 0.5
        # Each architecture pattern adds time
        weeks += len(patterns) * 0.5
        return max(4, int(weeks))

    def _recommend_team(
        self, requirements: list[BusinessRequirement]
    ) -> list[str]:
        """Recommend team composition."""
        team = [
            "1 Solution Architect (lead)",
            "1 ML Engineer",
            "1 Data Engineer",
            "1 Backend Developer",
        ]
        critical_count = sum(1 for r in requirements if r.priority == "critical")
        if critical_count >= 3:
            team.append("1 Additional ML Engineer")
        if any("frontend" in r.description.lower() or "ui" in r.description.lower()
               for r in requirements):
            team.append("1 Frontend Developer")
        team.append("1 Project Manager / Scrum Master (part-time)")
        return team

    def _define_success_metrics(
        self, requirements: list[BusinessRequirement]
    ) -> list[str]:
        """Define measurable success metrics."""
        metrics = []
        for req in requirements:
            if req.success_criteria:
                metrics.append(
                    f"[{req.priority.upper()}] {req.success_criteria}"
                )
        if not metrics:
            metrics = [
                "User adoption rate > 80% within 90 days",
                "Response time < 2 seconds for 95th percentile",
                "System uptime > 99.9%",
                "Stakeholder satisfaction score > 4.0/5.0",
            ]
        return metrics

    def _generate_recommendations(
        self,
        risks: list[Risk],
        compliance: list[dict[str, Any]],
        cost: CostBreakdown,
    ) -> list[str]:
        """Generate actionable recommendations from analysis."""
        recs = []

        # Risk-based recommendations
        high_risks = [r for r in risks if r.severity == "high"]
        if high_risks:
            recs.append(
                f"Address {len(high_risks)} high-severity risks before "
                f"proceeding to production"
            )

        critical_risks = [r for r in risks if r.severity == "critical"]
        if critical_risks:
            recs.append(
                f"IMMEDIATE ACTION: {len(critical_risks)} critical risks "
                f"require mitigation before development begins"
            )

        # Compliance recommendations
        failed_checks = [c for c in compliance if not c.get("passed", True)]
        if failed_checks:
            recs.append(
                f"Resolve {len(failed_checks)} compliance gaps before deployment"
            )

        # Cost recommendations
        if cost.monthly_total > 5000:
            recs.append(
                "Consider phased rollout to manage costs — "
                "start with high-ROI use cases first"
            )

        # General
        recs.append(
            "Establish an AI governance board with quarterly review cadence"
        )
        recs.append(
            "Implement continuous model monitoring for drift, bias, and "
            "performance degradation"
        )

        return recs

    def export_blueprint(
        self,
        blueprint: SolutionBlueprint,
        filepath: Optional[str] = None,
    ) -> str:
        """Export blueprint as a markdown solution brief.

        Args:
            blueprint: The completed solution blueprint.
            filepath: Optional output path. Auto-generated if not provided.

        Returns:
            The filepath where the brief was saved.
        """
        if filepath is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filepath = f"solution_brief_{timestamp}.md"

        lines = [
            f"# {blueprint.title}",
            f"**Version:** {blueprint.version}",
            f"**Date:** {blueprint.created_at[:10]}",
            "",
            "## Executive Summary",
            "",
            blueprint.summary(),
            "",
            "## Business Problem",
            "",
            blueprint.business_problem,
            "",
            "## Requirements",
            "",
        ]

        for i, req in enumerate(blueprint.requirements, 1):
            lines.append(
                f"{i}. **[{req.priority.upper()}]** {req.description}"
            )
            if req.success_criteria:
                lines.append(f"   - _Success: {req.success_criteria}_")

        lines.extend([
            "",
            "## Architecture",
            "",
            blueprint.architecture_summary,
            "",
            "### Patterns Applied",
            "",
        ])

        for p in blueprint.architecture_patterns:
            lines.append(f"- {p}")

        lines.extend([
            "",
            "### Data Pipeline",
            "",
            blueprint.data_pipeline_summary,
            "",
            "### Model Selection",
            "",
        ])

        for role, model in blueprint.model_selection.items():
            lines.append(f"- **{role}:** {model}")

        lines.extend([
            "",
            "## Risk Assessment",
            "",
            f"**Aggregate Risk Score:** {blueprint.risk_score}/100",
            "",
        ])

        for risk in blueprint.risks:
            lines.append(
                f"- **[{risk.get('severity', 'N/A').upper()}]** "
                f"{risk.get('description', '')} "
                f"_(Score: {risk.get('score', 0)})_"
            )

        lines.extend([
            "",
            "## Compliance & Governance",
            "",
        ])

        for check in blueprint.compliance_checks:
            status = "✓" if check.get("passed") else "✗"
            lines.append(f"- {status} {check.get('check', '')}")

        if blueprint.cost_breakdown:
            lines.extend([
                "",
                "## Cost Estimation",
                "",
                f"**Monthly Total:** ${blueprint.total_estimated_cost_monthly:,.2f}",
                f"**Yearly Total:** ${blueprint.total_estimated_cost_yearly:,.2f}",
            ])

        lines.extend([
            "",
            "## Timeline & Team",
            "",
            f"**Estimated Timeline:** {blueprint.implementation_timeline_weeks} weeks",
            "",
            "**Team Composition:**",
        ])

        for role in blueprint.team_composition:
            lines.append(f"- {role}")

        lines.extend([
            "",
            "## Success Metrics",
            "",
        ])

        for metric in blueprint.success_metrics:
            lines.append(f"- {metric}")

        lines.extend([
            "",
            "## Recommendations",
            "",
        ])

        for rec in blueprint.recommendations:
            lines.append(f"- {rec}")

        lines.extend([
            "",
            "## Next Steps",
            "",
        ])

        for step in blueprint.next_steps:
            lines.append(f"{blueprint.next_steps.index(step) + 1}. {step}")

        import os
        os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)
        with open(filepath, "w") as f:
            f.write("\n".join(lines))

        return filepath
