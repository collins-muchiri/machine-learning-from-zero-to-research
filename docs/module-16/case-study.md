# Module 16 case study: Searchable operational guidance library

## Scenario
An information-management team wants to find relevant passages in a library of synthetic situation updates and guidance documents. Analysts need to retrieve sources about rainfall impacts, transport disruption, health and shelter, then verify every passage before using it in a report.

## Baseline
Build a TF-IDF index from a training document collection. Keep title, source, date, version and passage ID beside each vector. Rank query-document pairs by cosine similarity. Evaluate using a set of queries with declared relevance judgements. Report Precision@k, Recall@k and reciprocal rank. Add a query set containing spelling variants, abbreviations, local terms and paraphrases.

## Improved retrieval
Compare lexical retrieval with a dense embedding model only after documenting the model checkpoint, training data, licence, embedding dimension, text truncation and hardware. Do not claim semantic search from TF-IDF alone. A hybrid system may combine lexical and dense rankings, followed by reranking, but every stage must be evaluated against a held-out relevance set.

## Failure review
Inspect missed synonyms, negation, stale documents, contradictory versions, language gaps, repeated templates and documents with missing dates. Use source filters for date, organisation and type. Distinguish exact-match retrieval from semantic relevance and factual correctness.

## Operational safeguards
Show passages with source identifiers and version dates. Prevent unauthorised private-document indexing. Require analyst review for high-consequence outputs. Provide a correction and takedown process, and monitor retrieval coverage as terminology and source collections change.
