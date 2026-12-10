# Module 16 case study: Searchable operational guidance library

## Scenario

An information-management team wants to find relevant passages in a library of synthetic situation updates and guidance documents. Analysts need to retrieve sources about rainfall impacts, transport disruption, health and shelter, then verify every passage before using it in a report. The system supports information discovery; it does not establish that an incident occurred or replace policy interpretation.

## Data and provenance

The starter corpus is synthetic. For an extension, use documents that are openly usable or explicitly approved for the intended processing environment. Keep document text separate from its metadata and access policy.

| Field | Type | Purpose |
|---|---|---|
| document_id | Text | Stable, non-sensitive identifier |
| title | Text | Human-readable document title |
| source | Text | Publisher or authorised source |
| published_at | Date/time | Original publication date |
| version | Text | Policy or document version |
| language | Text | Declared language or languages |
| passage_id | Text | Stable identifier for a retrievable passage |
| access_class | Category | Permission required to use the document |
| supersedes | Text/nullable | Identifier of a version replaced by this document |

Do not put names, phone numbers, household identifiers or case details in the public starter corpus. Keep source rights, retention rules and access permissions with the corpus manifest.

## Investigation questions

1. What information need does each query represent?
2. Which documents are authorised, current and in scope?
3. How will normalisation preserve negation, dates, acronyms and local terms?
4. Which documents are near-duplicates or versions of the same source?
5. Does TF-IDF retrieve useful exact-term matches?
6. Which paraphrases or multilingual queries are missed by lexical matching?
7. What do relevance judgements say about ranking quality?
8. How will analysts verify source authority, date and passage context?

## Baseline

Build a TF-IDF index from a training document collection. Keep title, source, date, version and passage ID beside each vector. Rank query-document pairs by cosine similarity. Evaluate using a set of queries with declared relevance judgements. Report Precision@k, Recall@k and reciprocal rank. Add a query set containing spelling variants, abbreviations, local terms and paraphrases.

## Improved retrieval

Compare lexical retrieval with a dense embedding model only after documenting the model checkpoint, training data, licence, embedding dimension, text truncation and hardware. Do not claim semantic search from TF-IDF alone. A hybrid system may combine lexical and dense rankings, followed by reranking, but every stage must be evaluated against a held-out relevance set.

## Failure review

Inspect missed synonyms, negation, stale documents, contradictory versions, language gaps, repeated templates and documents with missing dates. Use source filters for date, organisation and type. Distinguish exact-match retrieval from semantic relevance and factual correctness.

## Required deliverables

- A corpus manifest with document IDs, source, date, version, language and permission class.
- A query set and human relevance judgements.
- A TF-IDF baseline with reproducible ranking metrics.
- An optional dense or hybrid comparison with checkpoint provenance.
- A failure review covering paraphrase, negation, duplicates and stale sources.
- A screenshot or text export showing a result with its source passage and version metadata.
- A short analyst workflow describing verification, correction and escalation.

## Responsible use and operational safeguards

Show passages with source identifiers and version dates. Prevent unauthorised private-document indexing. Require analyst review for high-consequence outputs. Provide a correction and takedown process, and monitor retrieval coverage as terminology and source collections change. Stop or restrict use after a privacy incident, systematic source-version error or severe retrieval failure. Retrieval relevance is not factual verification.
