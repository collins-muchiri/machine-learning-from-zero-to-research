# Module 16 lessons, part 1: Sequence Models and NLP

## Lesson 01: Text normalisation and tokenisation

### Learning objectives
Explain Unicode text, normalisation and tokenisation; identify transformations that can change meaning.

### Start with the idea
A text model cannot read words directly. It first breaks a string into tokens and maps those tokens into numbers. The way this happens can preserve or destroy meaning.

Text arrives as Unicode sequences, not as model-ready numbers. Normalisation can standardise case, whitespace, Unicode forms, punctuation and selected spelling variants. A tokenizer then maps a string to units such as words, subwords or bytes. These are distinct decisions: lowercasing may erase case-sensitive information, punctuation removal can change meaning, and whitespace tokenisation may fail for languages that do not separate words with spaces.

A simple word tokenizer is easy to inspect, but production tokenizers may use byte-pair encoding, WordPiece or unigram language models. Their vocabulary and segmentation rules must match the model checkpoint. In multilingual and low-resource settings, evaluate whether tokenisation fragments local names or domain terms into many rare pieces.

Example: “Flood alerts were NOT issued.” must retain negation. A naive stop-word remover that removes “not” can reverse meaning. Keep an auditable raw-text source and version the transformation pipeline.

### Worked example
Consider `Flood alerts were NOT issued.` A lowercasing step changes `NOT` to `not` but preserves the negation. A careless stop-word removal step that deletes `not` changes the meaning to `Flood alerts were issued.` Therefore, a preprocessing rule must be checked against the task, not applied automatically.

### Guided activity
Take three short messages containing negation, dates and a local place name. Compare whitespace tokenisation with the course tokenizer and list what each method preserves or changes.

### Knowledge check
1. How is normalisation different from tokenisation? 2. Why can punctuation matter? 3. Why must the tokenizer match a pretrained checkpoint?

**Answer guidance:** Normalisation transforms text conventions; tokenisation divides text into units; punctuation can indicate negation, dates or sentence boundaries; checkpoint token IDs and embeddings are tied to its tokenizer and vocabulary.

### Apply and continue
Use Notebook 46 to record raw text, normalised text and tokens as separate representations. Keep the raw source for audit.

## Lesson 02: Vocabulary, subwords and embeddings

### Learning objectives
Build a vocabulary with reserved IDs; explain one-hot vectors, embeddings and subword segmentation; prevent vocabulary leakage.

### Start with the idea
A model operates on numeric IDs. A vocabulary is the dictionary that maps each permitted token to an integer, and an embedding is a learned or fixed vector looked up using that ID.

A vocabulary maps token strings to integer IDs. Reserve explicit IDs for padding and unknown tokens, and fit the vocabulary on training text only. If validation or test documents contribute vocabulary counts, evaluation leaks information about the held-out corpus.

A one-hot representation for vocabulary size V has V entries and exactly one active position. It contains no similarity relation between words. An embedding instead maps token ID i to a learned or fixed vector e_i in R^d. Similar contexts can lead training algorithms to learn related directions, but distance is not a universal measure of synonymy and can encode social or domain biases.

Subword tokenisation limits the unknown-word problem by decomposing rare forms into familiar pieces. It can also create long token sequences and split key terms. Record tokenizer version and vocabulary hash so experiments are reproducible.

### Worked example
Let the vocabulary be `{PAD:0, UNK:1, rain:2, water:3}`. The sentence `rain fire` becomes `[2,1]`. `fire` maps to UNK because it was not in the training vocabulary. It must not receive a new ID at test time, because that would change the model's input space.

### Guided activity
Create a vocabulary from two training documents only. Encode one training sentence and one validation sentence containing an unseen token. Confirm that PAD and UNK keep their reserved IDs.

### Knowledge check
1. Why reserve PAD and UNK? 2. What does a one-hot vector fail to express? 3. Why is embedding distance not automatically synonymy?

**Answer guidance:** PAD marks artificial sequence length and UNK handles unseen tokens; one-hot vectors encode identity but no learned relation; embeddings can reflect context, bias and training objectives rather than a universal semantic distance.

### Apply and continue
Record the vocabulary size, reserved IDs, tokenizer version and vocabulary hash in the experiment report.

## Lesson 03: Sequence representation and recurrent neural networks

### Learning objectives
Trace a recurrent update across time; explain parameter sharing, hidden state and the vanishing/exploding gradient problem.

### Start with the idea
A sequence is not just a bag of words: order matters. An RNN processes one item at a time and carries a hidden state that summarises information from earlier items.

A sequence contains ordered tokens x_1,…,x_T. A recurrent neural network (RNN) reads one step at a time and reuses parameters. A simple tanh cell is:

