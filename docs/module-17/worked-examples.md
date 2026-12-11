# Module 17 worked examples

Every example below shows the calculation or reasoning path. Values are deliberately small so that the steps can be checked by hand.

## Complete worked walkthroughs

### Example 1: Joint likelihood

Two observations receive probabilities 0.8 and 0.5 under an independence assumption.

1. Multiply the probabilities: 0.8×0.5=0.4.
2. Take the logarithm: ln(0.4)≈−0.916.
3. Negate it to obtain total NLL: 0.916.

The independence assumption matters. If observations are dependent, use the correct conditional factorisation.

### Example 2: Autoregressive factorisation

For tokens A, B and C, suppose p(A)=0.5, p(B|A)=0.4 and p(C|A,B)=0.25.

1. Apply the chain rule: p(A,B,C)=p(A)p(B|A)p(C|A,B).
2. Substitute: 0.5×0.4×0.25.
3. Multiply: 0.05.

The result is the probability of the full ordered sequence, not the conditional probability of C by itself.

### Example 3: Diagonal-Gaussian KL divergence

For one latent coordinate, posterior mean μ=1 and variance σ²=0.25, with standard-normal prior:

1. The posterior log variance is ln(0.25)≈−1.386.
2. Use KL=0.5(μ²+σ²−1−ln σ²).
3. Substitute: 0.5(1+0.25−1+1.386).
4. Simplify: 0.5×1.636≈0.818.

The positive value measures how different this posterior coordinate is from the prior coordinate.

### Example 4: Reparameterised latent sample

Let μ=1, log variance=ln(0.25), and ε=−1.

1. Standard deviation is exp(0.5 ln(0.25))=0.5.
2. Reparameterise: z=μ+σ ε.
3. Substitute: z=1+0.5(−1)=0.5.

Changing ε changes the draw while μ and variance remain the learned distribution parameters.

### Example 5: GAN discriminator and generator losses

Let D(real)=0.9 and D(fake)=0.2.

1. The real discriminator term is −ln(0.9)≈0.105.
2. The fake discriminator term is −ln(1−0.2)=−ln(0.8)≈0.223.
3. The two-term discriminator loss is approximately 0.328.
4. The non-saturating generator loss is −ln(0.2)≈1.609.

These are different objective terms for different players. Do not compare their magnitudes as though they were the same metric.

### Example 6: Affine coupling flow

Let x₁=2, x₂=4, log scale s=0.3 and shift t=−1.

1. The first output is y₁=x₁=2.
2. The second output is y₂=x₂ exp(s)+t.
3. Substitute: y₂=4 exp(0.3)−1≈4.399.
4. The forward log determinant is s=0.3.
5. Invert: x₂=(y₂−t)exp(−s)≈(5.399)(0.7408)≈4.

Forward and inverse log determinants cancel.

### Example 7: Forward diffusion sample

Let ᾱ_t=0.64, x₀=2 and ε=−0.5.

1. Retained-signal coefficient is √0.64=0.8.
2. Noise coefficient is √(1−0.64)=0.6.
3. x_t=0.8(2)+0.6(−0.5)=1.3.

The noised result combines the original signal and a scaled standard-normal draw.

### Example 8: Classifier-free guidance

Let ε_uncond=0.2, ε_cond=0.8 and guidance scale w=2.

1. Find the conditional direction: 0.8−0.2=0.6.
2. Scale it: 2×0.6=1.2.
3. Add the unconditional estimate: 0.2+1.2=1.4.

Guidance extrapolates beyond the conditional prediction when w is greater than one. The result is a model prediction, not a probability.

### Example 9: Why a mean is insufficient

A real dataset has values [−1,1] and a generated dataset has [0,0]. Both means are zero.

1. Real variance (population convention) is ((−1−0)²+(1−0)²)/2=1.
2. Generated variance is ((0−0)²+(0−0)²)/2=0.
3. The means match, but the spread is different.

A mean-only metric misses the difference. Use distributional comparisons and inspect the samples.

### Example 10: Provenance decision

A team receives a dataset of client case notes with no licence or training approval.

1. Source and owner are known only partly.
2. The permitted purpose and legal basis are unknown.
3. The data contain potentially sensitive text.
4. Training must not proceed until rights, approval, privacy safeguards and retention rules are confirmed.

A technically feasible experiment is not automatically an authorised experiment.

## Interpretation checklist

For each worked calculation, state the assumptions, the result, what the result means and what it does not establish. In particular, do not describe model likelihood as sample quality, a discriminator score as truth, latent distance as semantic distance, or a sample metric as a privacy guarantee.
