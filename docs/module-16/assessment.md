# Module 16 assessment and marking rubric

## Assessment structure

Total: **100 points**. Proposed pass mark: 70%. Correct code without a leakage-safe corpus split, meaningful relevance judgements and traceable sources is incomplete.

| Component | Points |
|---|---:|
| Knowledge and mathematical reasoning | 25 |
| Practical implementation and evaluation | 40 |
| Reproducible portfolio capstone | 30 |
| Communication and reflection | 5 |
| **Total** | **100** |

## Knowledge assessment: 25 points

- **22–25:** Correctly explains tokenisation, vocabularies, embeddings, recurrent state, gates, attention, likelihood and retrieval metrics.
- **18–21:** Strong understanding with minor omissions in equations, masks or evaluation conventions.
- **13–17:** Partial understanding; tokenisation, sequence modelling or ranking concepts remain unclear.
- **0–12:** Important concepts such as PAD/UNK, perplexity, causal masking, source leakage or retrieval relevance are confused.

Use the ten lesson knowledge checks as formative preparation. The examination should include token-ID conversion, one recurrent-state calculation, an attention mixture, a likelihood/perplexity question and interpretation of a ranked retrieval result.

## Practical implementation: 40 points

| Criterion | Points | Proficient evidence |
|---|---:|---|
| Text and vocabulary preparation | 7 | Meaning-preserving normalisation, reserved IDs and training-only vocabulary |
| Sequence and attention operations | 8 | Correct state update, masks and attention calculation |
| Lexical retrieval baseline | 8 | Correct TF-IDF/cosine ranking and stable document identifiers |
| Retrieval evaluation | 8 | Human relevance judgements, Precision@k/Recall@k and MRR or nDCG |
| Tests and reproducibility | 5 | Deterministic implementation, edge-case tests and recorded versions |
| Safety and source controls | 4 | Access, privacy, source metadata and human-verification controls |
| **Total** | **40** | |

## Capstone: 30 points

| Criterion | Points | Proficient evidence |
|---|---:|---|
| Information need and baseline | 5 | Users, task, corpus and lexical baseline clearly defined |
| Data governance and split | 5 | Rights, privacy, versioning, duplicates and held-out evaluation documented |
| Ranking and evaluation | 8 | Relevance judgements and appropriate ranking metrics |
| Failure analysis | 5 | Negation, paraphrase, stale-source and language failures inspected |
| Reproducibility | 4 | Environment, tokenizer, vocabulary and corpus manifest recorded |
| Responsible use | 3 | Human review, correction, access control and stop-use pathway |
| **Total** | **30** | |

## Communication and reflection: 5 points

- **5:** Clear report, traceable examples and accurate limitations.
- **3–4:** Understandable report with minor omissions.
- **1–2:** Results or source lineage are difficult to interpret.
- **0:** No meaningful interpretation or reporting.

## Non-compensable errors

A proficient rating is not possible if test text is used to fit the vocabulary; duplicate or near-duplicate documents cross evaluation partitions; a TF-IDF score is described as a truth or semantic-understanding score; retrieved content is shown without source identity and version; protected case data are placed in public notebooks or tools; or generation/retrieval output is used for high-impact action without human verification.

## Feedback guidance

Identify whether the learner's main gap is text preparation, sequence reasoning, attention, ranking evaluation, source governance or responsible use. Ask for a concrete diagnostic such as a token trace, mask matrix, hidden-state calculation, relevance table or stale-source failure review. Do not recommend a larger language model before checking the corpus, tokenizer and relevance judgements.
