# Module 17 lessons, part 2: Generative Modelling

## Lesson 06: Diffusion model principles

### Learning objectives
Describe the forward noising process and learned reverse process; derive the closed-form forward marginal; calculate a noisy sample at a selected time step.

### Why this matters
A complex data distribution can be difficult to sample directly. Diffusion models define a gradual corruption process that turns data into noise, then train a model to reverse that process one step at a time.

### Concept and intuition
A diffusion process has a forward direction and a learned reverse direction. In the forward direction, Gaussian noise is added gradually. The data sample x₀ becomes x₁, then x₂, until the final distribution is close to a simple Gaussian. The forward process is prescribed; the neural network learns to predict information needed to reverse it.

At time step t, let β_t be the noise variance and α_t=1−β_t. Define the cumulative product ᾱ_t=∏_{s=1}^t α_s. Repeated substitution in the Gaussian transitions gives the closed-form marginal:
\[
q(x_t\mid x_0)=\mathcal N(\sqrt{\bar\alpha_t}x_0,(1-\bar\alpha_t)I).
\]
Equivalently, sample ε from N(0,I) and calculate x_t=√ᾱ_t x₀+√(1−ᾱ_t)ε. This form allows any forward time step to be sampled without simulating all earlier steps.

A denoising network commonly predicts ε, the noise added at step t, conditioned on x_t and t. The reverse sampler uses that estimate and the noise schedule to move toward a less noisy sample. The schedule, prediction target, parameterisation and sampler must be reported because different choices produce different algorithms.

### Worked example
Suppose ᾱ_t=0.64, x₀=2 and ε=−0.5. Then √ᾱ_t=0.8 and √(1−ᾱ_t)=0.6. Therefore x_t=0.8×2+0.6×(−0.5)=1.6−0.3=1.3. At this step the clean signal contributes 1.6 and noise contributes −0.3.

### Guided activity
Use x₀=[1,−1], ᾱ_t=0.25 and ε=[0.4,−0.2]. Calculate x_t for both coordinates. Explain which term has greater coefficient: retained signal or added noise.

### Knowledge check
1. What is prescribed and what is learned in a diffusion model? 2. Why can x_t be sampled directly from x₀? 3. What does the denoising network predict in the common DDPM formulation?

**Answer guidance:** The forward noising process is prescribed and the reverse denoising rule is learned; Gaussian composition yields the closed-form marginal; a common network predicts the noise ε, although other parameterisations exist.

### Apply and continue
Notebook 51 constructs linear and cosine schedules, creates noisy versions of a synthetic sample and applies the reverse-mean equation to a known noise estimate.

## Lesson 07: Latent spaces and conditioning

### Learning objectives
Explain latent variables and latent geometry; distinguish unconditional and conditional generation; identify where condition information can enter a generative model.

### Why this matters
A sample may need to satisfy a known condition, such as a requested class, a specified text prompt or a controlled attribute. A latent representation provides a compact way to describe variation, while conditioning tells the model which part of the distribution is being requested.

### Concept and intuition
A latent variable z is not directly observed in the training example. The model uses it as an internal coordinate for variation. In a VAE, the encoder maps an observation to a distribution over z, and the decoder maps a latent sample to an observation distribution. In a GAN, latent noise is mapped by the generator. In diffusion, the evolving noisy sample itself is the state of the reverse process; conditioning can be supplied to its denoiser.

Unconditional generation models p(x). Conditional generation models p(x|c), where c is known information such as a label, text representation or class attribute. Training must pair each example with a valid condition. A condition label is not a guarantee that the output will satisfy the condition; it is a signal the model may learn to use.

Latent interpolations can be informative. Interpolating between two latent points may produce gradual changes when the representation is smooth, but Euclidean distance in latent coordinates is not automatically a perceptual distance. The prior, decoder and data geometry all matter.

### Worked example
For a two-dimensional latent code z_A=[0,0] and z_B=[2,4], a straight-line interpolation at λ=0.25 is z(λ)=(1−λ)z_A+λz_B=[0.5,1]. This point is one quarter of the way from A to B in coordinate space. It does not imply that the generated output is perceptually one quarter of the way between the two endpoint outputs.

