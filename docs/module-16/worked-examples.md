# Module 16 worked examples

## 1. Token IDs
Let vocabulary be {PAD:0, UNK:1, rain:2, water:3}. The text “rain, fire” becomes [2,1]. Unknown words map to UNK, not a new ID at inference.

## 2. Padding and mask
Sequences [4,5] and [6] padded to length three become [[4,5,0],[6,0,0]]. The validity mask is [[1,1,0],[1,0,0]]. Mask values must agree with the attention convention.

## 3. TF-IDF
For n=4 documents and df(term)=1, idf=ln((1+4)/(1+1))+1=ln(2.5)+1≈1.916. A term appearing in all four documents receives ln(5/5)+1=1.

## 4. Cosine similarity
For query [1,0] and documents [[1,0],[0,1]], cosine scores are [1,0]. L2 normalisation makes the dot product equal cosine similarity.

## 5. RNN update
For scalar x_t=1, h_(t−1)=0.5, W_xh=2, W_hh=1 and b=0, pre-activation is 2.5 and h_t=tanh(2.5)≈0.987.

## 6. LSTM update
If forget gate=0.6, prior cell=0.5, input gate=0.25 and candidate=0.8, new cell=0.6(0.5)+0.25(0.8)=0.5.

## 7. Attention mixture
Weights [0.7,0.3] over values [1,0] and [0,2] produce [0.7,0.6].

## 8. Causal mask
For length 3, the allowed-attention matrix is [[1,0,0],[1,1,0],[1,1,1]]. A query cannot read a future position.

## 9. Perplexity
If mean negative log-likelihood per token is ln(4), perplexity is exp(ln 4)=4. It is conditional on tokenisation and evaluation corpus.

## 10. Ranking metrics
If the first relevant document appears at rank 2, reciprocal rank is 1/2=0.5. Recall@3 equals relevant retrieved in top three divided by all relevant documents.
