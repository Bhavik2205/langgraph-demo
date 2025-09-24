ai-paralegal/
│── README.md                 # Project overview
│── requirements.txt          # Python deps (langchain, langgraph, tavily, fastapi, etc.)
│── langgraph.json            # Studio graph definition for debugging
│── .env.example              # Example env vars (keys, DB config)
│── docker-compose.yml        # Local dev environment
│
├── src/
│   ├── api/                  # API layer (FastAPI app)
│   │   ├── main.py           # FastAPI entrypoint
│   │   ├── routes/           # API routes
│   │   │   ├── cases.py      # Case-related endpoints
│   │   │   ├── memory.py     # Memory CRUD endpoints
│   │   │   └── summarize.py  # Document summarization endpoints
│   │   └── deps.py           # Dependency injection (LLM, retrievers, memory)
│   │
│   ├── graphs/               # LangGraph definitions
│   │   ├── __init__.py
│   │   ├── paralegal_graph.py  # Python definition of the flow
│   │   ├── nodes/            # Node definitions
│   │   │   ├── analyze_doc.py
│   │   │   ├── tavily_search.py
│   │   │   ├── summarize.py
│   │   │   ├── memory_short.py
│   │   │   └── memory_long.py
│   │   └── edges.py          # Edge wiring logic (conditional routes)
│   │
│   ├── memory/               # Memory management layer
│   │   ├── short_term.py     # LangGraph conversation memory
│   │   ├── long_term.py      # Vector DB / LangMem integration
│   │   └── utils.py
│   │
│   ├── retrievers/           # External tool integrations
│   │   ├── tavily_retriever.py
│   │   ├── vectorstore.py    # Pinecone/Weaviate/Chroma adapter
│   │   └── pdf_ingestion.py  # PDF/Docx parser + chunker
│   │
│   ├── workers/              # Async background tasks
│   │   ├── ingestion.py      # Ingest & embed new documents
│   │   ├── summarization.py  # Heavy map-reduce summarization jobs
│   │   └── tasks.py          # Worker entrypoint (Celery/RQ/Arq)
│   │
│   ├── utils/                # Common helpers
│   │   ├── prompts.py        # Centralized prompt templates
│   │   ├── logger.py         # Structured logging
│   │   ├── settings.py       # Config (pydantic-based)
│   │   └── validators.py     # Input validation
│   │
│   └── pipelines/            # Higher-order pipelines
│       ├── document_summary.py  # end-to-end summarization pipeline
│       ├── case_analysis.py     # case-specific workflow
│       └── legal_brief.py       # draft legal briefs
│
├── tests/                    # Test suite
│   ├── unit/
│   │   ├── test_ingestion.py
│   │   ├── test_retrievers.py
│   │   └── test_memory.py
│   ├── integration/
│   │   ├── test_graph_flow.py
│   │   └── test_api_endpoints.py
│   └── e2e/
│       └── test_paralegal_full.py
│
├── infra/                    # Infra and deployment
│   ├── docker/
│   │   ├── Dockerfile.api
│   │   ├── Dockerfile.worker
│   │   └── Dockerfile.graph
│   ├── k8s/
│   │   ├── api-deployment.yaml
│   │   ├── worker-deployment.yaml
│   │   ├── graph-deployment.yaml
│   │   └── secrets.yaml
│   └── terraform/            # Optional infra-as-code for cloud
│
└── docs/
    ├── architecture.md       # High-level architecture
    ├── flow-diagram.png      # Graph overview
    ├── prompts.md            # Prompt design reference
    └── memory-strategy.md    # Short vs long term memory doc
