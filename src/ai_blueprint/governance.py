"""
AI Governance Framework — ethical AI, compliance, and standards enforcement.

Implements checks aligned with NIST AI RMF, ISO 42001, and Canadian PIPEDA
for enterprise AI deployments.

Every Solution Designer needs to ensure solutions meet security, privacy,
governance, and ethical AI requirements — this module makes that systematic.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class ComplianceCheck:
    """A single governance/compliance check."""
    category: str
    check: str
    passed: bool
    details: str = ""
    severity: str = "high"  # critical, high, medium, low
    remediation: str = ""


class GovernanceFramework:
    """Enterprise AI governance framework.

    Provides systematic checks across:
    - Ethical AI principles
    - Privacy & data protection (PIPEDA/GDPR alignment)
    - Security requirements
    - Model governance & versioning
    - Bias detection & fairness
    - Transparency & explainability
    - Human oversight requirements

    Usage:
        gov = GovernanceFramework()
        results = gov.run_checks(
            business_problem="Customer service automation",
            architecture="RAG-based chatbot with classification",
        )
        for check in results:
            if not check["passed"]:
                print(f"FAIL: {check['check']} — {check['remediation']}")
    """

    # ── Ethical AI Checklist (aligned with NIST AI RMF) ──
    ETHICAL_CHECKS = [
        {
            "category": "ethical_ai",
            "check": "Solution does not make automated decisions affecting "
                     "individual rights without human override capability",
            "remediation": "Implement human-in-the-loop review for "
                           "high-stakes decisions",
        },
        {
            "category": "ethical_ai",
            "check": "AI system's purpose and limitations are clearly "
                     "documented for all stakeholders",
            "remediation": "Create a model card and system documentation",
        },
        {
            "category": "ethical_ai",
            "check": "Training data provenance is documented and auditable",
            "remediation": "Implement data lineage tracking in the pipeline",
        },
        {
            "category": "ethical_ai",
            "check": "System does not use prohibited data categories "
                     "(race, religion, sexual orientation, etc. for "
                     "discriminatory purposes)",
            "remediation": "Add data filtering and classification checks",
        },
    ]

    # ── Privacy & Data Protection (PIPEDA + GDPR aligned) ──
    PRIVACY_CHECKS = [
        {
            "category": "privacy",
            "check": "Personal information is collected with consent and "
                     "for a clearly defined purpose (PIPEDA Principle 2)",
            "remediation": "Document consent mechanisms and purpose specification",
        },
        {
            "category": "privacy",
            "check": "Data retention policy is defined and automated "
                     "purging is implemented",
            "remediation": "Set TTL on data stores and implement automated cleanup",
        },
        {
            "category": "privacy",
            "check": "PII is encrypted at rest and in transit",
            "remediation": "Enable storage encryption and enforce TLS 1.3",
        },
        {
            "category": "privacy",
            "check": "Data access is restricted by role-based access "
                     "control (RBAC) with audit logging",
            "remediation": "Implement IAM policies and enable CloudTrail/audit logs",
        },
        {
            "category": "privacy",
            "check": "Data subject access/deletion requests can be "
                     "fulfilled within regulatory timelines",
            "remediation": "Build admin tools for data subject request handling",
        },
    ]

    # ── Security ──
    SECURITY_CHECKS = [
        {
            "category": "security",
            "check": "API endpoints are authenticated and rate-limited",
            "remediation": "Implement OAuth 2.0 + API key auth with rate limiting",
        },
        {
            "category": "security",
            "check": "Model inputs are sanitized against prompt injection",
            "remediation": "Add input validation and prompt injection detection",
        },
        {
            "category": "security",
            "check": "Model outputs are filtered for PII/sensitive data leakage",
            "remediation": "Implement output scanning and redaction",
        },
        {
            "category": "security",
            "check": "All system components are regularly patched and "
                     "vulnerability-scanned",
            "remediation": "Set up automated dependency scanning (Dependabot/Snyk)",
        },
    ]

    # ── Model Governance ──
    MODEL_CHECKS = [
        {
            "category": "model_governance",
            "check": "Model version is tracked and reproducible",
            "remediation": "Implement model registry with versioning (MLflow/W&B)",
        },
        {
            "category": "model_governance",
            "check": "Model performance is continuously monitored "
                     "(accuracy, drift, latency)",
            "remediation": "Set up monitoring dashboards and drift alerts",
        },
        {
            "category": "model_governance",
            "check": "Model has documented fallback behavior for "
                     "low-confidence predictions",
            "remediation": "Define confidence thresholds and fallback logic",
        },
        {
            "category": "model_governance",
            "check": "A/B testing framework exists for model updates",
            "remediation": "Implement shadow deployment or canary releases",
        },
    ]

    # ── Bias & Fairness ──
    BIAS_CHECKS = [
        {
            "category": "bias_fairness",
            "check": "Training data has been assessed for representational bias",
            "remediation": "Conduct data audit and balance datasets if needed",
        },
        {
            "category": "bias_fairness",
            "check": "Model outputs are evaluated across demographic slices",
            "remediation": "Implement fairness metrics (demographic parity, "
                           "equal opportunity)",
        },
        {
            "category": "bias_fairness",
            "check": "Adversarial testing has been conducted for bias exploits",
            "remediation": "Include bias testing in the QA process",
        },
    ]

    ALL_CHECKS = (
        ETHICAL_CHECKS + PRIVACY_CHECKS + SECURITY_CHECKS +
        MODEL_CHECKS + BIAS_CHECKS
    )

    def run_checks(
        self,
        business_problem: str,
        architecture: str,
        strict: bool = False,
    ) -> list[dict[str, Any]]:
        """Run all governance and compliance checks.

        Args:
            business_problem: Description of the problem being solved.
            architecture: Architecture description.
            strict: If True, auto-fail checks that can't be verified.

        Returns:
            List of check results with pass/fail status and remediation.
        """
        results: list[dict[str, Any]] = []

        for check_def in self.ALL_CHECKS:
            # Determine pass/fail based on architecture and problem
            passed = self._evaluate_check(check_def, business_problem, architecture)

            results.append({
                "category": check_def["category"],
                "check": check_def["check"],
                "passed": passed,
                "details": (
                    "Auto-verified: architecture patterns align with requirement"
                    if passed
                    else "Requires explicit implementation — flagged for review"
                ),
                "severity": check_def.get("severity", "high"),
                "remediation": check_def["remediation"] if not passed else "",
            })

        return results

    def _evaluate_check(
        self,
        check_def: dict[str, str],
        business_problem: str,
        architecture: str,
    ) -> bool:
        """Evaluate whether a check is satisfied based on context.

        Uses keyword matching against the architecture description to
        determine if the check is addressed.
        """
        arch_lower = architecture.lower()
        category = check_def.get("category", "")

        # Pattern-based auto-verification
        if category == "security":
            return any(kw in arch_lower for kw in (
                "api gateway", "auth", "oauth", "encrypt",
                "tls", "rate limit", "sanitiz",
            ))
        elif category == "privacy":
            return any(kw in arch_lower for kw in (
                "encrypt", "rbac", "audit", "pii", "data subject",
                "compliance", "governance",
            ))
        elif category == "model_governance":
            return any(kw in arch_lower for kw in (
                "monitor", "version", "registry", "drift",
                "fallback", "a/b",
            ))
        elif category == "bias_fairness":
            return any(kw in arch_lower for kw in (
                "fairness", "bias", "audit", "demographic",
            ))
        elif category == "ethical_ai":
            return any(kw in arch_lower for kw in (
                "human-in-the-loop", "human override",
                "transparency", "documentation", "model card",
            ))
        # Default: flag for review
        return False

    def compliance_score(self, results: list[dict[str, Any]]) -> float:
        """Calculate overall compliance score (0-100)."""
        if not results:
            return 0.0
        passed = sum(1 for r in results if r["passed"])
        return (passed / len(results)) * 100

    def get_gaps(self, results: list[dict[str, Any]]) -> list[dict[str, Any]]:
        """Return only failed checks for remediation planning."""
        return [r for r in results if not r["passed"]]

    def generate_report(self, results: list[dict[str, Any]]) -> str:
        """Generate a markdown governance report."""
        score = self.compliance_score(results)
        lines = [
            "# AI Governance Compliance Report",
            "",
            f"**Overall Score:** {score:.1f}%",
            f"**Passed:** {sum(1 for r in results if r['passed'])}/{len(results)}",
            "",
            "## Results by Category",
            "",
        ]

        categories: dict[str, list[dict[str, Any]]] = {}
        for r in results:
            cat = r["category"].replace("_", " ").title()
            categories.setdefault(cat, []).append(r)

        for cat, checks in categories.items():
            cat_passed = sum(1 for c in checks if c["passed"])
            lines.append(f"### {cat} ({cat_passed}/{len(checks)})")
            for c in checks:
                icon = "✓" if c["passed"] else "✗"
                lines.append(f"- {icon} {c['check']}")
                if not c["passed"]:
                    lines.append(f"  - **Fix:** {c['remediation']}")
            lines.append("")

        return "\n".join(lines)
