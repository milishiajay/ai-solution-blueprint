"""
AI Solution Blueprint — Enterprise AI Solution Design Framework.

Translate business requirements into governed, costed, standards-compliant
AI architectures. Built for Solution Designers who bridge business and
technology at the enterprise level.

Author: Jay Milishia
GitHub: milishiajay
"""

__version__ = "1.0.0"
__author__ = "Jay Milishia"

from ai_blueprint.solution_designer import SolutionDesigner, SolutionBlueprint
from ai_blueprint.governance import GovernanceFramework, ComplianceCheck
from ai_blueprint.risk import RiskAssessor, Risk, RiskMatrix
from ai_blueprint.architecture import ArchitecturePattern, PatternLibrary
from ai_blueprint.cost import CostEstimator, CostBreakdown
from ai_blueprint.patterns import SolutionPatterns

__all__ = [
    "SolutionDesigner",
    "SolutionBlueprint",
    "GovernanceFramework",
    "ComplianceCheck",
    "RiskAssessor",
    "Risk",
    "RiskMatrix",
    "ArchitecturePattern",
    "PatternLibrary",
    "CostEstimator",
    "CostBreakdown",
    "SolutionPatterns",
]
