# Module 16 lessons, part 1: Sequence Models and NLP

## Lesson 01: Text normalisation and tokenisation

Text arrives as Unicode sequences, not as model-ready numbers. Normalisation can standardise case, whitespace, Unicode forms, punctuation and selected spelling variants. A tokenizer then maps a string to units such as words, subwords or bytes. These are distinct decisions: lowercasing may erase case-sensitive information, punctuation removal can change meaning, and whitespace tokenisation may fail for languages that do not separate words with spaces.

A simple word tokenizer is easy to inspect, but production tokenizers may use byte-pair encoding, WordPiece or unigram language models. Their vocabulary and segmentation rules must match the model checkpoint. In multilingual and low-resource settings, evaluate whether tokenisation fragments local names or domain terms into many rare pieces.

Example: “Flood alerts were NOT issued.” must retain negation. A naive stop-word remover that removes “not” can reverse meaning. Keep an auditable raw-text source and version the transformation pipeline.

## Lesson 02: Vocabulary, subwords and embeddings

A vocabulary maps token strings to integer IDs. Reserve explicit IDs for padding and unknown tokens, and fit the vocabulary on training text only. If validation or test documents contribute vocabulary counts, evaluation leaks information about the held-out corpus.

A one-hot representation for vocabulary size V has V entries and exactly one active position. It contains no similarity relation between words. An embedding instead maps token ID i to a learned or fixed vector e_i in R^d. Similar contexts can lead training algorithms to learn related directions, but distance is not a universal measure of synonymy and can encode social or domain biases.

Subword tokenisation limits the unknown-word problem by decomposing rare forms into familiar pieces. It can also create long token sequences and split key terms. Record tokenizer version and vocabulary hash so experiments are reproducible.

## Lesson 03: Sequence representation and recurrent neural networks

A sequence contains ordered tokens x_1,…,x_T. A recurrent neural network (RNN) reads one step at a time and reuses parameters. A simple tanh cell is:

\[
h_t=\tanh(W_{xh}x_t+W_{hh}h_{t-1}+b).
\]

The current hidden state depends on the current input and previous summary. Sharing W_xh, W_hh and b across time reduces parameter growth with sequence length. The model can represent order, unlike a bag-of-words count, but long-range information may become difficult to retain.

Backpropagation through time expands the recurrent computation across sequence positions. Repeated multiplication by Jacobian terms can make gradients shrink or grow, the vanishing/exploding gradient problem. Gradient clipping can bound update magnitude; gated architectures were developed to improve information flow.

## Lesson 04: Long short-term memory (LSTM) and gated recurrent units (GRU)

An LSTM maintains a cell state c_t as well as hidden state h_t. One common form is:

\[
f_t=\sigma(W_f[x_t,h_{t-1}]+b_f),\quad
i_t=\sigma(W_i[x_t,h_{t-1}]+b_i),
\]
\[
\tilde c_t=\tanh(W_c[x_t,h_{t-1}]+b_c),\quad
c_t=f_t\odot c_{t-1}+i_t\odot\tilde c_t.
\]

The forget gate controls retained cell content and the input gate controls candidate content written to the cell. The output gate controls what cell information becomes visible in h_t. GRUs combine gating into an update that interpolates between previous state and candidate state, generally with fewer gates and no separate cell state.

Framework gate ordering and equations differ in notation. Learn the invariant idea, then check the installed API before matching weights or equations to a specific implementation.

## Lesson 05: Language modelling and next-token prediction

A language model estimates the probability of a token sequence using the chain rule:

\[
P(x_1,\ldots,x_T)=\prod_{t=1}^{T}P(x_t\mid x_1,\ldots,x_{t-1}).
\]

Training commonly minimises negative log-likelihood, or average token cross-entropy. Perplexity is exp of the average negative log-likelihood. Lower perplexity means the model assigns higher probability to the observed sequence under the same tokenisation and evaluation corpus. It is not a direct measure of factuality, usefulness or safety.

Teacher forcing trains on the observed prefix. At inference, the model consumes its own previous outputs, so error can accumulate. Do not compare perplexity across tokenizers or datasets without accounting for different token units and evaluation protocols.

### Exit task
Explain why a language model can have lower perplexity yet still produce a false or harmful answer.
