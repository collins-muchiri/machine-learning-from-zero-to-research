# Module 16 lessons, part 2: Sequence Models and NLP

## Lesson 06: Attention mechanisms

### Learning objectives
Explain queries, keys and values; calculate an attention-weighted sum; distinguish self-attention, cross-attention, causal masks and padding masks.

### Start with the idea
Attention lets each position combine information from other permitted positions. It first calculates which positions are relevant to a query, then uses those weights to mix value vectors.

Attention allows a query representation to select and combine information from key-value pairs. Scaled dot-product attention is:

\[
\operatorname{Attention}(Q,K,V)=\operatorname{softmax}\left(\frac{QK^T}{\sqrt{d_k}}+M\right)V,
\]

where M may mask disallowed positions. QKᵀ measures pairwise compatibility. Scaling by √d_k controls score magnitude as key dimension changes. Softmax normalises weights across accessible keys. The output is a weighted mixture of value vectors.

In self-attention, Q, K and V are projections of the same input sequence. Cross-attention uses queries from one sequence and keys/values from another. A causal mask prevents a position from attending to future tokens during autoregressive language modelling. A padding mask prevents attention to artificial padding.

Example: if a query assigns weights 0.7 and 0.3 to two value vectors [1,0] and [0,2], the context vector is [0.7,0.6]. The weights sum to one and express relative attention for that query, not causal explanations.

### Worked example
A query assigns weights 0.7 and 0.3 to value vectors [1,0] and [0,2]. The context is 0.7[1,0]+0.3[0,2]=[0.7,0.6]. The weights sum to one. They describe the model's weighting for this computation; they are not proof of a human-like explanation.

### Guided activity
Calculate an attention mixture for weights [0.2,0.5,0.3] and values [1,0], [0,2], [2,2]. Then explain how a causal mask changes the allowed keys for the second token.

### Knowledge check
1. What do Q, K and V represent? 2. Why divide scores by √d_k? 3. What does a padding mask prevent?

**Answer guidance:** Queries ask, keys are compared for compatibility and values are combined; scaling controls score magnitude as dimensionality changes; padding masks prevent attention to artificial padding positions.

### Apply and continue
In Notebook 47, compare an unmasked attention matrix with a causal mask and describe which future positions are removed.

## Lesson 07: Transformer architecture and position

### Learning objectives
Describe transformer blocks, multi-head attention and positional encodings; distinguish encoder, decoder-only and encoder-decoder architectures.

### Start with the idea
A transformer is built from attention and feed-forward transformations with residual connections and normalisation. It processes token representations in parallel within each layer, while masks control which positions may interact.

A transformer layer combines multi-head attention and a position-wise feed-forward network, commonly with residual connections and normalisation. Multi-head attention projects representations into several subspaces so different heads can model different relationships. The resulting head outputs are concatenated and projected.

Self-attention without position information does not encode token order. Positional encodings add position-dependent vectors or biases. The original transformer uses sinusoidal signals at different frequencies; learned absolute, relative and rotary position methods are other choices.

A decoder-only language model uses causal attention. Encoder models commonly allow bidirectional context, which is useful for many classification and retrieval representations. An encoder-decoder model separates input understanding from autoregressive output generation. Choose architecture based on task and directionality.

### Worked example
For a sequence of 4 tokens and 2 attention heads, each head forms a 4×4 score matrix: 16 scores per head, or 32 score entries across both heads for one layer and one example. This is only the score matrix count; projections, feed-forward layers and intermediate activations add more computation.

### Guided activity
Draw a transformer encoder block with input embeddings, positional information, multi-head attention, residual/normalisation, feed-forward network and output. Add a causal mask to show what changes in a decoder-only block.

### Knowledge check
1. Why add positional information? 2. What does multi-head attention allow? 3. Which architecture normally uses causal attention for next-token generation?

**Answer guidance:** Position information makes order available; heads can represent different learned relationships; decoder-only autoregressive models use causal attention.

### Apply and continue
Compare the same short sentence with two different word orders. Explain why a bag-of-words model may treat them similarly while a position-aware transformer can distinguish them.

## Lesson 08: Document classification and evaluation

### Learning objectives
Design a document-classification baseline; interpret class-wise metrics; prevent source and temporal leakage.

### Start with the idea
Document classification assigns labels to a text unit such as a report, message or paragraph. A reliable evaluation asks whether the model works on genuinely new documents, not duplicated copies or text from the same source template.

Document classification predicts a label for a text unit such as a sentence, message or report. Establish a lexical baseline before a transformer. Use document-level splits and group by source, author, organisation or time when duplicates and correlations matter. Preprocessing and vocabulary fitting must occur on training data only.

Report confusion matrix, per-class precision and recall, macro-F1 and class support. Accuracy can conceal poor recall on rare but high-consequence categories. For multi-label tasks, evaluate each label independently and document threshold selection. Calibrated probabilities matter when model scores determine prioritisation or human-review queues.

A case in humanitarian response might classify synthetic situation updates into “water”, “health”, “shelter” or “transport”. The label is an information-management aid. It must not be interpreted as proof that an incident occurred or that a household is eligible for assistance.

