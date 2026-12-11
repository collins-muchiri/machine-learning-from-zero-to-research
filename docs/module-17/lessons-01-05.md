# Module 17 lessons, part 1: Generative Modelling

## Lesson 01: Generative versus discriminative objectives

### Learning objectives
Distinguish a predictive conditional distribution from a data-generating distribution; identify the variable being modelled; explain maximum likelihood and negative log-likelihood.

### Why this matters
A classifier may answer "which class is this image?" A generator addresses a different question: "what observations are plausible under the learned model?" A system can classify well without being able to create new observations, and a generator can produce plausible samples without providing reliable labels or factual claims.

### Concept and intuition
Let X represent an observation and Y a label. A discriminative classifier commonly models the conditional distribution p(Y|X). A generative model may model the data distribution p(X), the joint distribution p(X,Y), or a conditional distribution p(X|C) given a condition C. The target must be stated before choosing an architecture.

A generative model represents a probability distribution, not a catalogue of memorised examples. Training aims to make observed training examples probable under the model while retaining a useful ability to generalise to unseen examples. Maximum likelihood chooses parameters that maximise the likelihood of the observed training set. Because products of many small probabilities underflow numerically, the usual objective is the negative log-likelihood (NLL), a sum of log probabilities.

For independent observations x_1,...,x_N, the likelihood is p_θ(D)=∏_i p_θ(x_i). Taking logarithms turns the product into a sum: log p_θ(D)=Σ_i log p_θ(x_i). Minimising its negative gives the average or total NLL, depending on the declared reduction. Independence is an assumption about the observations or factorisation used in the objective; it is not automatically true for related documents, repeated images or time series.

### Worked example
Suppose a model assigns probabilities 0.8 and 0.5 to two observed events. Their joint probability under an independence assumption is 0.8×0.5=0.4. The log-likelihood is ln(0.4)≈−0.916, so the total NLL is 0.916. If the second event is conditionally dependent on the first, the correct joint probability is p(x_1)p(x_2|x_1), not an unjustified product of marginal probabilities.

### Guided activity
Write down the target distribution for each task: predicting a flood warning label from weather features; modelling daily rainfall sequences; generating a synthetic satellite patch conditional on a land-cover label. State whether each is p(y|x), p(x), p(x_1:T) or p(x|c).

### Knowledge check
1. What distribution does a standard classifier commonly estimate? 2. Why take logarithms of a likelihood? 3. Does high training likelihood guarantee useful samples?

**Answer guidance:** A classifier commonly estimates p(y|x); logs turn products into sums and improve numerical stability; training likelihood alone does not establish generalisation, diversity, provenance or safe use.

### Apply and continue
In Notebook 49, compare a conditional classification objective with a joint sequence probability. Keep the target distribution visible in every experiment report.

## Lesson 02: Autoregressive models

### Learning objectives
Derive the chain-rule factorisation of a joint sequence probability; calculate a next-token probability; explain teacher forcing and the difference between training and generation.

### Why this matters
A sequence contains order. The probability of a later token depends on what came before it. Autoregressive models use this structure to predict one item at a time, making them useful for text, audio, event streams and other ordered observations.

### Concept and intuition
The probability chain rule gives an exact factorisation:
\[
p(x_1,\ldots,x_T)=\prod_{t=1}^{T}p(x_t\mid x_1,\ldots,x_{t-1}).
\]
The notation x_1:T means the ordered sequence from position 1 to T. Each factor predicts the current item using only the preceding context. The model may use a recurrent network, a masked transformer or a simpler context-count table. Causal masking prevents the model from using future tokens when predicting the current token.

During training, teacher forcing supplies the true preceding tokens when computing each next-token loss. At generation time, the model consumes its own earlier samples. Errors can therefore accumulate, and the generated context can differ from contexts seen in training. This difference is one reason to inspect free-running samples rather than relying only on teacher-forced loss.

A categorical next-token distribution has non-negative probabilities that sum to one. Sampling draws one token from that distribution. Greedy selection always takes the largest probability; it is deterministic but can reduce variety. Sampling is stochastic and must be seeded when reproducibility is required.

### Worked example
For a three-token sequence, suppose p(x_1)=0.5, p(x_2|x_1)=0.4 and p(x_3|x_1,x_2)=0.25. The joint probability is 0.5×0.4×0.25=0.05. The sequence has probability 0.05 under the model. This is not the probability of the third token alone; it is the probability of the complete ordered sequence.

### Guided activity
Use the sequence [0,1,0,1]. With context size 1, count how often token 0 and token 1 follow each possible previous token. Apply additive smoothing α=1 and calculate the two next-token probabilities for each context.

### Knowledge check
1. Why is the chain-rule factorisation exact? 2. What does teacher forcing supply? 3. Why inspect generated sequences after training?

