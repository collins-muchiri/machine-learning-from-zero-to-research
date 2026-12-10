# Module 16 capstone: Traceable document retrieval

## Project brief

Build a reproducible search system for a small collection of openly usable or synthetic documents. It must retrieve relevant passages, preserve source metadata and expose limitations to the analyst. The project demonstrates retrieval and evaluation; it does not certify factual correctness.

## Required stages

### 1. Information need and baseline
Define the users, information need, document types, query types and consequences of missed or stale results. Establish a transparent lexical baseline.

### 2. Data rights and corpus preparation
Audit source rights, privacy, dates, versions, languages and duplicates. Preserve stable document and passage identifiers. Keep the authorised raw text and processed representation distinguishable.

### 3. Split design
Separate development and held-out documents and queries. Group near-duplicate sources and versions so they do not leak across partitions. Fit vocabulary and IDF statistics on development documents only.

### 4. Retrieval implementation
Build a TF-IDF baseline with stable document IDs. Optionally compare a licensed dense embedding model or hybrid retriever. Record tokenizer, checkpoint, truncation and index settings.

### 5. Relevance evaluation
Create human relevance judgements. Report Precision@k, Recall@k, mean reciprocal rank and/or nDCG. State the relevance scale, assessor process and treatment of unjudged documents.

### 6. Failure and source review
Inspect paraphrase, negation, abbreviation, language, duplicate and stale-version failures. Verify that each displayed result retains title, source, date, version and passage location.

### 7. Responsible use and reproducibility
Implement access control, correction, retention and human-review safeguards. Record environment, corpus manifest, split, tokenizer, model settings and clean reproduction commands.

## Deliverables

Executable notebook or scripts, pinned environment, synthetic or permitted corpus manifest, query set and relevance judgements, baseline comparison, ranking-metric report, reviewed error cases, source metadata schema, and a 1,500–2,000-word technical report.

## Acceptance criteria

- [ ] User, task and information need are defined.
- [ ] Corpus rights, access, privacy, dates and versions are documented.
- [ ] Near-duplicate documents and queries are kept out of the held-out split.
- [ ] Vocabulary and IDF are fitted on development data only.
- [ ] The lexical baseline is reproducible.
- [ ] Ranking metrics use declared human relevance judgements.
- [ ] Results preserve source and passage traceability.
- [ ] Stale, contradictory, multilingual and paraphrase failures are reviewed.
- [ ] Human verification, correction and stop-use controls are specified.
- [ ] The report distinguishes relevance, factual correctness and operational suitability.

## Suggested submission

~~~text
document-retrieval-capstone/
├── README.md
├── data/
│   └── corpus-manifest.md
├── queries/
│   └── relevance-judgements.csv
├── notebooks/
├── src/
├── tests/
└── reports/
    ├── retrieval-evaluation.md
    ├── failure-analysis.md
    └── responsible-use.md
~~~
