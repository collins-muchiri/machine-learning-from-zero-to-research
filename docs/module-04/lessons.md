# Module 04 lessons

These lessons are sequenced from intuitive probability to statistical inference and probabilistic modelling. Each lesson should be completed with a worked calculation, a code experiment and a short interpretation in plain language.

## Lesson 1: Events, sample spaces and probability axioms

**Objectives:** Define a random experiment, outcome, sample space and event. Apply non-negativity, normalisation and additivity.

A probability model assigns a number from zero to one to each event. For a finite sample space, probabilities of all mutually exclusive outcomes sum to one. For any event A, the complement has probability P(Aᶜ)=1−P(A).

**Worked context:** A service desk records whether each request is urgent or routine. If the probability of urgent status is 0.18, the probability of routine status is 0.82, assuming these are exhaustive categories.

**Practice:** Create a sample space for a two-stage referral process. List events for successful completion, delay and escalation. Check whether the categories are mutually exclusive and exhaustive.

## Lesson 2: Conditional probability and Bayes' theorem

**Objectives:** Calculate P(A|B), apply the multiplication rule, use total probability and update beliefs using Bayes' theorem.

P(A|B)=P(A∩B)/P(B), provided P(B)>0. Bayes' theorem is P(H|E)=P(E|H)P(H)/P(E). A posterior depends on the prior, likelihood and evidence model. A test with high sensitivity can still produce many false positives when the event is rare.

**Practice:** Use a hypothetical screening test with a 2% base rate, 90% sensitivity and 95% specificity. Calculate the positive predictive value. Explain why the base rate matters.

## Lesson 3: Independence and dependence

**Objectives:** Distinguish independence from mutual exclusivity and explain conditional independence.

A and B are independent when P(A∩B)=P(A)P(B), equivalently when conditioning on B does not change P(A), where defined. Mutually exclusive events with positive probabilities are not independent.

**Practice:** Examine whether transport disruption and delayed service delivery could be dependent. Draw a causal diagram and list unobserved variables that may influence both.

## Lesson 4: Random variables and common distributions

**Objectives:** Distinguish discrete and continuous random variables; read PMFs, PDFs and CDFs; select distributions based on the data-generating process.

- Bernoulli: one binary outcome.
- Binomial: number of successes in a fixed number of independent trials with a common success probability.
- Poisson: event count over a fixed exposure when a constant-rate independent-arrival approximation is plausible.
- Uniform: equal density across a bounded interval.
- Normal: continuous symmetric model often useful for measurement noise and sampling approximations.
- Exponential: waiting time between events in a constant-rate Poisson process.

A PDF height is not the probability at one exact point. Probabilities are areas under the density over intervals.

**Practice:** Match daily arrivals, binary completion, waiting time and measurement error to candidate distributions. State assumptions and possible violations.

## Lesson 5: Expectation, variance and covariance

**Objectives:** Calculate expected values and variability; interpret covariance and correlation.

For a discrete variable, E[X]=Σx p(x). Variance is Var(X)=E[(X−E[X])²]. Covariance is Cov(X,Y)=E[(X−E[X])(Y−E[Y])]. Correlation standardises covariance but does not establish causation.

**Practice:** Compare two service centres with equal average demand but different variances. Explain why staffing based only on the mean may be inadequate.

## Lesson 6: Joint, marginal and conditional distributions

**Objectives:** Obtain marginal distributions from a joint distribution and interpret conditional dependence.

For discrete X and Y, p_X(x)=Σ_y p(x,y), and p(y|x)=p(x,y)/p_X(x), where p_X(x)>0. Independence means the joint distribution factorises into the product of marginals.

**Practice:** Construct a small joint table for urgency and referral completion. Calculate marginal and conditional rates. Discuss whether the table supports a causal claim.

## Lesson 7: Sampling, estimators and sampling distributions

**Objectives:** Distinguish a population parameter from a sample statistic; explain bias, variance, consistency and standard error.

A sampling distribution describes how a statistic varies across repeated samples under a defined sampling process. Standard error measures the variability of an estimator, not the spread of individual observations.

**Practice:** Draw repeated samples from a synthetic population and compare the distribution of sample means and sample proportions.

## Lesson 8: Law of Large Numbers and Central Limit Theorem

**Objectives:** Explain why sample averages converge under suitable conditions and when a normal approximation to a sampling distribution is useful.

The Law of Large Numbers describes convergence of sample averages to an expected value under assumptions. The Central Limit Theorem describes an approximate normal distribution for suitably standardised sums or means under conditions such as independent observations with finite variance. Neither theorem makes biased or dependent data representative.

**Practice:** Repeat a sampling experiment at n=5, 30, 100 and 500. Plot sample means and discuss spread and convergence.

## Lesson 9: Confidence intervals and hypothesis testing

**Objectives:** Construct a t confidence interval, formulate null and alternative hypotheses, interpret a p-value and distinguish Type I and Type II errors.

A 95% confidence procedure has 95% long-run coverage under its assumptions. A p-value is the probability, assuming the null model, of observing a test statistic at least as extreme as the one obtained. It is not the probability that the null hypothesis is true.

Report an effect estimate and interval, not only a p-value. Statistical significance does not guarantee practical importance.

**Practice:** Estimate mean waiting time from a sample. Report the mean, 95% confidence interval, test statistic and p-value for a pre-specified comparison.

## Lesson 10: Likelihood, maximum likelihood and Bayesian inference

**Objectives:** Explain likelihood as a function of parameters given observed data; find a maximum likelihood estimate; update conjugate priors.

For independent Bernoulli observations with k successes in n trials, the likelihood is proportional to p^k(1−p)^(n−k). A Beta(a,b) prior gives a Beta(a+k,b+n−k) posterior.

For Poisson observations with a Gamma(alpha,beta) prior in shape-rate form, the posterior is Gamma(alpha+sum(y), beta+n).

A credible interval assigns posterior probability to a parameter interval conditional on the model and prior. A confidence interval has a repeated-sampling coverage interpretation.

**Practice:** Calculate a Beta-Binomial update by hand and verify it in Python. Change the prior and discuss sensitivity.

## Lesson 11: Correlation, confounding and uncertainty

**Objectives:** Explain why association is not causation and identify confounding, selection bias and measurement error.

A confounder is a common cause of an exposure and outcome that can create or distort an observed association. Conditioning on a collider can also introduce bias. Statistical adjustment does not automatically solve unmeasured confounding.

**Practice:** Analyse a hypothetical relationship between training attendance and service outcomes. Identify plausible confounders such as baseline capacity, staffing and case complexity.

## Lesson 12: Multiple comparisons and statistical power

**Objectives:** Explain family-wise error, false discovery rate, effect size, power and sample size planning.

When many hypotheses are tested, the chance of at least one false positive increases. Bonferroni controls family-wise error conservatively; false-discovery-rate procedures control the expected proportion of false discoveries among rejected hypotheses under their assumptions.

Power is the probability of rejecting a specified null hypothesis when a particular alternative is true. It depends on effect size, variability, sample size and significance threshold.

**Practice:** Compare unadjusted and Bonferroni-adjusted decisions across several hypothetical outcomes. Explain why a non-significant result is not proof of no effect.

## Lesson completion checklist

- I can explain the probability model and its assumptions.
- I can choose a distribution based on a defensible data-generating process.
- I can distinguish sample variability from uncertainty in an estimate.
- I can interpret confidence intervals, p-values and credible intervals correctly.
- I can identify at least two threats to validity.
- I can communicate uncertainty without overstating conclusions.
