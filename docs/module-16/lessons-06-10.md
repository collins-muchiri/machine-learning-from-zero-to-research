# Module 16 lessons, part 2: Sequence Models and NLP

## Lesson 06: Attention mechanisms

Attention allows a query representation to select and combine information from key-value pairs. Scaled dot-product attention is:

\[
\operatorname{Attention}(Q,K,V)=\operatorname{softmax}\left(\frac{QK^T}{\sqrt{d_k}}+M\right)V,
\]

where M may mask disallowed positions. QKᵀ measures pairwise compatibility. Scaling by √d_k controls score magnitude as key dimension changes. Softmax normalises weights across accessible keys. The output is a weighted mixture of value vectors.

In self-attention, Q, K and V are projections of the same input sequence. Cross-attention uses queries from one sequence and keys/values from another. A causal mask prevents a position from attending to future tokens during autoregressive language modelling. A padding mask prevents attention to artificial padding.

Example: if a query assigns weights 0.7 and 0.3 to two value vectors [1,0] and [0,2], the context vector is [0.7,0.6]. The weights sum to one and express relative attention for that query, not causal explanations.

## Lesson 07: Transformer architecture and position

A transformer layer combines multi-head attention and a position-wise feed-forward network, commonly with residual connections and normalisation. Multi-head attention projects representations into several subspaces so different heads can model different relationships. The resulting head outputs are concatenated and projected.

Self-attention without position information does not encode token order. Positional encodings add position-dependent vectors or biases. The original transformer uses sinusoidal signals at different frequencies; learned absolute, relative and rotary position methods are other choices.

A decoder-only language model uses causal attention. Encoder models commonly allow bidirectional context, which is useful for many classification and retrieval representations. An encoder-decoder model separates input understanding from autoregressive output generation. Choose architecture based on task and directionality.

## Lesson 08: Document classification and evaluation

Document classification predicts a label for a text unit such as a sentence, message or report. Establish a lexical baseline before a transformer. Use document-level splits and group by source, author, organisation or time when duplicates and correlations matter. Preprocessing and vocabulary fitting must occur on training data only.

Report confusion matrix, per-class precision and recall, macro-F1 and class support. Accuracy can conceal poor recall on rare but high-consequence categories. For multi-label tasks, evaluate each label independently and document threshold selection. Calibrated probabilities matter when model scores determine prioritisation or human-review queues.

A case in humanitarian response might classify synthetic situation updates into “water”, “health”, “shelter” or “transport”. The label is an information-management aid. It must not be interpreted as proof that an incident occurred or that a household is eligible for assistance.

## Lesson 09: Information retrieval and semantic search

Information retrieval ranks documents for a query. A bag-of-words model ignores order but provides a strong transparent baseline. TF-IDF gives higher weight to terms that distinguish documents:

\[
\operatorname{idf}(t)=\log\left(\frac{1+n}{1+df(t)}\right)+1,
\]

where n is corpus size and df(t) is the number of documents containing term t. Term frequency is multiplied by IDF, and document vectors are often L2-normalised. Cosine similarity is the dot product of normalised vectors.

Semantic search uses dense representations intended to capture meaning beyond exact term overlap. It may retrieve paraphrases, but it can also retrieve plausible-sounding irrelevant content. Evaluate with judged query-document pairs using Recall@k, Precision@k, mean reciprocal rank or nDCG. Separate index construction from query testing and keep near-duplicate sources in the same split.

A retrieval result must retain source title, date, version and passage location. Ranking score is not a truth score.

## Lesson 10: Responsible language systems

Language systems can expose confidential content, reproduce personal information, amplify harmful bias, invent citations or miss negation and context. Apply data minimisation, access controls, retention rules and approved processing locations. Do not use private case records, protected beneficiary data or confidential operational documents in public tools or starter notebooks.

Build human review into high-impact workflows. Preserve source passages for verification, make retrieval status and uncertainty visible, allow correction and escalation, and monitor changes in language, terminology and document coverage. Test performance across languages and dialects rather than assuming an English benchmark transfers.

For generation, label machine-produced text, verify factual claims against primary sources, prevent unreviewed automated advice, and maintain a stop-use pathway for privacy incidents, systematic harm or severe source-retrieval failures.

### Exit task
Design a document-search workflow in which every answer can be traced to a dated source passage and checked by an analyst.
