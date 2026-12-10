# Module 16 references and source map

These sources support sequence modelling, attention, language processing and retrieval. Consult current official documentation for version-specific APIs and tokenizer behaviour.

## Sequence and language-model foundations

1. Hochreiter, S. and Schmidhuber, J. (1997). Long short-term memory. *Neural Computation*, 9(8), 1735–1780.
2. Cho, K. et al. (2014). Learning phrase representations using RNN encoder-decoder for statistical machine translation. [arXiv:1406.1078](https://arxiv.org/abs/1406.1078).
3. Mikolov, T. et al. (2013). Efficient estimation of word representations in vector space. [arXiv:1301.3781](https://arxiv.org/abs/1301.3781).
4. Vaswani, A. et al. (2017). Attention Is All You Need. [arXiv:1706.03762](https://arxiv.org/abs/1706.03762).
5. Jurafsky, D. and Martin, J. H. *Speech and Language Processing*, draft edition. [Online book](https://web.stanford.edu/~jurafsky/slp3/).

## Retrieval and software documentation

6. scikit-learn, [TfidfVectorizer](https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html), for a maintained TF-IDF implementation and documented defaults.
7. scikit-learn, [cosine similarity](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.pairwise.cosine_similarity.html).
8. Hugging Face, [Tokenizers documentation](https://huggingface.co/docs/tokenizers/), for subword tokenisation and tokenizer configuration.
9. PyTorch, [MultiheadAttention](https://docs.pytorch.org/docs/stable/generated/torch.nn.MultiheadAttention.html), for framework attention semantics and mask conventions.
10. NumPy, [documentation](https://numpy.org/doc/stable/), for the array operations used in the core teaching implementation.

## Lesson-to-source map

| Lessons | Main sources |
|---|---|
| 1: text normalisation and tokenisation | Jurafsky & Martin; Hugging Face Tokenizers documentation |
| 2: vocabulary, subwords and embeddings | Mikolov et al.; Jurafsky & Martin; tokenizer documentation |
| 3: recurrent networks and backpropagation through time | Jurafsky & Martin; Hochreiter & Schmidhuber |
| 4: LSTM and GRU gates | Hochreiter & Schmidhuber; Cho et al. |
| 5: language modelling, likelihood and perplexity | Jurafsky & Martin |
| 6: attention and masking | Vaswani et al.; PyTorch MultiheadAttention documentation |
| 7: transformer blocks and position | Vaswani et al.; Jurafsky & Martin |
| 8: document classification and evaluation | scikit-learn documentation; course evaluation standards |
| 9: TF-IDF and ranked retrieval | scikit-learn TfidfVectorizer and cosine similarity documentation |
| 10: privacy, source traceability and responsible language systems | Course research governance and responsible-use standards |

## Optional framework pathway

The required package and course notebooks use NumPy and synthetic text. Optional transformer frameworks and pretrained checkpoints are not required for the module assessment or CI. Before using a pretrained tokenizer or model, record its identifier, version, tokenizer configuration, model licence, source-domain limitations and any processing or redistribution restrictions.

## Interpretation notes

The course TF-IDF implementation is a deliberately small teaching baseline. Its tokenisation, smoothing and weighting conventions are stated in source; do not assume bit-for-bit equivalence with another library's defaults. The RNN package demonstrates an inspectable forward pass rather than a trained language model. TF-IDF is lexical retrieval, not dense semantic search. All starter text is synthetic. Relevance scores and language-model likelihood do not establish factual correctness, safety or operational suitability.