### Guided activity
Draw an unconditional generator with z as its only input, then a conditional generator that also receives class c. List one failure that might occur if the labels are noisy or if the training data have very few examples for one class.

### Knowledge check
1. What is a latent variable? 2. How does p(x|c) differ from p(x)? 3. Why is a straight latent interpolation not a guaranteed semantic interpolation?

**Answer guidance:** A latent variable is an unobserved model representation; conditional generation includes a specified condition in the target distribution; latent coordinate distance need not match perceptual or semantic distance.

### Apply and continue
Use the latent calculations in Notebook 50 and the controlled synthetic classes in Notebook 51 to distinguish an input condition from an observed output property.

## Lesson 08: Sampling, guidance and controllability

### Learning objectives
Compare greedy and stochastic sampling; explain temperature, top-k and top-p; calculate classifier-free guidance and describe the quality/diversity trade-off.

### Why this matters
The trained model does not uniquely determine every generated output. Sampling rules decide how probabilities are converted into a sequence or how a reverse process is guided. Poor sampling choices can reduce diversity or amplify undesirable patterns.

### Concept and intuition
For a categorical model with logits a_i, temperature τ>0 changes the distribution to softmax(a_i/τ). A lower temperature sharpens relative probabilities; a higher temperature flattens them. Top-k sampling retains only the k highest-scoring tokens and renormalises. Top-p (nucleus) sampling retains the smallest ranked set whose cumulative probability reaches a selected threshold p. These are decoding controls, not changes to the model's training distribution.

For classifier-free guidance in a conditional diffusion model, a common prediction rule is:
\[
\hat\epsilon=\epsilon_{uncond}+w(\epsilon_{cond}-\epsilon_{uncond}),
\]
where the subscripts identify unconditional and conditional predictions and w is the guidance scale. When w=0, the unconditional estimate is used. Increasing w moves the estimate further in the conditional direction. Strong guidance can improve condition adherence but may reduce diversity or introduce artefacts.

A control parameter should be evaluated over multiple seeds. A single attractive sample hides variation, failure probability and the effect of parameter settings. Record the sampler, schedule, temperature, truncation thresholds, guidance scale and seed.

### Worked example
Suppose ε_uncond=0.2, ε_cond=0.8 and w=2. Then ε̂=0.2+2(0.8−0.2)=0.2+1.2=1.4. The guided value lies beyond the conditional prediction because w is greater than one. It is not a probability and must not be interpreted as a confidence score.

### Guided activity
For logits [2,1,0], calculate which token greedy sampling selects. Explain how temperature τ=2 changes the relative sharpness without changing the original logit order. Then calculate classifier-free guidance for ε_uncond=−0.1, ε_cond=0.3 and w=1.5.

### Knowledge check
1. What happens as temperature approaches zero from above? 2. How does top-k differ from top-p? 3. Why can excessive guidance be harmful?

**Answer guidance:** The distribution concentrates on the largest logit; top-k uses a fixed count while top-p uses cumulative probability; excessive guidance can reduce variety and distort outputs or create artefacts.

### Apply and continue
Notebook 51 compares distribution metrics for two synthetic sample settings and records the complete sampling configuration.

## Lesson 09: Evaluation of generated content

### Learning objectives
Distinguish likelihood, fidelity, diversity, coverage and utility; explain the Fréchet Inception Distance (FID) at a high level; calculate a simple sample-distribution comparison and state its limitations.

### Why this matters
A generator can produce realistic-looking examples while repeating a few patterns, omitting rare modes or memorising training examples. Evaluation must test more than visual appeal or one scalar score.

### Concept and intuition
There is no single metric that captures every property of generated data. Likelihood-based measures assess how much probability a model assigns to observations. Sample-based measures compare generated and reference samples in a chosen representation or feature space. Human review can assess qualities that an automated metric misses, but human ratings also depend on task design, assessor instructions and sampling.

