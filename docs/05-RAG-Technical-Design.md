# RAG Technical Design

The prototype uses a custom semantic retrieval pipeline with ChromaDB; it does not use LangChain or LangGraph and it is not hybrid BM25-plus-vector retrieval.

## Ingestion and chunking
Synthetic policy and SLA text files are split into overlapping word-based chunks. Each chunk is stored with document and section metadata.

## Embeddings and retrieval
ChromaDB's default embedding function creates embeddings. At query time, the complaint text is embedded and the nearest policy chunks are retrieved (top four in the documented configuration). A distance-derived relevance display is calculated from the vector distance; it is not an LLM confidence score.

## Grounding
Retrieved passages are provided to the classifier as context and displayed as evidence for the human reviewer. The classifier may use Gemini when configured, otherwise deterministic rules provide a fallback.

## Limitations
Synthetic policy content, default embeddings, semantic-only retrieval, no formal retrieval benchmark, and no policy freshness/version governance. Results require human review.
