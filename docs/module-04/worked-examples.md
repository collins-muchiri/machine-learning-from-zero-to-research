# Module 04 worked examples

## 1. Conditional probability and base rates

Suppose 2% of a hypothetical population has a condition. A screening tool has 90% sensitivity and 95% specificity.

Let D mean condition present and + mean positive result.

P(D)=0.02, P(+|D)=0.90, and P(+|not D)=0.05.

P(+)=0.90(0.02)+0.05(0.98)=0.067.

Therefore P(D|+)=0.90(0.02)/0.067 ≈ 0.269.

A positive result gives a posterior probability of about 26.9% in this hypothetical example. The result is not a diagnosis. The example illustrates why base rates matter.

## 2. Binomial probability

A team reviews 12 independently selected cases. Assume, only for this exercise, a common completion probability p=0.75. The probability that exactly 9 cases are completed is:

P(X=9)=choose(12,9)(0.75)^9(0.25)^3.

Use the Module 04 binomial_pmf helper or scipy.stats.binom.pmf to calculate the value. Check that the probabilities for k=0,...,12 sum to one.

## 3. Poisson probability

Suppose a synthetic service point averages 4 requests per day and a Poisson approximation is considered reasonable. The probability of exactly 2 requests is:

P(X=2)=exp(-4)4²/2!.

This model assumes a stable rate and suitable event independence. Inspect the data before using it; clustering, seasonality and overdispersion can make the approximation unsuitable.

## 4. Expectation and variance

For a Bernoulli variable X with success probability p:

E[X]=p and Var(X)=p(1-p).

For a Binomial(n,p) count, E[X]=np and Var(X)=np(1-p). The standard deviation is the square root of variance.

## 5. Confidence interval for a mean

A sample of waiting times has n observations, sample mean x-bar and sample standard deviation s. When population standard deviation is unknown, a conventional two-sided t interval is:

x-bar ± t_(1-alpha/2,n-1) s/sqrt(n).

This interval's coverage depends on the sampling design and assumptions. Skewness and small samples require particular care.

## 6. Beta-Binomial updating

Let p be a referral completion probability and assign Beta(2,2) as an illustrative prior. If 18 of 24 referrals are completed, then:

Posterior = Beta(2+18, 2+6) = Beta(20,8).

The posterior mean is 20/28 ≈ 0.714. The prior is an assumption that should be justified and sensitivity-tested, not an objective fact.

## 7. Gamma-Poisson updating

Let weekly request counts follow a Poisson model with unknown rate lambda. Use a Gamma(2,1) prior in shape-rate form. For 8 weeks with total 36 requests:

Posterior = Gamma(2+36, 1+8) = Gamma(38,9).

The posterior mean rate is 38/9 ≈ 4.22 requests per week. This is conditional on the Poisson model and prior.

## 8. Confidence versus credible intervals

A 95% confidence interval is produced by a procedure that covers the fixed parameter in 95% of repeated samples under the model assumptions. A 95% Bayesian credible interval contains 95% posterior probability for the parameter, conditional on the likelihood and prior. They answer related but different questions.
