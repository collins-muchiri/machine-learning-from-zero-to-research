# Module 16 assessment and marking rubric

| Component | Weight |
|---|---:|
| Text cleaning, tokenisation and vocabulary | 10% |
| Embeddings and sequence representation | 10% |
| RNN, LSTM and GRU derivations | 15% |
| Attention, masking and transformer reasoning | 20% |
| Language-model likelihood and perplexity | 10% |
| Classification and retrieval evaluation | 15% |
| Reproducible retrieval capstone | 15% |
| Responsible-use reflection | 5% |
| **Total** | **100%** |

Proposed pass mark: 70%.

Strong work distinguishes tokenisation from normalisation, fits vocabulary on training text only, explains padding masks, derives recurrent and attention equations, distinguishes lexical from semantic retrieval, reports ranking metrics with relevance labels, identifies source freshness and verifies privacy and safety controls.

## Knowledge checks

1. Why can removing “not” reverse a document label?
2. Why should PAD and UNK use reserved token IDs?
3. What does an embedding add beyond one-hot encoding?
4. Why can gradients vanish in a vanilla RNN?
5. How does the LSTM cell state differ from the hidden state?
6. Why is the attention score divided by √d_k?
7. What information does a causal mask prevent?
8. Why does a transformer need position information?
9. Why can TF-IDF fail on paraphrases?
10. Why is a retrieval score not a truth score?

## Practical examination
Build a vocabulary and padding mask, calculate one RNN update and attention mixture, compute TF-IDF ranking for a small corpus, and evaluate the output using a supplied relevance set. Explain a retrieval failure and propose a source-verification safeguard.