### Worked example
A classifier processes 100 held-out messages. For the rare `health` class, it correctly identifies 4 of 10 health messages and falsely labels 3 other messages as health. Recall is 4/(4+6)=0.40; precision is 4/(4+3)≈0.571. Overall accuracy could still be high if most messages belong to a common class.

### Guided activity
Create a confusion matrix for three labels and calculate precision and recall for the least frequent class. Propose a source-grouped split if reports from one organisation share templates.

### Knowledge check
1. Why establish a lexical baseline first? 2. Why group by author or source? 3. What does macro-F1 reveal that accuracy can hide?

**Answer guidance:** A lexical baseline is interpretable and inexpensive; grouping reduces source/template leakage; macro-F1 gives each class equal influence and exposes weak minority-class performance.

### Apply and continue
Use the synthetic humanitarian-update labels as an information-management aid only. Do not convert a text label into proof of an incident or eligibility.

## Lesson 09: Information retrieval and semantic search

### Learning objectives
Calculate smoothed inverse document frequency and cosine similarity; distinguish TF-IDF retrieval from dense semantic search; interpret ranking metrics.

### Start with the idea
Information retrieval ranks candidate documents for a query. A lexical system starts with word overlap, while a dense semantic system compares learned representations intended to capture broader meaning.

Information retrieval ranks documents for a query. A bag-of-words model ignores order but provides a strong transparent baseline. TF-IDF gives higher weight to terms that distinguish documents:

\[
\operatorname{idf}(t)=\log\left(\frac{1+n}{1+df(t)}\right)+1,
\]

where n is corpus size and df(t) is the number of documents containing term t. Term frequency is multiplied by IDF, and document vectors are often L2-normalised. Cosine similarity is the dot product of normalised vectors.

Semantic search uses dense representations intended to capture meaning beyond exact term overlap. It may retrieve paraphrases, but it can also retrieve plausible-sounding irrelevant content. Evaluate with judged query-document pairs using Recall@k, Precision@k, mean reciprocal rank or nDCG. Separate index construction from query testing and keep near-duplicate sources in the same split.

A retrieval result must retain source title, date, version and passage location. Ranking score is not a truth score.

### Worked example
With n=4 documents and a term in df=1 document, smoothed IDF is ln((1+4)/(1+1))+1=ln(2.5)+1≈1.916. A term found in all four documents has IDF ln(5/5)+1=1. The rarer term receives more weight because it is more discriminative in this corpus.

### Guided activity
Create three short synthetic documents and two queries. Rank them with TF-IDF, then identify a paraphrase that lexical matching may miss. Calculate Recall@2 and reciprocal rank from a small relevance table.

### Knowledge check
1. Why is IDF higher for rarer terms? 2. Can TF-IDF understand a paraphrase with no shared terms? 3. What does reciprocal rank measure?

**Answer guidance:** Rarer terms distinguish fewer documents; standard TF-IDF relies on lexical overlap and may miss paraphrases; reciprocal rank is the inverse of the rank of the first relevant result.

### Apply and continue
Record title, date, version and passage ID with every retrieved result. A similarity score ranks text; it does not verify the claim.

## Lesson 10: Responsible language systems

### Learning objectives
Identify privacy, bias, source-freshness and multilingual risks; design human review, correction and stop-use controls for language systems.

### Start with the idea
Language systems can make fluent errors. A safe workflow treats model output as a draft or retrieval aid that must be checked against authorised, current evidence.

Language systems can expose confidential content, reproduce personal information, amplify harmful bias, invent citations or miss negation and context. Apply data minimisation, access controls, retention rules and approved processing locations. Do not use private case records, protected beneficiary data or confidential operational documents in public tools or starter notebooks.

Build human review into high-impact workflows. Preserve source passages for verification, make retrieval status and uncertainty visible, allow correction and escalation, and monitor changes in language, terminology and document coverage. Test performance across languages and dialects rather than assuming an English benchmark transfers.

For generation, label machine-produced text, verify factual claims against primary sources, prevent unreviewed automated advice, and maintain a stop-use pathway for privacy incidents, systematic harm or severe source-retrieval failures.

### Exit task
Design a document-search workflow in which every answer can be traced to a dated source passage and checked by an analyst.

### Worked example
A retriever returns an older policy passage above a newer one. The higher score reflects term similarity, not policy authority. A safe interface shows publication date and version, filters superseded material when appropriate, and asks an analyst to verify the current source before action.

### Guided activity
Design a review checklist for a searchable operational guidance library. Include access permissions, retention, multilingual coverage, source date, version, correction route, analyst approval and stop-use triggers.

### Knowledge check
1. Why is a ranking score not a truth score? 2. Why test across languages and dialects? 3. Name two stop-use conditions.

**Answer guidance:** Similarity estimates relevance under a representation, not factual correctness; language variation affects tokenisation and coverage; privacy breach, stale sources, severe retrieval failures or systematic subgroup harm should trigger suspension and review.

### Apply and continue
Complete the Module 16 capstone's source-traceability and risk register. Never place confidential beneficiary or case records in public notebooks or tools.
