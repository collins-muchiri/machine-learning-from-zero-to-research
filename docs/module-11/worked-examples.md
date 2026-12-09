# Module 11 worked examples

These examples show the full reasoning, including substitutions and interpretation. Attempt each calculation before reading its solution.

## Example 1: Calculate a condition number

Let A be the diagonal matrix with entries 2 and 8:

\[
A=\begin{bmatrix}2&0\\0&8\end{bmatrix}.
\]

For a positive diagonal matrix, the spectral condition number is the largest diagonal value divided by the smallest:

\[
\kappa_2(A)=\frac{8}{2}=4.
\]

**Interpretation:** the largest singular value is four times the smallest. The problem has less scale disparity than a matrix with condition number 100. A condition number is always tied to the matrix and norm; do not compare condition numbers computed under different definitions without saying so.

## Example 2: Compare a batch and mini-batch gradient

Four observations have per-observation gradients 2, 4, 6 and 8.

The full-batch gradient is:

\[
g=\frac{2+4+6+8}{4}=5.
\]

A mini-batch containing the first two observations has:

\[
g_B=\frac{2+4}{2}=3.
\]

The mini-batch gradient is 3 for this sample. It differs from the full gradient 5 because it uses only two observations. Under uniform sampling, the mini-batch estimate is unbiased on average, but any particular mini-batch can differ.

## Example 3: Calculate a momentum update

Use the convention \(v_t=\beta v_{t-1}+g_t\) and \(w_t=w_{t-1}-\eta v_t\). Let v₀=0, w₀=1, β=0.5, η=0.1, and gradients g₁=4, g₂=2.

First update:

\[
v_1=0.5(0)+4=4,\qquad w_1=1-0.1(4)=0.6.
\]

Second update:

\[
v_2=0.5(4)+2=4,\qquad w_2=0.6-0.1(4)=0.2.
\]

**Interpretation:** the second update still has magnitude 0.4 because it includes half the previous velocity. A different momentum convention may scale the velocity differently, so always state the update equations.

## Example 4: Calculate an exponential learning-rate schedule

Let η₀=0.2, k=0.1 and t=5:

\[
\eta_5=0.2e^{-0.1(5)}
=0.2e^{-0.5}
\approx0.1213.
\]

The rate is about 0.1213 after five schedule steps. It is approximately 60.65% of its initial value. The unit of t must be stated: epochs and optimizer steps are not interchangeable.

## Example 5: Apply soft thresholding

The soft-thresholding rule is:

\[
S_\theta(z)=\operatorname{sign}(z)\max(|z|-\theta,0).
\]

Let the threshold θ=0.3.

- For z=0.8: S=1 times max(0.8-0.3,0)=0.5.
- For z=-0.8: S=-1 times max(0.8-0.3,0)=-0.5.
- For z=0.2: S=1 times max(0.2-0.3,0)=0.

Values whose magnitude is at most the threshold become zero. This is the mechanism behind sparsity in the L1 proximal update.

## Example 6: Derive and calculate a Newton step

Let J(w)=(w-4)². Then:

\[
J'(w)=2(w-4),\qquad J''(w)=2.
\]

Newton's method solves J''(w)p=-J'(w). Starting at w₀=0:

\[
2p=-2(0-4)=8,\qquad p=4.
\]

With a full step, w₁=0+4=4. The objective becomes J(4)=0. The exact one-step result occurs because the objective is a quadratic with constant non-zero curvature. Do not expect this behaviour for every objective.

## Example 7: Check feasibility

Suppose x₁+x₂≤10, x₁≥0 and x₂≥0.

- (4,5) is feasible: the total is 9 and both variables are non-negative.
- (6,5) is infeasible: the total is 11, which exceeds 10.
- (-1,3) is infeasible: the first variable is negative.

Feasibility must be checked separately from objective value. A low objective at an infeasible point is not an admissible solution.

## Example 8: Identify a dominated model

For minimisation, compare:

| Model | Error | Latency |
|---|---:|---:|
| A | 8.0 | 10 ms |
| B | 6.0 | 35 ms |
| C | 5.5 | 120 ms |
| D | 9.0 | 50 ms |

A dominates D because A has both lower error and lower latency. None of A, B or C dominates the others. They trade error against latency. If the maximum latency is 40 ms, C is infeasible and A and B remain candidates.

## Example 9: Formulate a hyperparameter search

Suppose the validation loss depends on learning rate η and L2 strength λ. Define:

\[
\Lambda=\{(\eta,\lambda):10^{-4}\leq\eta\leq10^{-1},
10^{-6}\leq\lambda\leq10^{-1}\}.
\]

A search evaluates candidate pairs and selects the one with the smallest cross-validated loss. The ranges and sampling distributions must be declared. In practice, learning rates and penalties are often sampled on logarithmic scales because orders of magnitude matter.

The final test set must not be used to choose η or λ. It is reserved for final evaluation after the search procedure is complete.
