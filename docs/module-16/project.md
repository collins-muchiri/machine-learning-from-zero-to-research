# Module 16 portfolio capstone: Traceable document retrieval

Build a reproducible search system for a small collection of openly usable or synthetic documents. It must retrieve relevant passages, preserve source metadata and expose limitations to the analyst.

## Required stages

1. Define users, information need, document types and consequences of missed or stale results.
2. Audit data rights, privacy, dates, versions, languages and duplicates.
3. Split queries and documents into development and held-out evaluation sets. Group near-duplicate source documents together.
4. Build a lexical TF-IDF baseline and stable document identifiers.
5. Optionally compare a licensed dense embedding model or hybrid retrieval system.
6. Create human relevance judgements and report Precision@k, Recall@k, MRR and/or nDCG.
7. Inspect paraphrase, negation, abbreviation, language and stale-version failures.
8. Display dated source passages and their identifiers with every result.
9. Implement access control, correction, retention and human-review safeguards.
10. Publish a reproducible report that distinguishes relevance, factual correctness and operational suitability.

## Deliverables
Executable notebook or scripts, pinned environment, synthetic or permitted corpus manifest, query set and relevance judgements, baseline comparison, ranking-metric report, reviewed error cases, source metadata schema, and a 1,500–2,000-word technical report.

## Acceptance criteria
The project must preserve traceability to source passages, prevent split leakage, report ranking metrics, document rights and privacy, and state that retrieval is not evidence verification.
