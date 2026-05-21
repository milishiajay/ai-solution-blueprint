"""
Architecture Pattern Library — reusable AI solution architecture patterns.

Each pattern includes Mermaid diagrams, pros/cons, when to use, and
implementation guidance. Designed to help Solution Designers quickly
select and compose the right architecture for business requirements.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class ArchitecturePattern:
    """A reusable AI architecture pattern."""
    name: str
    description: str
    category: str  # e.g., "data_pipeline", "model_serving", "agent"
    mermaid: str  # Mermaid diagram in docstring
    use_cases: list[str] = field(default_factory=list)
    pros: list[str] = field(default_factory=list)
    cons: list[str] = field(default_factory=list)
    dependencies: list[str] = field(default_factory=list)
    cost_profile: str = "medium"  # low, medium, high

    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "description": self.description,
            "category": self.category,
            "use_cases": self.use_cases,
            "pros": self.pros,
            "cons": self.cons,
            "cost_profile": self.cost_profile,
        }


class PatternLibrary:
    """Library of proven AI architecture patterns.

    Usage:
        library = PatternLibrary()
        rag = library.get("rag_chatbot")
        print(rag.mermaid)
        print(f"Pros: {', '.join(rag.pros)}")
    """

    PATTERNS: dict[str, ArchitecturePattern] = {
        "rag_chatbot": ArchitecturePattern(
            name="RAG-Powered Chatbot",
            description=(
                "Retrieval-Augmented Generation architecture for knowledge-base "
                "Q&A. Combines vector search with LLM generation for accurate, "
                "contextual responses grounded in enterprise data."
            ),
            category="conversational_ai",
            mermaid="""graph TB
    A[User Query] --> B[API Gateway]
    B --> C[Query Router]
    C --> D[Vector Search - Pinecone/Weaviate]
    C --> E[LLM Generation - Claude/GPT-4]
    D --> F[Context Assembly]
    E --> F
    F --> G[Response Synthesis]
    G --> H[Output Filter/Safety]
    H --> I[User Response]

    subgraph Data Pipeline
        J[Documents] --> K[Chunking]
        K --> L[Embedding Model]
        L --> D
    end

    subgraph Monitoring
        M[Metrics: latency, relevance, cost]
        N[Drift Detection]
        O[User Feedback Loop]
    end

    I -.-> O
    G -.-> M""",
            use_cases=[
                "Enterprise knowledge base Q&A",
                "Customer support automation",
                "Internal documentation search",
                "Compliance/legal document search",
            ],
            pros=[
                "Grounded in real data — reduces hallucination",
                "Easy to update knowledge base without retraining",
                "Citations and sources increase trust",
                "Scales to millions of documents",
            ],
            cons=[
                "Requires quality document preprocessing",
                "Retrieval quality depends on embedding model",
                "Latency is higher than pure LLM",
                "Complexity of managing vector DB + LLM",
            ],
            cost_profile="medium",
            dependencies=[
                "Vector database (Pinecone/Weaviate/Qdrant)",
                "LLM API (Claude/GPT-4)",
                "Embedding model",
            ],
        ),

        "classification": ArchitecturePattern(
            name="Intelligent Classification Pipeline",
            description=(
                "Multi-stage classification system using LLMs or fine-tuned "
                "models to categorize, route, and triage incoming content "
                "(tickets, emails, documents)."
            ),
            category="ml_pipeline",
            mermaid="""graph LR
    A[Incoming Content] --> B[Preprocessing]
    B --> C[Feature Extraction]
    C --> D[Primary Classifier - LLM]
    D --> E{Confidence > Threshold?}
    E -->|Yes| F[Auto-Route]
    E -->|No| G[Human Review Queue]
    F --> H[CRM/Ticketing System]
    G --> H
    H --> I[Analytics Dashboard]

    subgraph Training Loop
        J[Labeled Data] --> K[Fine-tune Model]
        K --> D
        G --> J
    end""",
            use_cases=[
                "Customer ticket routing",
                "Email triage and categorization",
                "Document classification",
                "Sentiment analysis pipeline",
            ],
            pros=[
                "Reduces manual triage time by 70-90%",
                "Human-in-the-loop for edge cases",
                "Continuous improvement from feedback",
                "Auditable classification decisions",
            ],
            cons=[
                "Requires labeled training data",
                "Class imbalance can affect accuracy",
                "Cold start: poor accuracy initially",
                "Needs ongoing monitoring for drift",
            ],
            cost_profile="low",
            dependencies=[
                "LLM API or fine-tuned classifier",
                "CRM/ticketing system integration",
                "Human review interface",
            ],
        ),

        "predictive_analytics": ArchitecturePattern(
            name="Predictive Analytics Pipeline",
            description=(
                "Batch or streaming pipeline for forecasting, anomaly detection, "
                "and predictive insights from structured enterprise data."
            ),
            category="data_pipeline",
            mermaid="""graph TB
    A[Source Systems ERP/CRM/DB] --> B[Data Ingestion - Batch/Stream]
    B --> C[Data Lake / Warehouse]
    C --> D[Feature Engineering]
    D --> E[Model Training]
    D --> F[Feature Store]
    E --> G[Model Registry]
    G --> H[Model Serving]
    F --> H
    H --> I[Predictions API]
    I --> J[BI Dashboard - Power BI/Tableau]
    I --> K[Automated Actions]

    subgraph Monitoring
        L[Data Drift Monitor]
        M[Model Performance Monitor]
        N[Alerting System]
    end

    H -.-> L
    H -.-> M
    M -.-> N""",
            use_cases=[
                "Demand forecasting",
                "Anomaly/fraud detection",
                "Predictive maintenance",
                "Customer churn prediction",
            ],
            pros=[
                "Batch + streaming flexibility",
                "Feature store enables reuse",
                "Model registry ensures governance",
                "Integrates with existing BI tools",
            ],
            cons=[
                "Significant infrastructure investment",
                "Requires data engineering team",
                "Feature engineering is labor-intensive",
                "Cold start: needs historical data",
            ],
            cost_profile="high",
            dependencies=[
                "Data warehouse (Snowflake/BigQuery/Redshift)",
                "Feature store (Feast/Tecton)",
                "Model registry (MLflow/W&B)",
                "BI tool (Power BI/Tableau)",
            ],
        ),

        "agent_orchestration": ArchitecturePattern(
            name="Multi-Agent Orchestration",
            description=(
                "Coordinated system of specialized AI agents that decompose "
                "complex tasks, execute tools, and aggregate results. Each agent "
                "has a narrow domain with defined inputs/outputs."
            ),
            category="agent_system",
            mermaid="""graph TB
    A[User Request] --> B[Orchestrator Agent]
    B --> C{Task Decomposition}
    C --> D[Research Agent]
    C --> E[Data Agent]
    C --> F[Action Agent]
    D --> G[Web Search API]
    D --> H[Document Store]
    E --> I[SQL Database]
    E --> J[API Integrations]
    F --> K[Email/Calendar]
    F --> L[CRM Updates]
    G --> M[Result Aggregator]
    H --> M
    I --> M
    J --> M
    K --> M
    L --> M
    M --> N[Quality Check Agent]
    N --> O[Final Response]

    subgraph Memory
        P[Short-term: Conversation Context]
        Q[Long-term: Vector Store]
    end

    B -.-> P
    M -.-> Q""",
            use_cases=[
                "Complex workflow automation",
                "Multi-step research and reporting",
                "Intelligent process orchestration",
                "Autonomous operations management",
            ],
            pros=[
                "Handles complex, multi-step tasks",
                "Specialized agents = better quality per domain",
                "Scalable — add agents without refactoring",
                "Natural audit trail through agent logs",
            ],
            cons=[
                "Higher latency due to multi-step execution",
                "Coordination complexity",
                "Higher cost per task (multiple LLM calls)",
                "Debugging across agents is challenging",
            ],
            cost_profile="high",
            dependencies=[
                "LLM APIs (multiple calls per task)",
                "Orchestration framework (LangChain, OpenClaw, etc.)",
                "Vector store for memory",
                "External API integrations",
            ],
        ),

        "document_intelligence": ArchitecturePattern(
            name="Document Intelligence System",
            description=(
                "End-to-end pipeline for extracting, understanding, and acting "
                "on information from documents (PDFs, scans, forms, invoices)."
            ),
            category="computer_vision",
            mermaid="""graph TB
    A[Document Upload] --> B[Format Detection]
    B --> C{Is Scanned?}
    C -->|Yes| D[OCR Engine]
    C -->|No| E[Text Extraction]
    D --> F[Layout Analysis]
    E --> F
    F --> G[Entity Extraction - LLM/Vision]
    G --> H[Validation Rules]
    H --> I{Valid?}
    I -->|Yes| J[Structured Output - JSON]
    I -->|No| K[Human Review]
    K --> J
    J --> L[Downstream Systems - ERP/CRM]

    subgraph Learning
        K --> M[Training Data]
        M --> N[Model Improvement]
    end""",
            use_cases=[
                "Invoice processing automation",
                "Contract analysis and extraction",
                "Form processing (insurance, healthcare)",
                "ID/document verification",
            ],
            pros=[
                "Reduces manual data entry by 80-95%",
                "Handles diverse document formats",
                "Human-in-the-loop catches edge cases",
                "Continuous improvement from corrections",
            ],
            cons=[
                "OCR quality varies by document condition",
                "Complex layouts can confuse extraction",
                "Sensitive documents require extra security",
                "Integration with legacy document systems",
            ],
            cost_profile="medium",
            dependencies=[
                "OCR engine (Tesseract/AWS Textract/Azure)",
                "Vision LLM (Claude/GPT-4 Vision)",
                "Document storage (S3/Blob)",
                "Human review interface",
            ],
        ),

        "recommendation": ArchitecturePattern(
            name="Recommendation Engine",
            description=(
                "Hybrid recommendation system combining collaborative filtering "
                "with content-based recommendations, optionally enhanced by LLMs "
                "for cold-start and explanation generation."
            ),
            category="ml_pipeline",
            mermaid="""graph TB
    A[User Actions] --> B[Event Stream]
    B --> C[Feature Pipeline]
    C --> D[User Profile Store]
    C --> E[Item Feature Store]
    D --> F[Collaborative Filtering]
    E --> F
    D --> G[Content-Based Filtering]
    E --> G
    F --> H[Hybrid Ranker]
    G --> H
    H --> I[LLM Re-ranker + Explanation]
    I --> J[Recommendation API]
    J --> K[Application]

    subgraph Offline
        L[Model Training - Weekly]
        M[A/B Test Framework]
    end

    L --> F
    J -.-> M""",
            use_cases=[
                "E-commerce product recommendations",
                "Content/article recommendations",
                "Job/candidate matching",
                "Personalized learning paths",
            ],
            pros=[
                "Hybrid approach covers cold start and established users",
                "LLM explanations build user trust",
                "A/B testing framework built-in",
                "Feature stores enable real-time updates",
            ],
            cons=[
                "Significant data volume needed for collaborative filtering",
                "Cold start is still challenging for brand-new items",
                "LLM re-ranking adds latency and cost",
                "Privacy concerns with user behavior tracking",
            ],
            cost_profile="medium",
            dependencies=[
                "Event streaming (Kafka/Kinesis)",
                "Feature store (Redis/Feast)",
                "LLM API for explanations",
                "A/B testing infrastructure",
            ],
        ),
    }

    def get(self, pattern_name: str) -> ArchitecturePattern:
        """Retrieve a pattern by name.

        Args:
            pattern_name: Key in the pattern library.

        Returns:
            The ArchitecturePattern.

        Raises:
            KeyError: If pattern doesn't exist.
        """
        if pattern_name not in self.PATTERNS:
            available = ", ".join(self.PATTERNS.keys())
            raise KeyError(
                f"Pattern '{pattern_name}' not found. Available: {available}"
            )
        return self.PATTERNS[pattern_name]

    def list_by_category(self, category: str) -> list[ArchitecturePattern]:
        """List all patterns in a category."""
        return [
            p for p in self.PATTERNS.values()
            if p.category == category
        ]

    def list_all(self) -> list[ArchitecturePattern]:
        """List all available patterns."""
        return list(self.PATTERNS.values())

    def search(self, keyword: str) -> list[ArchitecturePattern]:
        """Search patterns by keyword in name, description, or use cases."""
        kw = keyword.lower()
        results = []
        for p in self.PATTERNS.values():
            search_text = (
                p.name + " " + p.description + " " + " ".join(p.use_cases)
            ).lower()
            if kw in search_text:
                results.append(p)
        return results
