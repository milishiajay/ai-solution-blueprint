"""
Pre-built AI Solution Patterns — ready-to-customize templates.

Each pattern is a starting point that a Solution Designer can adapt
to specific business requirements. These encode proven architectures
for common enterprise AI use cases.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class SolutionTemplate:
    """A reusable AI solution template with pre-configured defaults."""
    name: str
    description: str
    use_cases: list[str]
    recommended_patterns: list[str]
    typical_stakeholders: list[str]
    success_metrics: list[str]
    estimated_timeline_weeks: int
    complexity: str  # low, medium, high
    team_template: list[str]


class SolutionPatterns:
    """Pre-built solution templates for common enterprise AI use cases.

    Usage:
        patterns = SolutionPatterns()
        template = patterns.get("customer_service_automation")
        print(f"Recommended patterns: {template.recommended_patterns}")
    """

    TEMPLATES: dict[str, SolutionTemplate] = {
        "customer_service_automation": SolutionTemplate(
            name="Customer Service Automation",
            description=(
                "AI-powered customer service system with intelligent ticket "
                "classification, auto-routing, and RAG-based response generation. "
                "Humans handle edge cases; AI handles routine queries."
            ),
            use_cases=[
                "Customer support ticket auto-classification",
                "Knowledge base Q&A for support agents",
                "Automated response suggestion",
                "Escalation detection and routing",
            ],
            recommended_patterns=[
                "rag_chatbot",
                "classification",
            ],
            typical_stakeholders=[
                "VP Customer Experience",
                "Support Operations Director",
                "IT Infrastructure Manager",
                "Data Privacy Officer",
            ],
            success_metrics=[
                "First-response time reduced by 60%",
                "Ticket classification accuracy > 90%",
                "Agent productivity increase of 40%",
                "Customer satisfaction (CSAT) maintained or improved",
            ],
            estimated_timeline_weeks=8,
            complexity="medium",
            team_template=[
                "1 Solution Architect",
                "1 ML Engineer",
                "1 Data Engineer",
                "1 Backend Developer",
                "1 UX Designer (part-time)",
                "1 Project Manager (part-time)",
            ],
        ),

        "intelligent_document_processing": SolutionTemplate(
            name="Intelligent Document Processing",
            description=(
                "End-to-end document processing pipeline with OCR, entity "
                "extraction, validation, and downstream system integration. "
                "Handles invoices, contracts, forms, and reports."
            ),
            use_cases=[
                "Invoice processing and AP automation",
                "Contract analysis and clause extraction",
                "Insurance claim form processing",
                "Regulatory filing extraction",
            ],
            recommended_patterns=[
                "document_intelligence",
                "classification",
            ],
            typical_stakeholders=[
                "CFO / Finance Director",
                "Legal & Compliance Officer",
                "Operations Manager",
                "IT Director",
            ],
            success_metrics=[
                "Manual data entry reduced by 85%",
                "Processing time per document < 30 seconds",
                "Extraction accuracy > 95%",
                "Cost per document reduced by 70%",
            ],
            estimated_timeline_weeks=12,
            complexity="high",
            team_template=[
                "1 Solution Architect",
                "1 ML Engineer (NLP/Vision)",
                "1 Data Engineer",
                "1 Backend Developer",
                "1 Compliance Specialist (part-time)",
                "1 Project Manager",
            ],
        ),

        "predictive_maintenance": SolutionTemplate(
            name="Predictive Maintenance System",
            description=(
                "IoT sensor data pipeline feeding ML models that predict "
                "equipment failures before they happen. Reduces downtime "
                "and maintenance costs through data-driven scheduling."
            ),
            use_cases=[
                "Manufacturing equipment monitoring",
                "Fleet vehicle maintenance prediction",
                "HVAC system failure forecasting",
                "Energy grid asset management",
            ],
            recommended_patterns=[
                "predictive_analytics",
            ],
            typical_stakeholders=[
                "VP Operations",
                "Plant Manager",
                "Maintenance Director",
                "CIO/CTO",
            ],
            success_metrics=[
                "Unplanned downtime reduced by 50%",
                "Maintenance costs reduced by 25%",
                "Prediction accuracy > 85% (30-day horizon)",
                "ROI within 12 months of deployment",
            ],
            estimated_timeline_weeks=16,
            complexity="high",
            team_template=[
                "1 Solution Architect",
                "2 ML Engineers",
                "1 Data Engineer (IoT specialist)",
                "1 DevOps Engineer",
                "1 Domain Expert (maintenance)",
                "1 Project Manager",
            ],
        ),

        "sales_agent_assist": SolutionTemplate(
            name="AI Sales Agent Assistant",
            description=(
                "AI-powered assistant that provides real-time guidance to sales "
                "reps during calls/meetings. Suggests talking points, surfaces "
                "relevant case studies, and automates CRM updates."
            ),
            use_cases=[
                "Real-time sales call guidance",
                "Automated CRM activity logging",
                "Lead prioritization and scoring",
                "Proposal/pitch generation",
            ],
            recommended_patterns=[
                "rag_chatbot",
                "agent_orchestration",
            ],
            typical_stakeholders=[
                "VP Sales",
                "Sales Operations Director",
                "CRM Administrator",
                "Revenue Operations Manager",
            ],
            success_metrics=[
                "Sales rep ramp time reduced by 40%",
                "CRM data completeness > 95%",
                "Deal velocity increased by 20%",
                "Win rate improvement of 10%",
            ],
            estimated_timeline_weeks=10,
            complexity="medium",
            team_template=[
                "1 Solution Architect",
                "1 ML Engineer",
                "1 Data Engineer",
                "1 Backend Developer (API integrations)",
                "1 Sales Operations Specialist (part-time)",
                "1 Project Manager",
            ],
        ),

        "fraud_detection": SolutionTemplate(
            name="Fraud Detection System",
            description=(
                "Real-time anomaly detection system using ML models to identify "
                "fraudulent transactions, patterns, or behaviors. Includes case "
                "management for investigation workflow."
            ),
            use_cases=[
                "Payment fraud detection",
                "Insurance claim fraud",
                "Account takeover detection",
                "Anti-money laundering (AML) screening",
            ],
            recommended_patterns=[
                "predictive_analytics",
                "classification",
            ],
            typical_stakeholders=[
                "Chief Risk Officer",
                "Compliance Director",
                "Fraud Operations Manager",
                "CISO",
            ],
            success_metrics=[
                "Fraud detection rate > 95%",
                "False positive rate < 5%",
                "Detection time < 100ms for real-time",
                "Investigation time reduced by 60%",
            ],
            estimated_timeline_weeks=14,
            complexity="high",
            team_template=[
                "1 Solution Architect",
                "2 ML Engineers (anomaly detection)",
                "1 Data Engineer",
                "1 Backend Developer",
                "1 Compliance/Regulatory Specialist",
                "1 Project Manager",
            ],
        ),

        "hr_talent_matching": SolutionTemplate(
            name="HR Talent Intelligence",
            description=(
                "AI-powered talent matching and skills analysis. Matches "
                "candidates to roles, identifies skill gaps, and recommends "
                "learning paths for internal mobility."
            ),
            use_cases=[
                "Candidate-to-role matching",
                "Skills gap analysis",
                "Internal mobility recommendations",
                "Job description optimization",
            ],
            recommended_patterns=[
                "recommendation",
                "classification",
            ],
            typical_stakeholders=[
                "CHRO / VP People",
                "Talent Acquisition Director",
                "L&D Manager",
                "HRIS Administrator",
            ],
            success_metrics=[
                "Time-to-hire reduced by 30%",
                "Candidate quality score improvement of 25%",
                "Internal mobility applications up by 50%",
                "Recruiter productivity increase of 35%",
            ],
            estimated_timeline_weeks=10,
            complexity="medium",
            team_template=[
                "1 Solution Architect",
                "1 ML Engineer",
                "1 Data Engineer",
                "1 Backend Developer",
                "1 HR Systems Specialist (part-time)",
                "1 Project Manager",
            ],
        ),
    }

    def get(self, template_name: str) -> SolutionTemplate:
        """Retrieve a solution template by name."""
        if template_name not in self.TEMPLATES:
            available = ", ".join(self.TEMPLATES.keys())
            raise KeyError(
                f"Template '{template_name}' not found. Available: {available}"
            )
        return self.TEMPLATES[template_name]

    def list_all(self) -> list[str]:
        return list(self.TEMPLATES.keys())

    def search_by_industry(self, keyword: str) -> list[SolutionTemplate]:
        """Find templates relevant to an industry."""
        kw = keyword.lower()
        results = []
        for t in self.TEMPLATES.values():
            text = (t.name + " " + t.description + " " +
                    " ".join(t.use_cases)).lower()
            if kw in text:
                results.append(t)
        return results
