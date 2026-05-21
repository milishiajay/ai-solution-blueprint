"""
Industry Standards Reference for AI Solution Design.

Covers:
- NIST AI Risk Management Framework (AI RMF 1.0)
- ISO/IEC 42001:2023 (AI Management System)
- Canadian PIPEDA (AI implications)
- EU AI Act (risk categories)
- OECD AI Principles
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Standard:
    """An AI governance standard or framework."""
    name: str
    organization: str
    year: str
    url: str
    summary: str
    key_requirements: list[str]
    applicability: str  # global, canada, eu, us


STANDARDS = [
    Standard(
        name="AI Risk Management Framework 1.0",
        organization="NIST",
        year="2023",
        url="https://www.nist.gov/itl/ai-risk-management-framework",
        summary=(
            "Voluntary framework for managing AI risks across the lifecycle. "
            "Four core functions: Govern, Map, Measure, Manage."
        ),
        key_requirements=[
            "Establish AI governance policies and processes",
            "Map AI system context and potential impacts",
            "Measure and monitor AI risks and trustworthiness",
            "Manage prioritized risks with mitigation strategies",
        ],
        applicability="global",
    ),
    Standard(
        name="ISO/IEC 42001:2023",
        organization="ISO/IEC",
        year="2023",
        url="https://www.iso.org/standard/81230.html",
        summary=(
            "International standard for AI Management Systems. Provides "
            "requirements for establishing, implementing, and improving "
            "AI management within organizations."
        ),
        key_requirements=[
            "AI policy and objectives defined by leadership",
            "Risk assessment and treatment planning",
            "AI system impact assessments",
            "Continuous monitoring and improvement",
            "Internal audit and management review processes",
        ],
        applicability="global",
    ),
    Standard(
        name="Personal Information Protection and Electronic Documents Act",
        organization="Government of Canada",
        year="2000 (amended 2023)",
        url="https://www.priv.gc.ca/en/privacy-topics/privacy-laws-in-canada/"
            "the-personal-information-protection-and-electronic-documents-act-pipeda/",
        summary=(
            "Canada's federal privacy law governing how private-sector "
            "organizations collect, use, and disclose personal information. "
            "AI systems processing personal data must comply."
        ),
        key_requirements=[
            "Obtain meaningful consent for data collection",
            "Limit collection to necessary purposes",
            "Implement safeguards proportional to sensitivity",
            "Provide access to personal information upon request",
            "Accountability for third-party data processing",
            "Breach notification to affected individuals and Commissioner",
        ],
        applicability="canada",
    ),
    Standard(
        name="EU AI Act",
        organization="European Commission",
        year="2024",
        url="https://artificialintelligenceact.eu/",
        summary=(
            "Risk-based regulation of AI systems in the EU market. "
            "Categorizes AI into unacceptable, high-risk, limited-risk, "
            "and minimal-risk tiers with corresponding requirements."
        ),
        key_requirements=[
            "Prohibited: social scoring, real-time biometric surveillance",
            "High-risk: conformity assessment, human oversight, transparency",
            "Limited-risk: transparency obligations (chatbots must disclose AI)",
            "General-purpose AI: model documentation, energy reporting, "
            "copyright compliance",
        ],
        applicability="eu",
    ),
    Standard(
        name="OECD AI Principles",
        organization="OECD",
        year="2019 (updated 2024)",
        url="https://oecd.ai/en/ai-principles",
        summary=(
            "First intergovernmental standard on AI. Five complementary "
            "values-based principles for responsible stewardship of "
            "trustworthy AI."
        ),
        key_requirements=[
            "Inclusive growth, sustainable development, and well-being",
            "Human-centered values and fairness",
            "Transparency and explainability",
            "Robustness, security, and safety",
            "Accountability",
        ],
        applicability="global",
    ),
]


def get_standards_by_region(region: str) -> list[Standard]:
    """Get standards applicable to a region.

    Args:
        region: 'canada', 'eu', 'us', 'global'
    """
    region = region.lower()
    if region == "canada":
        return [s for s in STANDARDS
                if s.applicability in ("canada", "global")]
    elif region == "eu":
        return [s for s in STANDARDS
                if s.applicability in ("eu", "global")]
    elif region == "us":
        return [s for s in STANDARDS
                if s.applicability in ("us", "global")]
    return STANDARDS


def get_pipeda_ai_checklist() -> list[str]:
    """Quick PIPEDA compliance checklist for AI projects."""
    return [
        "Define purpose: document why personal data is needed for the AI system",
        "Minimize data: only collect what's necessary for the defined purpose",
        "Obtain consent: ensure users know their data feeds AI — make opt-out easy",
        "Data quality: ensure training/input data is accurate and up-to-date",
        "Safeguards: encrypt PII, restrict access, audit all access",
        "Retention: define how long data is kept and automate purging",
        "Transparency: document how AI decisions are made (right to explanation)",
        "Accountability: assign a privacy officer responsible for AI data governance",
        "Third parties: bind vendors to PIPEDA-compliant data processing agreements",
        "Breach plan: have a documented response plan for AI-related data breaches",
    ]
