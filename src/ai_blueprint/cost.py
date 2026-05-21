"""
Cost Estimation — AI solution cost modeling with real pricing.

Models costs across:
- LLM inference (OpenAI, Anthropic, open-source)
- Infrastructure (compute, storage, networking)
- Data storage and processing
- Human oversight and operations
- Third-party services (vector DB, monitoring)

Pricing data current as of 2025-2026. Supports what-if scenarios.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ai_blueprint.architecture import ArchitecturePattern


# ── Current model pricing (USD per 1M tokens) ──
MODEL_PRICING = {
    # OpenAI
    "gpt-4o": {"input": 2.50, "output": 10.00},
    "gpt-4o-mini": {"input": 0.15, "output": 0.60},
    "gpt-4-turbo": {"input": 10.00, "output": 30.00},
    # Anthropic
    "claude-3.5-sonnet": {"input": 3.00, "output": 15.00},
    "claude-3-opus": {"input": 15.00, "output": 75.00},
    "claude-3-haiku": {"input": 0.25, "output": 1.25},
    # Open source (self-hosted)
    "llama-3-70b": {"input": 0.59, "output": 0.79, "gpu_hourly": 2.50},
    "mixtral-8x7b": {"input": 0.50, "output": 0.50, "gpu_hourly": 1.80},
}

# ── Infrastructure costs (monthly, USD) ──
INFRA_COSTS = {
    "compute_gpu_a10g": 1.10,  # per hour (AWS g5.xlarge equivalent)
    "compute_gpu_a100": 3.06,  # per hour (AWS p4d equivalent)
    "compute_cpu_4core": 0.17,  # per hour
    "compute_cpu_8core": 0.34,  # per hour
    "storage_s3_per_gb": 0.023,  # per GB per month
    "storage_db_per_gb": 0.12,  # per GB per month (RDS/managed)
    "vector_db_managed": 0.45,  # per hour (Pinecone standard)
    "networking_per_gb": 0.05,  # egress per GB
    "api_gateway_per_million": 3.50,  # per 1M requests
}

# ── Human operations costs (monthly) ──
HUMAN_COSTS = {
    "ml_engineer_hourly": 75.00,
    "data_engineer_hourly": 65.00,
    "devops_hourly": 60.00,
    "product_manager_hourly": 70.00,
    "compliance_review": 2000.00,  # per quarter
}


@dataclass
class CostBreakdown:
    """Detailed cost breakdown for an AI solution."""
    llm_inference_monthly: float = 0.0
    infrastructure_monthly: float = 0.0
    data_storage_monthly: float = 0.0
    third_party_services_monthly: float = 0.0
    human_operations_monthly: float = 0.0
    contingency_monthly: float = 0.0  # 15% buffer

    @property
    def monthly_total(self) -> float:
        return round(
            self.llm_inference_monthly
            + self.infrastructure_monthly
            + self.data_storage_monthly
            + self.third_party_services_monthly
            + self.human_operations_monthly
            + self.contingency_monthly,
            2,
        )

    @property
    def yearly_total(self) -> float:
        return round(self.monthly_total * 12, 2)

    def to_dict(self) -> dict[str, Any]:
        return {
            "llm_inference_monthly": self.llm_inference_monthly,
            "infrastructure_monthly": self.infrastructure_monthly,
            "data_storage_monthly": self.data_storage_monthly,
            "third_party_services_monthly": self.third_party_services_monthly,
            "human_operations_monthly": self.human_operations_monthly,
            "contingency_monthly": self.contingency_monthly,
            "monthly_total": self.monthly_total,
            "yearly_total": self.yearly_total,
        }


class CostEstimator:
    """Estimate total cost of ownership for AI solutions.

    Usage:
        estimator = CostEstimator()
        cost = estimator.estimate(
            architecture="RAG chatbot + classification pipeline",
            data_pipeline="Batch ingestion...",
            patterns=[rag_pattern, classification_pattern],
        )
        print(f"Monthly: ${cost.monthly_total:,.2f}")
    """

    # Default assumptions
    DEFAULT_MONTHLY_INFERENCE_TOKENS = 5_000_000  # 5M tokens/month
    DEFAULT_MONTHLY_REQUESTS = 50_000
    DEFAULT_STORAGE_GB = 100
    DEFAULT_GPU_HOURS_PER_DAY = 4

    def estimate(
        self,
        architecture: str,
        data_pipeline: str,
        patterns: list[ArchitecturePattern] | None = None,
        monthly_users: int = 500,
        monthly_requests_per_user: int = 100,
        custom_llm_model: str = "gpt-4o",
        self_hosted: bool = False,
    ) -> CostBreakdown:
        """Generate a complete cost estimate.

        Args:
            architecture: Architecture description.
            data_pipeline: Data pipeline description.
            patterns: Selected architecture patterns.
            monthly_users: Estimated number of users.
            monthly_requests_per_user: Average requests per user per month.
            custom_llm_model: Primary LLM model to use.
            self_hosted: Whether to use self-hosted open-source models.

        Returns:
            Detailed CostBreakdown.
        """
        total_requests = monthly_users * monthly_requests_per_user

        # ── LLM Inference ──
        if self_hosted:
            llm_cost = self._estimate_self_hosted_llm(patterns)
        else:
            llm_cost = self._estimate_api_llm(
                total_requests, custom_llm_model
            )

        # ── Infrastructure ──
        infra_cost = self._estimate_infrastructure(
            total_requests, patterns, self_hosted
        )

        # ── Data Storage ──
        storage_cost = self._estimate_storage(architecture, total_requests)

        # ── Third-party Services ──
        services_cost = self._estimate_services(patterns)

        # ── Human Operations ──
        human_cost = self._estimate_human_ops(patterns, self_hosted)

        # ── Contingency (15%) ──
        subtotal = llm_cost + infra_cost + storage_cost + services_cost + human_cost
        contingency = round(subtotal * 0.15, 2)

        return CostBreakdown(
            llm_inference_monthly=round(llm_cost, 2),
            infrastructure_monthly=round(infra_cost, 2),
            data_storage_monthly=round(storage_cost, 2),
            third_party_services_monthly=round(services_cost, 2),
            human_operations_monthly=round(human_cost, 2),
            contingency_monthly=contingency,
        )

    def _estimate_api_llm(
        self, total_requests: int, model: str
    ) -> float:
        """Estimate LLM API costs."""
        pricing = MODEL_PRICING.get(model, MODEL_PRICING["gpt-4o-mini"])

        # Estimate tokens per request
        avg_input_tokens = 2000
        avg_output_tokens = 500

        total_input = total_requests * avg_input_tokens
        total_output = total_requests * avg_output_tokens

        input_cost = (total_input / 1_000_000) * pricing["input"]
        output_cost = (total_output / 1_000_000) * pricing["output"]

        return input_cost + output_cost

    def _estimate_self_hosted_llm(
        self, patterns: list[ArchitecturePattern] | None
    ) -> float:
        """Estimate self-hosted LLM costs (GPU compute)."""
        gpu_hours_per_month = 30 * self.DEFAULT_GPU_HOURS_PER_DAY
        gpu_cost = gpu_hours_per_month * INFRA_COSTS["compute_gpu_a10g"]

        # Storage for model weights
        model_storage = 150 * INFRA_COSTS["storage_s3_per_gb"]

        return gpu_cost + model_storage

    def _estimate_infrastructure(
        self,
        total_requests: int,
        patterns: list[ArchitecturePattern] | None,
        self_hosted: bool,
    ) -> float:
        """Estimate infrastructure costs (compute, networking, API gateway)."""
        # API Gateway
        api_cost = (
            total_requests / 1_000_000
        ) * INFRA_COSTS["api_gateway_per_million"]

        # Compute (app servers, not GPU)
        compute_hours = 24 * 30  # 24/7 operation
        compute_cost = compute_hours * INFRA_COSTS["compute_cpu_4core"] * 2  # 2 instances

        # Networking
        network_gb = total_requests * 0.001  # ~1KB per request
        network_cost = network_gb * INFRA_COSTS["networking_per_gb"]

        return api_cost + compute_cost + network_cost

    def _estimate_storage(
        self, architecture: str, total_requests: int
    ) -> float:
        """Estimate data storage costs."""
        arch_lower = architecture.lower()
        base_storage = self.DEFAULT_STORAGE_GB

        # Vector DB needs more storage
        if any(kw in arch_lower for kw in ("vector", "rag", "embedding")):
            base_storage += 50

        storage_cost = base_storage * INFRA_COSTS["storage_s3_per_gb"]

        # Managed DB
        db_cost = 20 * INFRA_COSTS["storage_db_per_gb"]

        return storage_cost + db_cost

    def _estimate_services(
        self, patterns: list[ArchitecturePattern] | None
    ) -> float:
        """Estimate third-party service costs."""
        if not patterns:
            return 100.00  # Default: monitoring only

        cost = 0.0
        pattern_names = [p.name.lower() for p in patterns]

        # Vector DB
        if any("rag" in n or "vector" in n for n in pattern_names):
            cost += INFRA_COSTS["vector_db_managed"] * 24 * 30  # 24/7

        # Monitoring (always included)
        cost += 50.00  # Basic monitoring stack

        # LLM observability
        cost += 100.00  # LangSmith or similar

        return cost

    def _estimate_human_ops(
        self,
        patterns: list[ArchitecturePattern] | None,
        self_hosted: bool,
    ) -> float:
        """Estimate human operations costs (fractional team time)."""
        # Assume a fraction of FTE time for ongoing operations
        ml_hours = 40  # 10 hours/week
        devops_hours = 20  # 5 hours/week

        if self_hosted:
            ml_hours += 20
            devops_hours += 10

        ml_cost = ml_hours * HUMAN_COSTS["ml_engineer_hourly"]
        devops_cost = devops_hours * HUMAN_COSTS["devops_hourly"]
        compliance = HUMAN_COSTS["compliance_review"] / 3  # Monthly fraction

        return ml_cost + devops_cost + compliance

    def what_if(
        self,
        base: CostBreakdown,
        users_multiplier: float = 2.0,
        model: str = "gpt-4o-mini",
    ) -> CostBreakdown:
        """Run a what-if scenario.

        Args:
            base: Base cost breakdown.
            users_multiplier: Scale users by this factor.
            model: Switch to this model.

        Returns:
            Adjusted CostBreakdown.
        """
        new_llm = base.llm_inference_monthly * users_multiplier
        new_infra = base.infrastructure_monthly * (1 + (users_multiplier - 1) * 0.3)
        new_storage = base.data_storage_monthly * users_multiplier
        new_services = base.third_party_services_monthly * (1 + (users_multiplier - 1) * 0.2)
        new_human = base.human_operations_monthly * 1.1  # Human ops don't scale linearly
        subtotal = new_llm + new_infra + new_storage + new_services + new_human

        return CostBreakdown(
            llm_inference_monthly=round(new_llm, 2),
            infrastructure_monthly=round(new_infra, 2),
            data_storage_monthly=round(new_storage, 2),
            third_party_services_monthly=round(new_services, 2),
            human_operations_monthly=round(new_human, 2),
            contingency_monthly=round(subtotal * 0.15, 2),
        )