\[
h_t=\tanh(W_{xh}x_t+W_{hh}h_{t-1}+b).
\]

The current hidden state depends on the current input and previous summary. Sharing W_xh, W_hh and b across time reduces parameter growth with sequence length. The model can represent order, unlike a bag-of-words count, but long-range information may become difficult to retain.

Backpropagation through time expands the recurrent computation across sequence positions. Repeated multiplication by Jacobian terms can make gradients shrink or grow, the vanishing/exploding gradient problem. Gradient clipping can bound update magnitude; gated architectures were developed to improve information flow.

### Worked example
For scalar input x_t=1, previous state h_(t−1)=0.5, weights W_xh=2 and W_hh=1, and bias 0, the new state is tanh(2×1+1×0.5)=tanh(2.5)≈0.987. The same weights are reused at the next time step; only the input and previous state change.

### Guided activity
Trace three scalar time steps using the same weights and inputs 1, 0 and −1. Write down each previous state and new state, rounding to three decimal places.

### Knowledge check
1. What is carried from one step to the next? 2. Why are parameters shared across time? 3. What can repeated multiplication of derivatives do?

**Answer guidance:** The hidden state is carried forward; sharing permits variable-length sequences without a new parameter set at each time; repeated derivative products can shrink or grow, causing vanishing or exploding gradients.

### Apply and continue
In Notebook 47, inspect the hidden-state sequence and explain which earlier information remains available at the final step.

## Lesson 04: Long short-term memory (LSTM) and gated recurrent units (GRU)

### Learning objectives
Explain LSTM cell and hidden states; interpret forget, input and output gates; compare the GRU update idea.

### Start with the idea
A plain RNN may struggle to preserve information over many steps. Gated recurrent units use learned gates to control which information is retained, added or exposed.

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

### Worked example
Suppose an LSTM forget gate is 0.6, the previous cell state is 0.5, the input gate is 0.25 and the candidate cell value is 0.8. The new cell value is 0.6×0.5+0.25×0.8=0.30+0.20=0.50. The forget gate retains part of the old memory and the input gate writes part of the candidate.

### Guided activity
Draw an LSTM cell with input, previous hidden state, previous cell state, gates and new states. Explain in words what each gate can learn to control.

### Knowledge check
1. What extra state does an LSTM keep? 2. Which gate controls retained old cell content? 3. What is one structural difference in a GRU?

**Answer guidance:** An LSTM keeps a cell state in addition to hidden state; the forget gate controls retention; a GRU has no separate cell state and uses a more compact gating structure.

### Apply and continue
Compare the course RNN forward pass with an LSTM diagram. State which parts the current lightweight package does and does not implement.

## Lesson 05: Language modelling and next-token prediction

### Learning objectives
Derive the sequence probability chain rule; explain negative log-likelihood and perplexity; identify limits of perplexity.

### Start with the idea
A language model predicts the next token from the tokens already seen. A long sequence probability is built by multiplying these conditional next-token probabilities.

A language model estimates the probability of a token sequence using the chain rule:

\[
P(x_1,\ldots,x_T)=\prod_{t=1}^{T}P(x_t\mid x_1,\ldots,x_{t-1}).
\]

Training commonly minimises negative log-likelihood, or average token cross-entropy. Perplexity is exp of the average negative log-likelihood. Lower perplexity means the model assigns higher probability to the observed sequence under the same tokenisation and evaluation corpus. It is not a direct measure of factuality, usefulness or safety.

Teacher forcing trains on the observed prefix. At inference, the model consumes its own previous outputs, so error can accumulate. Do not compare perplexity across tokenizers or datasets without accounting for different token units and evaluation protocols.

### Exit task
Explain why a language model can have lower perplexity yet still produce a false or harmful answer.

### Worked example
If a model assigns probability 0.5 to the first token and 0.25 to the second token given the first, the two-token sequence probability is 0.5×0.25=0.125. If the average negative log-likelihood per token is ln(4), perplexity is exp(ln 4)=4. This value is meaningful only under the same tokenizer and evaluation setup.

### Guided activity
For a three-token sequence with conditional probabilities 0.5, 0.5 and 0.25, calculate the sequence probability and average negative log-likelihood. Explain why the product can become very small for long sequences.

### Knowledge check
1. What is perplexity the exponential of? 2. Why should it not be compared blindly across tokenizers? 3. Does low perplexity prove factuality?

**Answer guidance:** Perplexity is the exponential of average token negative log-likelihood; different tokenizers create different prediction units; low perplexity measures sequence prediction fit, not truth, usefulness or safety.

### Apply and continue
Use Notebook 47 to inspect next-token probabilities and label the generated sequence as a model prediction, not verified information.
