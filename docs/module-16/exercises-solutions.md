# Module 16 exercises and full solutions

## Foundation exercises

1. Tokenise “Flood alerts are NOT confirmed.” Explain why negation matters. **Solution:** Retain “not”; removing it reverses the statement.
2. A training corpus has n=9 documents and a term appears in df=2. Calculate smoothed IDF. **Solution:** ln((1+9)/(1+2))+1=ln(10/3)+1≈2.204.
3. Why must vocabulary fitting exclude the test corpus? **Solution:** The test data would influence the representation and leak corpus information into model development.
4. Pad [4,5] and [6] to length three. **Solution:** [[4,5,0],[6,0,0]], mask [[1,1,0],[1,0,0]].
## Applied exercises

5. For previous state 0.5, input 1, weights W_xh=2 and W_hh=1, zero bias, calculate the RNN state. **Solution:** tanh(2+0.5)=tanh(2.5)≈0.987.
6. A GRU update gate z=0.8 combines previous state 0.5 and candidate 1.0 using h=(1−z)h_prev+z h_candidate. **Solution:** 0.2(0.5)+0.8(1)=0.9. Check the gate convention used by the chosen framework.
7. Attention weights 0.25 and 0.75 mix values [2,0] and [0,4]. **Solution:** [0.5,3].
8. Give the causal mask for length 4. **Solution:** Lower-triangular ones: row 1 allows position 1; row 2 positions 1–2; row 3 positions 1–3; row 4 positions 1–4.
## Critical reasoning exercises

9. Mean token NLL is ln(5). Calculate perplexity. **Solution:** exp(ln 5)=5.
10. Only 2 of 5 relevant documents are retrieved in top 3. **Solution:** Recall@3=2/5=0.4.
11. A retriever ranks an old policy above a new one. Name safeguards. **Solution:** Store dates and versions, filter superseded sources, display source context and require analyst verification.
12. Why can a high-recall retriever still be unsafe? **Solution:** It may return stale, contradictory, private or misleading text; retrieval is not truth validation. Add source controls, human review, privacy protection and correction paths.

## Practical challenge

Using a small synthetic or permitted document collection, build a TF-IDF baseline, define a held-out query set with relevance judgements, calculate Precision@k and Recall@k, inspect one paraphrase or stale-source failure, and show how the result remains traceable to its source passage.
