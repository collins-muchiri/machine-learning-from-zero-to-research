# Module 16: Sequence Models and Natural Language Processing

> **Teaching status:** Published. Instructional-standard review in progress.

## Module at a glance

| Item | Description |
|---|---|
| Curriculum stage | Stage 3: Deep learning and modern model families |
| Prerequisites | Modules 01, 04, 06–07 and 14; Python, probability, arrays and evaluation |
| Duration | Four weeks, approximately 40–48 hours |
| Lessons | 10 |
| Practical notebooks | 3, numbered 46–48 |
| Main tools | Python, NumPy and scikit-learn concepts; optional transformer libraries |
| Capstone | Build and evaluate a traceable document-retrieval system |

## Why this module matters

Language data are sequences, not unordered collections of words. A useful model must preserve enough information about token identity, order, context and source. Learners therefore need to understand text normalisation, tokenisation, vocabulary construction, embeddings, recurrent state, gated memory, attention, transformer architecture, language-model likelihood and retrieval evaluation.

This module starts with inspectable operations. Learners convert text to token IDs, create padding masks, calculate a recurrent update, combine value vectors with attention weights, rank documents with TF-IDF and evaluate retrieval against relevance judgements. These foundations make it easier to understand larger neural language systems without treating a framework call as an explanation.

All starter texts are **synthetic teaching examples**. They do not represent real people, incidents, beneficiary records or operational events.

## Learning outcomes

By the end of this module, learners should be able to:

1. Explain the difference between text normalisation, tokenisation and vocabulary construction.
2. Convert tokens to IDs and explain padding, unknown tokens and subword units.
3. Explain one-hot representations and embeddings, including their limitations.
4. Trace a recurrent neural network state update and explain parameter sharing across time.
5. Compare vanilla RNN, LSTM and GRU information-flow mechanisms.
6. Explain language-model sequence probability, negative log-likelihood and perplexity.
7. Calculate scaled dot-product attention and interpret causal and padding masks.
8. Describe transformer blocks, multi-head attention and positional information.
9. Build a document-classification baseline and interpret class-wise metrics.
10. Build a TF-IDF retrieval baseline and distinguish lexical from dense semantic search.
11. Evaluate ranked retrieval with relevance judgements and preserve source traceability.
12. Design responsible language workflows with privacy, review, correction and stop-use safeguards.

## Prerequisite readiness

You should be comfortable with Python strings, lists, dictionaries and functions, NumPy arrays, probability, logarithms, train/validation/test separation and basic classification metrics. Review Module 01 for Python, Module 04 for probability, Module 07 for evaluation and Module 14 for neural-network foundations.

## Learning pathway

1. Preserve meaning while normalising and tokenising text.
2. Build a training-only vocabulary and represent tokens as IDs.
3. Compare one-hot vectors and dense embeddings.
4. Trace a recurrent hidden state through an ordered sequence.
5. Understand the gates and state paths in LSTMs and GRUs.
6. Interpret next-token probabilities, negative log-likelihood and perplexity.
7. Calculate attention weights and apply masks.
8. Trace a transformer block and positional information.
9. Evaluate document classification and ranked retrieval.
10. Design source-traceable, private and human-reviewed language workflows.

## Visual overview

![A language-processing workflow from authorised source documents through text cleaning, tokenisation, sequence representation, model or retrieval, ranking and source-verified analyst review.](../assets/learning/module-16-language-workflow.svg)

**What to notice:** The workflow preserves the original source and document metadata. Tokenisation and modelling do not replace access control, relevance judgements or verification of the retrieved passage.

## Practical notebooks

| Notebook | Focus | Lessons |
|---|---|---|
| [46: Text preprocessing and vectorisation](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/46_text_preprocessing_and_vectorisation.ipynb) | Normalisation, token IDs, vocabulary, padding and TF-IDF | 1, 2, 8, 9 |
| [47: Recurrent networks and attention](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/47_recurrent_networks_and_attention.ipynb) | RNN state updates, attention mixtures, masks and positional information | 3–7 |
| [48: Document retrieval capstone](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/48_document_retrieval_capstone.ipynb) | Synthetic corpus, query ranking, relevance metrics and error inspection | 8–10 |

## Reusable Python package

The tested Python package in src/module16 provides a transparent tokenizer, vocabulary, padding masks, TF-IDF ranking, cosine similarity, scaled dot-product attention, sinusoidal position encodings, causal masks and an inspectable vanilla RNN forward pass. The RNN implementation demonstrates state computation; it is not a trained production language model. The TF-IDF retriever is a lexical baseline, not a dense semantic embedding model.

## Framework choice and data boundary

The required learning path uses the repository's existing NumPy and scikit-learn-compatible environment. Transformer frameworks and pretrained checkpoints are optional extensions. Record the tokenizer and checkpoint versions, model licence, input truncation, hardware, data split and source-data rights. Do not place confidential case records, protected beneficiary data or private operational documents in public notebooks, public repositories or unapproved tools.

## Assessment overview

| Component | Weight |
|---|---:|
| Text cleaning, tokenisation and vocabulary | 10% |
| Embeddings and sequence representation | 10% |
| RNN, LSTM and GRU reasoning | 15% |
| Attention, masks and transformers | 15% |
| Language-model likelihood and perplexity | 10% |
| Classification and retrieval evaluation | 20% |
| Reproducible portfolio capstone | 15% |
| Communication and responsible-use reflection | 5% |
| **Total** | **100%** |

Proposed pass mark: 70%. See the [assessment and marking rubric](assessment.md).

## Module resources

- [Lessons 01–05](lessons-01-05.md) and [Lessons 06–10](lessons-06-10.md)
- [Worked examples](worked-examples.md)
- [Exercises and worked solutions](exercises-solutions.md)
- [Applied case study](case-study.md)
- [Assessment and marking rubric](assessment.md)
- [Portfolio capstone](project.md)
- [References and lesson-to-source map](references.md)

## Completion criteria

Complete all ten lessons, attempt the exercises, execute notebooks 46–48 from clean kernels, calculate at least one recurrent update and attention mixture by hand, evaluate a retrieval result against human relevance judgements, and submit the capstone with source metadata, reproducible ranking metrics, a failure review and responsible-use safeguards.

## Continue through the course

[Previous: Module 15, Computer Vision](../module-15/index.md)

[Next: Module 17, Generative Modelling](../curriculum/deep-learning.md#module-17-generative-modelling)