**Answer guidance:** The probability chain rule always factorises a joint distribution; teacher forcing supplies the observed previous tokens; free-running generation reveals feedback and exposure errors not fully visible in teacher-forced loss.

### Apply and continue
Notebook 49 fits a small context-count model to synthetic sequences. It is a transparent baseline, not a transformer language model.

## Lesson 03: Variational autoencoders

### Learning objectives
Explain encoder, latent variable, decoder and approximate posterior; derive the evidence lower bound (ELBO); calculate a diagonal-Gaussian KL term and use the reparameterisation trick.

### Why this matters
A plain autoencoder maps an input to a code and reconstructs it. A variational autoencoder (VAE) gives the code a probability distribution and learns a decoder that can generate new examples from sampled latent variables.

### Concept and intuition
Let x be an observation and z a latent variable: a compact random representation intended to capture useful variation. A generative model specifies a prior p(z) and a likelihood p_θ(x|z). Its marginal likelihood is p_θ(x)=∫p_θ(x|z)p(z)dz. The integral is generally difficult to calculate for a neural decoder.

A VAE introduces an approximate posterior q_φ(z|x), called the encoder. It estimates which latent values may have produced x. The decoder maps a latent value to a probability distribution over observations. The central problem is that the marginal likelihood involves an integral over every possible latent value:

\[
p_\theta(x)=\int p_\theta(x,z)\,dz
=\int p_\theta(x\mid z)p(z)\,dz.
\]

For a neural decoder, this integral is usually too difficult to calculate exactly. The encoder supplies a tractable approximation q_φ(z|x). We multiply and divide the integrand by q_φ(z|x), then recognise an expectation under that distribution:

\[
p_\theta(x)=
\mathbb E_{q_\phi(z|x)}
\left[
\frac{p_\theta(x\mid z)p(z)}{q_\phi(z|x)}
\right].
\]

Now take the logarithm. The logarithm is concave, so Jensen's inequality says that the logarithm of an expectation is at least the expectation of the logarithm:

\[
\log p_\theta(x)\geq
\mathbb E_{q_\phi(z|x)}
\left[
\log\frac{p_\theta(x\mid z)p(z)}{q_\phi(z|x)}
\right].
\]

Separate the logarithm of the product into a sum:

\[
\log p_\theta(x)\geq
\mathbb E_{q_\phi(z|x)}[\log p_\theta(x\mid z)]
-D_{KL}(q_\phi(z|x)\|p(z)).
\]

The right-hand side is the evidence lower bound (ELBO), denoted \(\mathcal L(\theta,\phi;x)\). The first term rewards the decoder for assigning probability to the observed x. The KL term penalises the approximate posterior for moving too far from the prior. Because KL divergence is non-negative, the expression is a lower bound.

The exact gap between the marginal log-likelihood and the ELBO is:

\[
\log p_\theta(x)=\mathcal L(\theta,\phi;x)
+D_{KL}(q_\phi(z|x)\|p_\theta(z\mid x)).
\]

This identity uses the model's true posterior p_θ(z|x), which is generally intractable. The Jensen derivation gives the computable lower bound using the prior p(z). Maximising the ELBO therefore maximises a tractable lower bound, not the exact marginal likelihood directly.

For diagonal Gaussian distributions with means μ and log variances ℓ, the KL divergence to a standard normal is:
\[
D_{KL}=\frac{1}{2}\sum_j(\mu_j^2+e^{\ell_j}-1-\ell_j).
\]
A sample can be written z=μ+exp(ℓ/2)⊙ε, where ε is drawn from a standard normal. This reparameterisation makes the random draw an explicit input so gradients can pass through μ and ℓ.

### Worked example
For a one-dimensional posterior with μ=1 and variance 0.25, the log variance is ln(0.25)≈−1.386. The KL to N(0,1) is 0.5(1+0.25−1−ln(0.25))≈0.818. The mean is one unit from the prior mean and the variance is smaller than the prior variance, so both location and scale contribute to divergence.

### Guided activity
Set μ=[0,1] and log variance=[0,ln(0.25)]. Calculate each coordinate's KL contribution and add them. Then generate ε=[−1,0.5] and calculate z coordinate by coordinate.

### Knowledge check
1. Why does the VAE use q_φ(z|x)? 2. What are the two ELBO terms? 3. What does reparameterisation change?

**Answer guidance:** The encoder approximates a difficult posterior; the ELBO combines expected reconstruction log-likelihood and a KL regulariser; reparameterisation expresses sampling as a differentiable transformation of parameter values and external noise.

### Apply and continue
Notebook 50 calculates KL, reparameterised latent samples and ELBO components. It does not train a neural decoder, so do not interpret the utility demonstration as a trained VAE.