FID compares the means and covariances of feature embeddings from real and generated images, often using an ImageNet-trained Inception network. It is sensitive to the feature extractor, sample count and domain. It is not a universal truth metric and is not directly meaningful for arbitrary tabular or text data. Precision/recall-style generative metrics separate sample fidelity from coverage. Maximum mean discrepancy (MMD) compares distributions through a kernel; sliced Wasserstein distance compares one-dimensional projections along sampled directions. The course utilities implement these two lightweight comparisons for numeric teaching data.

A useful report should include multiple random seeds, sample count, reference-data provenance, metric definition, uncertainty or variability, failure examples and a statement of what the metric does not measure. Compare with a simple baseline. For conditional generation, evaluate condition adherence as well as overall fidelity and diversity.

### Worked example
Suppose the real sample has a one-dimensional mean of 0 and the generated sample has a mean of 1. A mean-only comparison reports a difference of 1, but says nothing about variance or multimodality. Two distributions can share the same mean and still be very different. This is why a mean comparison alone is not a complete distributional evaluation.

### Guided activity
Design an evaluation table with separate columns for fidelity, diversity, coverage, condition adherence, memorisation, latency and human review. For each column, name one measure or inspection procedure and one limitation.

### Knowledge check
1. Does a low FID prove factual correctness? 2. What does diversity measure that fidelity alone may miss? 3. Why state the feature extractor with an embedding-based metric?

**Answer guidance:** No; FID is a feature-distribution comparison, not fact checking; diversity concerns variation and mode coverage; the feature extractor defines the representation in which distances are calculated.

### Apply and continue
Notebook 51 calculates MMD and sliced Wasserstein distance for synthetic numeric samples. These metrics do not replace task-specific evaluation or review of source-data memorisation.

## Lesson 10: Data provenance, memorisation and responsible use

### Learning objectives
Create a training-data provenance record; distinguish generalisation from memorisation; identify privacy, consent, intellectual-property and misuse risks; specify human oversight and stop-use controls.

### Why this matters
Generative systems can reproduce or reveal material from training data, create convincing but false content, imitate a person, or be used in ways that violate consent and rights. A technically successful training run does not establish that the data or resulting model may be used.

### Concept and intuition
Provenance records where data came from, who controls them, what licence or permission applies, when they were collected, how they were transformed and which model versions used them. Records should also state exclusions, access controls, retention rules and deletion procedures. Synthetic outputs may still resemble or reveal training records; calling them synthetic does not automatically make them anonymous.

Memorisation is a model's ability to reproduce details from training examples. It may be useful for remembering common patterns, but verbatim or near-verbatim reproduction of rare sensitive material can create privacy and intellectual-property risks. Membership inference asks whether a record was likely in training; extraction attacks test whether training content can be elicited. These are risk assessments, not a complete proof of privacy.

Responsible use requires a defined purpose, data rights, privacy review, risk assessment, output provenance or disclosure where appropriate, user feedback, human verification for consequential use, incident response and a route to suspend the model. Never generate operational evidence, beneficiary records, satellite intelligence or public communications from private data without explicit organisational authorisation and review.

### Worked example
A team proposes to generate additional examples from a spreadsheet of named clients. The spreadsheet has no documented consent for generative-model training. Even if the output contains no obvious names, training is not authorised by the absence of visible identifiers. The correct decision is to stop, confirm legal basis and organisational approval, consider a synthetic dataset that does not derive from personal records, and document the decision before any experiment.

### Guided activity
Draft a provenance table with columns for source, owner, licence or permission, collection period, sensitivity, transformations, retention, access, model version and deletion process. Mark any field that cannot be verified as unknown rather than filling it by assumption.

### Knowledge check
1. Does removing names guarantee that training data are anonymous? 2. What is one way to test for memorisation? 3. What should happen when the data rights are unclear?

**Answer guidance:** No; rare combinations and content may still identify or reveal a record; membership or extraction tests can provide partial risk evidence; stop the experiment until rights and approval are established.

### Apply and continue
Use the provenance and safety checklist in the capstone before fitting or adapting any model. A model card and data manifest are required deliverables, not optional presentation material.
