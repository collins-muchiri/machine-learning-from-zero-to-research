# Module 16: Sequence Models and Natural Language Processing

> **Teaching status:** Complete teaching package proposed for review. The required core uses NumPy and deterministic synthetic text; framework-specific training is an optional extension.

## At a glance

| Item | Description |
|---|---|
| Stage | 3: Deep learning and modern model families |
| Prerequisites | Modules 01, 04, 06, 07 and 14 |
| Lessons | 10 |
| Practical notebooks | 3, numbered 46–48 |
| Core tools | Python, NumPy and scikit-learn-compatible concepts |
| Capstone | Build and evaluate a document retrieval system |

## Learning outcomes

Learners will clean and tokenise text; build vocabularies and embeddings; explain recurrent hidden-state updates and the LSTM/GRU gating idea; derive scaled dot-product attention; explain positional information and causal masking in transformers; inspect language-model likelihood and perplexity; and evaluate document classification, ranked retrieval and semantic search with leakage-safe splits and human relevance judgements.

The course begins with interpretable lexical baselines. A TF-IDF retriever is useful for learning ranking, term weighting and evaluation, but it is not a semantic embedding model. The module then connects token sequences to recurrence, attention and transformer architectures.

All starter corpus examples are invented for teaching and do not represent real people, incidents or communities.

## Lessons

1. Text normalisation and tokenisation
2. Vocabulary construction, subwords and embeddings
3. Sequence representation and recurrent neural networks
4. Long short-term memory and gated recurrent units
5. Language modelling and next-token prediction
6. Attention mechanisms
7. Transformer architecture and positional information
8. Document classification and evaluation
9. Information retrieval and semantic search
10. Responsible language systems, safety and deployment

## Practical notebooks

- [46: Text preprocessing and vectorisation](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/46_text_preprocessing_and_vectorisation.ipynb)
- [47: Recurrent networks and attention](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/47_recurrent_networks_and_attention.ipynb)
- [48: Document retrieval capstone](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/48_document_retrieval_capstone.ipynb)

## Learning resources

- [Lessons 01–05](lessons-01-05.md) and [Lessons 06–10](lessons-06-10.md)
- [Worked examples](worked-examples.md)
- [Exercises and full solutions](exercises-solutions.md)
- [Applied case study](case-study.md)
- [Assessment and rubric](assessment.md)
- [Portfolio capstone](project.md)
- [References and source map](references.md)

## Implementation boundary

The `src/module16` package contains a transparent tokenizer, vocabulary, padding masks, TF-IDF ranking, cosine similarity, scaled dot-product attention, sinusoidal positions, causal masks and an inspectable vanilla RNN forward pass. The RNN is an educational forward-pass implementation, not a trained production language model. The TF-IDF retriever is a lexical baseline, not dense semantic search.

