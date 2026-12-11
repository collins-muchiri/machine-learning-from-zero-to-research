# Module 17 exercises and worked solutions

Attempt each question before opening its solution. Use the notebook indicated to verify numerical calculations.

## Foundation exercises

### 1. Choose the target distribution
A team wants to generate a sequence of monthly rainfall measurements.

**Task:** State whether the target is p(y|x), p(x), or p(x_1:T), and explain why.

**Solution:** The target is a joint sequence distribution p(x_1:T), because the order and dependence across months matter. A conditional sequence model p(x_1:T|c) may be appropriate if the sequence is generated for a known location or season.

### 2. Calculate an NLL
A model assigns probability 0.25 to an observed outcome.

**Task:** Calculate its negative log-likelihood contribution using natural logarithms.

**Solution:** NLL=−ln(0.25)=ln(4)≈1.386. A smaller probability produces a larger penalty.

### 3. Calculate a categorical next-token distribution
A context is followed by token A twice and token B once. Additive smoothing α=1 is used with a vocabulary containing A and B.

**Task:** Calculate both probabilities.

**Solution:** Add one to each count: A has 3 and B has 2. The total is 5, so p(A|context)=3/5=0.6 and p(B|context)=2/5=0.4.

### 4. Compute a VAE KL term
For one dimension, μ=0 and σ²=4, with a standard normal prior.

**Solution:** KL=0.5(0+4−1−ln4)=0.5(3−1.386)≈0.807. The posterior is wider than the prior, so the scale difference contributes to the divergence.

## Applied exercises

### 5. Compare GAN objectives
A discriminator gives D(fake)=0.05.

**Task:** Calculate the non-saturating generator loss and explain whether it indicates successful generation.

**Solution:** L_G=−ln(0.05)≈2.996. This is a large loss because the discriminator currently regards the generated sample as unlikely to be real. One value does not establish training stability or diversity.

### 6. Check a flow inverse
For y₂=3, shift t=1 and log scale s=ln2, calculate x₂.

**Solution:** x₂=(y₂−t)exp(−s)=2×0.5=1. The inverse log determinant is −ln2.

### 7. Forward diffuse a vector
Let ᾱ_t=0.25, x₀=[2,−2] and ε=[1,0].

**Solution:** √ᾱ_t=0.5 and √(1−ᾱ_t)=√0.75≈0.866. Thus x_t=[0.5(2)+0.866(1), 0.5(−2)+0]=[1.866,−1].

### 8. Evaluate a mean-only comparison
Two generated sets have the same mean but different variances.

**Task:** Explain why mean agreement is insufficient.

**Solution:** Mean agreement checks only the centre. It does not check dispersion, skewness, multimodality, tails or mode coverage. Add a distributional metric and visualise the samples.

## Critical reasoning

### 9. Diagnose mode collapse
A GAN produces very similar samples and the discriminator loss is low.

**Task:** Name two additional checks before claiming success.

**Solution:** Compare generated and held-out real sample diversity across multiple seeds; inspect mode coverage with an appropriate feature-space metric; review representative and worst-case samples. A low discriminator loss is not a complete quality measure.

### 10. Review an unapproved dataset
A proposed training corpus contains personal records. Its licence and consent status are unknown.

**Task:** Decide whether to proceed and list the evidence needed before reconsideration.

**Solution:** Do not proceed. Establish the data owner, lawful basis and organisational authorisation, permitted purpose, consent or other valid permission, sensitivity classification, access controls, retention/deletion rules, intended model sharing and an approved risk review.

## Practical challenge

Create a synthetic two-component distribution. Compare it with a single-component generated baseline using MMD and sliced Wasserstein distance. Explain which distributional differences each measure can reveal, then inspect the actual points. Repeat with at least five random seeds and record the number of samples and metric settings.

**Expected evidence:** Executable notebook, fixed random seeds, sample-size statement, metric configuration, plots, a short error analysis and an explanation of why no single metric proves that generated content is safe or representative.
