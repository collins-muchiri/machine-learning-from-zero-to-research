# Module 16 worked examples

The examples use a small synthetic vocabulary and corpus so the steps can be inspected. They illustrate representation and evaluation; they are not evidence that a language model understands or verifies information.

## Example 1: Token IDs and an unknown word

Let the vocabulary be {PAD:0, UNK:1, rain:2, water:3}. The sentence “rain fire” becomes:

\[
[\text{rain},\text{fire}]\longrightarrow[2,1].
\]

The token “fire” maps to UNK because it was not in the training vocabulary. The vocabulary is not expanded during inference, because the model's embedding table has a fixed row for each known token ID.

## Example 2: Padding and validity mask

Two token sequences are [4,5] and [6]. To create a rectangular batch of length three, append PAD=0:

\[
X=\begin{bmatrix}4&5&0\\6&0&0\end{bmatrix}.
\]

A validity mask can be:

\[
M=\begin{bmatrix}1&1&0\\1&0&0\end{bmatrix}.
\]

Here 1 means a real token and 0 means padding. Some APIs use the inverse convention or a Boolean mask with True meaning “ignore”; always check the function contract before using it.

## Example 3: Smoothed inverse document frequency

A corpus has \(n=4\) documents and a term occurs in \(df=1\) document. Under the module's smoothed convention:

\[
idf(t)=\ln\left(\frac{1+n}{1+df(t)}\right)+1
=\ln\left(\frac{5}{2}\right)+1
\approx1.916.
\]

A term in all four documents has \(idf=\ln(5/5)+1=1\). The rare term receives more weight because it distinguishes fewer documents in this corpus. This weight is corpus-dependent, not a universal measure of importance.

## Example 4: Cosine similarity

Let query vector be \(q=[1,0]\), and two normalised document vectors be \(d_1=[1,0]\) and \(d_2=[0,1]\). Cosine similarity is the dot product for unit-length vectors:

\[
q\cdot d_1=1,\qquad q\cdot d_2=0.
\]

The first document is ranked above the second under this representation. The score measures vector alignment, not truth or authority.

## Example 5: One recurrent state update

Let scalar input \(x_t=1\), previous hidden state \(h_{t-1}=0.5\), weights \(W_{xh}=2\), \(W_{hh}=1\), and bias \(b=0\). Then:

\[
a_t=2(1)+1(0.5)+0=2.5,
\qquad h_t=\tanh(2.5)\approx0.987.
\]

The hidden state is a learned summary carried to the next time step. The same weights are reused at each position.

## Example 6: LSTM cell update

Suppose forget gate \(f_t=0.6\), previous cell \(c_{t-1}=0.5\), input gate \(i_t=0.25\) and candidate \(\tilde c_t=0.8\). The simplified cell update is:

\[
c_t=f_tc_{t-1}+i_t\tilde c_t
=0.6(0.5)+0.25(0.8)
=0.30+0.20=0.50.
\]

The example isolates the retention and writing terms. A full LSTM also calculates an output gate and hidden state.

## Example 7: Attention-weighted mixture

A query gives weights 0.7 and 0.3 to value vectors [1,0] and [0,2]. The weighted sum is:

\[
0.7[1,0]+0.3[0,2]=[0.7,0.6].
\]

The weights sum to one because of the softmax normalisation. They express how this calculation combines values, not a complete causal explanation of the model's behaviour.

## Example 8: Causal mask

For a sequence of length three, an allowed-position mask is:

\[
M=\begin{bmatrix}1&0&0\\1&1&0\\1&1&1\end{bmatrix}.
\]

The first position can read only itself. The second can read positions one and two. The third can read all three. This prevents a next-token predictor from using future tokens when predicting an earlier one.

## Example 9: Perplexity from mean negative log-likelihood

If mean negative log-likelihood per token is \(\ln(4)\), perplexity is:

\[
\operatorname{PPL}=\exp(\ln4)=4.
\]

Perplexity is tied to the tokenizer, token units, corpus and evaluation protocol. It is not a direct measure of factuality, safety or usefulness.

## Example 10: Precision, recall and reciprocal rank

Suppose a query has five relevant documents and two are retrieved in the top three. Then:

\[
Recall@3=\frac{2}{5}=0.4.
\]

If the first relevant result appears at rank two, reciprocal rank is \(1/2=0.5\). Precision@3 requires the total number of retrieved documents in the top three that are relevant; if two of three are relevant, it is \(2/3\approx0.667\). Each metric answers a different ranking question.