## Lesson 04: Generative adversarial networks

### Learning objectives
Explain the generator and discriminator roles; write the original minimax objective; calculate discriminator and non-saturating generator losses; identify mode collapse and unstable training.

### Why this matters
A likelihood objective requires a model that can assign a tractable probability to data. A generative adversarial network (GAN) instead trains a generator to produce samples that a discriminator cannot distinguish from real training examples.

### Concept and intuition
The generator G maps random noise z to a synthetic sample G(z). The discriminator D(x) outputs a score interpreted as the probability that x came from the real training distribution. In the original formulation, the discriminator maximises:
\[
\mathbb{E}_{x\sim p_{data}}[\log D(x)]+\mathbb{E}_{z\sim p(z)}[\log(1-D(G(z)))].
\]
The generator minimises the same value. Training is an alternating optimisation game, not minimisation of one fixed supervised loss.

When the discriminator becomes very confident that generated samples are fake, the original generator objective can provide weak gradients. A common non-saturating alternative maximises log D(G(z)), equivalently minimising −log D(G(z)). This changes the generator's training signal while keeping the same desired direction. The discriminator and generator losses must be reported separately.

Mode collapse occurs when the generator produces limited varieties of outputs even though the target distribution contains many modes. A low discriminator loss or realistic-looking handful of samples is not evidence of broad coverage. Monitor diversity, training curves, several random seeds and held-out data.

### Worked example
Let the discriminator output 0.9 for a real example and 0.2 for a generated example. Its per-example binary cross-entropy terms are −ln(0.9)≈0.105 and −ln(1−0.2)=−ln(0.8)≈0.223. The discriminator loss contribution is about 0.328. The non-saturating generator loss for that fake example is −ln(0.2)≈1.609. It is large because the discriminator currently judges the fake as unlikely to be real.

### Guided activity
Calculate D's loss for real probability 0.8 and fake probability 0.3. Then calculate the non-saturating generator loss for fake probability 0.3. Explain why the losses describe different optimisation roles.

### Knowledge check
1. What does the generator receive as input? 2. Why are the two players optimised separately? 3. What does mode collapse look like?

**Answer guidance:** The generator receives latent noise and optional conditions; the two players have opposing objectives; mode collapse means limited sample diversity or missing modes despite apparently plausible outputs.

### Apply and continue
Notebook 50 evaluates stable loss functions at chosen logits. It demonstrates the objective arithmetic, not adversarial network training.

## Lesson 05: Normalising flows

### Learning objectives
Explain an invertible transformation; derive the change-of-variables density; calculate an affine coupling forward pass, inverse and log-determinant.

### Why this matters
Some generative models can draw samples but cannot easily calculate their exact density. A normalising flow is designed to make both directions available: transform a simple base distribution into a complex one and calculate the corresponding density exactly.

### Concept and intuition
Let z=f(x) be a differentiable, invertible transformation. The change-of-variables rule states:
\[
p_X(x)=p_Z(f(x))\left|\det J_f(x)\right|,
\]
where J_f is the Jacobian matrix of derivatives of f with respect to x. Taking logarithms gives log p_X(x)=log p_Z(f(x))+log|det J_f(x)|. The determinant accounts for how the transformation expands or contracts volume. If a transformation expands a region, the probability density in that region decreases relative to the base density.

An affine coupling layer splits a vector into two parts. It leaves the first part unchanged and transforms the second using scale and shift values calculated from the first. This triangular structure makes the Jacobian determinant inexpensive to calculate. In a real flow, multiple coupling layers and permutations allow all dimensions to influence each other.

### Worked example
For a fixed first coordinate x₁=2, let log scale s=0.3 and shift t=−1. If x₂=4, the transformed second coordinate is y₂=4e^0.3−1≈4.399. The forward log-determinant is 0.3 because the first coordinate is unchanged and the derivative of y₂ with respect to x₂ is e^0.3. The inverse is x₂=(y₂+1)e^−0.3≈4. A numerical implementation should recover the original value within a tolerance.

### Guided activity
Choose x₁=1, x₂=−2, s=0.2 and t=0.5. Calculate y₂, the forward log-determinant, the inverse x₂ and the inverse log-determinant. Confirm that the forward and inverse log-determinants sum to zero.

### Knowledge check
1. Why must a flow layer be invertible? 2. What does the Jacobian determinant measure? 3. Why are affine coupling layers computationally useful?

**Answer guidance:** Invertibility permits exact mapping and density evaluation; the determinant measures local volume change; coupling structure makes the Jacobian triangular so its log-determinant is cheap.

### Apply and continue
Notebook 50 runs a two-dimensional affine coupling layer and checks inverse reconstruction. A single layer is an educational component, not a high-capacity density model.
