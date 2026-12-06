# Enterprise Knowledge Retrieval Assistant

![Project illustration](assets/project-illustration.jpg)

## Problem and solution
Retrieves relevant passages from synthetic policies using token-vector cosine similarity and returns an extractive answer with a source citation. Unmatched queries are routed for review.

```mermaid
flowchart LR
 A[Input] --> B[Validation]
 B --> C[Decision logic]
 C --> D[Result]
```

## Quick start
Python 3.11+; no third-party dependencies.

```bash
python knowledge_retrieval.py "How do I reset my password?"
python -m unittest discover -s tests
```

## Limitations and next steps
This is a retrieval baseline, not a production RAG system. Neural embeddings, LLM generation, vector database and benchmark evaluation remain future additions.
