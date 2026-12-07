# Module 10 lessons: Advanced Statistical and Probabilistic Learning

> New to the topic? Keep the [beginner learning guide](../beginner-learning-guide.md) open. Each lesson introduces the idea in ordinary language, works through a small example and then connects it to code.

![Probability model to posterior and predictive distribution](../assets/learning/module-10-probabilistic-learning.svg)

## Visual roadmap

~~~mermaid
flowchart LR
 A[Question and data] --> B[Choose a probability model]
 B --> C[Estimate unknown quantities]
 C --> D[Check assumptions and fit]
 D --> E[Predict a distribution]
 E --> F[Check calibration]
 F --> G[Communicate uncertainty]
~~~

## Lesson 1. Probability models and random variables

**Source basis:** [Murphy (2022)](references.md#murphy-pml-2022); [Wasserman (2004)](references.md#wasserman-all-statistics).


A **random variable** is a number whose value is not known before an uncertain outcome occurs. For example, let X be the number of requests received tomorrow. It might be 8, 9 or 10, and a probability model describes how plausible each value is.

A **probability distribution** assigns probabilities to possible outcomes. For a discrete variable, probabilities add to one. For a continuous variable, a probability density describes relative concentration; probabilities are areas under the density curve, not heights at individual points.

**Worked example:** Suppose tomorrow's request count X has probabilities P(X=0)=0.2, P(X=1)=0.5 and P(X=2)=0.3. The probabilities add to 1. The expected count is E[X]=0(0.2)+1(0.5)+2(0.3)=1.1 requests. This is a long-run average, not a promise that 1.1 requests will occur tomorrow.

**Recognise it:** A table of outcomes and probabilities is a discrete distribution. A bell-shaped curve may represent a continuous normal distribution. Do not confuse the probability density at x with P(X=x), which is zero for an ideal continuous variable.

**Practice:** Change the probability of two requests to 0.4 and adjust the other probabilities so the total remains one. Recalculate the expected count.

**Guided practice:** Reproduce the worked example with a different set of small numbers. Write down your expected result before using the matching notebook, then compare the calculation and explain any difference.

**Knowledge check:** Define the main term in your own words. Which assumption makes this method appropriate, and what is one limitation?

## Lesson 2. Likelihood: how data support parameter values

**Source basis:** [Murphy (2022)](references.md#murphy-pml-2022); [Wasserman (2004)](references.md#wasserman-all-statistics).


A **parameter** is a fixed but unknown quantity in a model, such as the probability p that a request is completed on its first attempt. A **likelihood** measures how compatible observed data are with a proposed parameter value. It is not the probability that the parameter itself is true.

Suppose we observe 7 first-attempt completions in 10 independent cases. Under a Bernoulli model, the likelihood for a proposed p is proportional to p^7(1-p)^3. The data favour values of p that make this observed pattern relatively plausible.

**Worked example:** For p=0.7, the likelihood of the exact ordered pattern with seven successes and three failures is 0.7^7 × 0.3^3 ≈ 0.002224. For p=0.5 it is 0.5^10 ≈ 0.000977. The first proposed value gives a higher likelihood for this pattern. The probability of any order with exactly seven successes includes the additional binomial coefficient, which is the same for both p values and therefore does not change the comparison.

**Why log likelihood?** Products of many small probabilities can underflow numerically. Taking the logarithm turns products into sums and preserves which parameter value is best because logarithm is increasing.

**Practice:** Calculate the log likelihood for p=0.7 and p=0.5. Explain why maximising the log likelihood gives the same answer as maximising the likelihood.

**Guided practice:** Reproduce the worked example with a different set of small numbers. Write down your expected result before using the matching notebook, then compare the calculation and explain any difference.

**Knowledge check:** Define the main term in your own words. Which assumption makes this method appropriate, and what is one limitation?

## Lesson 3. Maximum likelihood estimation

**Source basis:** [Murphy (2022)](references.md#murphy-pml-2022); [Wasserman (2004)](references.md#wasserman-all-statistics).


**Maximum likelihood estimation (MLE)** chooses the parameter value that makes the observed data most likely under the chosen model.

For n independent Bernoulli observations with s successes, the likelihood is p^s(1-p)^(n-s). The log likelihood is s log(p)+(n-s)log(1-p). Differentiate with respect to p, set the derivative to zero and solve:

dℓ/dp = s/p - (n-s)/(1-p) = 0
s(1-p) = p(n-s)
s = np
p-hat = s/n

**Worked example:** 7 successes among 10 observations gives p-hat=7/10=0.7. This is the sample proportion. It is the MLE under the independent, identically distributed Bernoulli assumption.

**Limitations:** MLE can be unstable with very small samples. If every observation is a success, the estimate is 1, even though the true probability may be below 1. A model can also be wrong: a precise estimate under a poor assumption is still misleading.

**Practice:** If 18 of 30 cases succeed, calculate the MLE. State the assumptions that make the calculation appropriate.

**Guided practice:** Reproduce the worked example with a different set of small numbers. Write down your expected result before using the matching notebook, then compare the calculation and explain any difference.

**Knowledge check:** Define the main term in your own words. Which assumption makes this method appropriate, and what is one limitation?

## Lesson 4. Bayesian inference: prior, likelihood and posterior

**Source basis:** [Murphy (2022)](references.md#murphy-pml-2022); [Wasserman (2004)](references.md#wasserman-all-statistics).


Bayesian inference updates a starting distribution for an unknown quantity using observed data. The **prior** represents uncertainty before the new data. The **likelihood** describes how the data relate to a proposed parameter. The **posterior** is the updated distribution after seeing the data.

Bayes' rule in parameter form is:

p(θ | data) = p(data | θ) p(θ) / p(data)

Here θ is the unknown parameter, p(θ) is the prior density, p(data | θ) is the likelihood, and p(data) is a normalising quantity that makes the posterior integrate or sum to one.

**Worked example:** Suppose a service has a prior Beta(2,2) distribution for its first-attempt completion probability. We observe 7 successes and 3 failures. The posterior is Beta(2+7, 2+3)=Beta(9,5). The prior contributed two success-equivalents and two failure-equivalents; the observations add seven and three.

A prior is not automatically subjective guesswork or objective truth. It must be stated, justified and checked with sensitivity analysis. Different reasonable priors can matter when data are sparse.

**Practice:** Explain what would happen to the posterior if we observed 70 successes and 30 failures instead of 7 and 3.

**Guided practice:** Reproduce the worked example with a different set of small numbers. Write down your expected result before using the matching notebook, then compare the calculation and explain any difference.

**Knowledge check:** Define the main term in your own words. Which assumption makes this method appropriate, and what is one limitation?

## Lesson 5. Beta-Binomial updating by hand

**Source basis:** [Murphy (2022)](references.md#murphy-pml-2022).


The **Beta distribution** is a flexible probability distribution over a probability p between zero and one. It is useful as a prior for a Bernoulli success probability. The **Binomial distribution** models the number of successes in a fixed number of independent trials with the same success probability.

For a Beta(a,b) prior and s successes plus f failures, the posterior is Beta(a+s,b+f). This is called a conjugate update: the posterior belongs to the same family as the prior.

**Worked example:** Start with Beta(2,2), observe 7 successes and 3 failures. The posterior is Beta(9,5). Its mean is 9/(9+5)=0.643. Notice this is not the MLE 0.7. The posterior mean combines the prior and observed evidence.

**Recognition:** A Beta prior and Binomial data lead to a Beta posterior. The update is valid when the observations are conditionally independent Bernoulli trials with a common p.

**Practice:** Start with Beta(1,1), observe 4 successes and 6 failures. Find the posterior parameters and mean.

**Guided practice:** Reproduce the worked example with a different set of small numbers. Write down your expected result before using the matching notebook, then compare the calculation and explain any difference.

**Knowledge check:** Define the main term in your own words. Which assumption makes this method appropriate, and what is one limitation?

## Lesson 6. Posterior predictive distributions

**Source basis:** [Murphy (2022)](references.md#murphy-pml-2022); [Wasserman (2004)](references.md#wasserman-all-statistics).


A parameter posterior describes uncertainty about a model parameter. A **posterior predictive distribution** describes uncertainty about a future observation after accounting for uncertainty in that parameter.

For a future Bernoulli outcome, the predictive probability of success is the posterior mean of p. In the Beta(9,5) example, the next-trial success probability is 9/14 ≈ 0.643.

For several future trials, the predictive count follows a Beta-Binomial distribution when p is integrated out under a Beta posterior. This distribution is often more dispersed than a Binomial distribution that plugs in one fixed estimate because it includes parameter uncertainty.

**Worked example:** With posterior Beta(9,5), the probability that the next case succeeds is 9/14. This is a probability for a future outcome, not a claim that 64.3% of every small batch must succeed.

**Practice:** Simulate 1,000 future batches using draws from the posterior. Compare the spread with a simulation that fixes p at 9/14.

**Guided practice:** Reproduce the worked example with a different set of small numbers. Write down your expected result before using the matching notebook, then compare the calculation and explain any difference.

**Knowledge check:** Define the main term in your own words. Which assumption makes this method appropriate, and what is one limitation?

## Lesson 7. Confidence intervals, credible intervals and prediction intervals

**Source basis:** [Wasserman (2004)](references.md#wasserman-all-statistics); [Murphy (2022)](references.md#murphy-pml-2022).


An **interval estimate** gives a range rather than one point. Three intervals answer different questions.

- A confidence interval is produced by a procedure that, over repeated samples under its assumptions, covers the fixed parameter at the stated rate.
- A Bayesian credible interval contains a stated posterior probability for the parameter, conditional on the model and prior.
- A prediction interval gives a range for a future observation, including outcome variation and often parameter uncertainty.

**Worked example:** A 95% confidence procedure used repeatedly would cover the true fixed parameter in about 95% of repeated samples in the long run. It does not mean that the particular computed interval has a 95% frequentist probability of containing the fixed parameter. A 95% Bayesian credible interval does make a 95% posterior probability statement about the parameter, conditional on the model and prior.

Prediction intervals are usually wider than intervals for a mean because an individual future outcome varies around that mean.

**Practice:** Write one sentence explaining each interval to a non-technical manager. Identify which interval answers "where might the next observation fall?"

**Guided practice:** Reproduce the worked example with a different set of small numbers. Write down your expected result before using the matching notebook, then compare the calculation and explain any difference.

**Knowledge check:** Define the main term in your own words. Which assumption makes this method appropriate, and what is one limitation?

## Lesson 8. Uncertainty: aleatoric and epistemic

**Source basis:** [Murphy (2022)](references.md#murphy-pml-2022); [Wasserman (2004)](references.md#wasserman-all-statistics).


**Aleatoric uncertainty** is outcome variability that remains even if the model parameters were known. **Epistemic uncertainty** comes from limited knowledge, such as having too little training data or uncertainty about model parameters.

**Worked example:** Daily request volume varies with weather and random events. That unpredictable variation is aleatoric. If the model has only two weeks of history and the estimated seasonal pattern is uncertain, that lack of knowledge is epistemic.

More data can often reduce epistemic uncertainty when the data are representative. More data do not necessarily remove irreducible outcome noise. A change in the operating environment can make both kinds of uncertainty estimates unreliable.

**Practice:** Classify uncertainty from an unstable parameter estimate, a noisy measurement and an unexpected policy change. Explain why the third may be distribution shift rather than ordinary sampling noise.

**Guided practice:** Reproduce the worked example with a different set of small numbers. Write down your expected result before using the matching notebook, then compare the calculation and explain any difference.

**Knowledge check:** Define the main term in your own words. Which assumption makes this method appropriate, and what is one limitation?

## Lesson 9. Probability calibration

**Source basis:** [Guo et al. (2017)](references.md#guo-2017).


A classifier is **calibrated** when predictions made with probability near 0.8 correspond to events occurring about 80% of the time across comparable cases. Calibration concerns probability accuracy, not just ranking.

**Worked example:** A model gives 100 cases a predicted probability near 0.7. If about 70 of those cases experience the event, that group is approximately calibrated. If only 40 experience it, the model is overconfident in that range.

A **reliability diagram** groups predictions into bins and compares average predicted probability with observed event frequency. Bins with few observations have noisy estimates. Report bin counts and avoid treating a small sample as decisive.

**Practice:** Compare a model's calibration curve with the diagonal reference line. State whether probabilities are too high or too low in each region.

**Guided practice:** Reproduce the worked example with a different set of small numbers. Write down your expected result before using the matching notebook, then compare the calculation and explain any difference.

**Knowledge check:** Define the main term in your own words. Which assumption makes this method appropriate, and what is one limitation?

## Lesson 10. Proper scoring rules: log loss and Brier score

**Source basis:** [Brier (1950)](references.md#brier-1950); [Gneiting and Raftery (2007)](references.md#gneiting-raftery-2007).


A **scoring rule** assigns a numerical penalty to a probability forecast after the outcome is known. A **proper scoring rule** rewards honest probabilities in expectation when the forecaster's beliefs are correct.

For binary outcomes y in {0,1} and predicted probability p:
- Brier score = (p-y)^2.
- Log loss = -[y log(p)+(1-y)log(1-p)].

Lower scores are better. Log loss penalises confident wrong predictions heavily. Brier score is bounded between zero and one.

**Worked example:** If the true outcome is 1 and the model predicts 0.8, the Brier score is (0.8-1)^2=0.04 and log loss is -log(0.8)≈0.223. If it predicts 0.2, the Brier score is 0.64 and log loss is -log(0.2)≈1.609. The confident wrong forecast is penalised more.

**Practice:** Calculate both scores for y=0 and p=0.3. Explain why p=0 or p=1 needs numerical care for log loss.

**Guided practice:** Reproduce the worked example with a different set of small numbers. Write down your expected result before using the matching notebook, then compare the calculation and explain any difference.

**Knowledge check:** Define the main term in your own words. Which assumption makes this method appropriate, and what is one limitation?

## Lesson 11. Conformal prediction intervals

**Source basis:** [Shafer and Vovk (2008)](references.md#shafer-vovk-2008); [Romano et al. (2019)](references.md#romano-2019).


**Conformal prediction** is a framework for producing prediction sets or intervals with a finite-sample coverage guarantee under exchangeability, a condition that broadly means the calibration examples and future example are drawn in a comparable, order-independent way.

For regression, split conformal prediction uses separate training and calibration data. Fit a model on the training part. On the calibration part, calculate absolute residuals |y - prediction|. Choose a high quantile of these residuals and add/subtract it from a future point prediction.

For n calibration residuals and target miscoverage α, use the ordered residual at the one-based rank ceil((n+1)(1-α)). If that rank is greater than n, the required order statistic is +∞, so set q=+∞ and return an unbounded interval. Do not cap the rank at n: doing so creates an artificially finite interval and can break the finite-sample coverage guarantee. Otherwise, q is the residual at the stated rank and the interval is [prediction - q, prediction + q].

**Worked example:** Suppose sorted calibration residuals are [1, 1, 2, 2, 3, 4, 5, 6, 8]. For 80% target coverage, α=0.2 and rank=ceil(10×0.8)=8, so q=6. A prediction of 20 becomes [14,26].

The guarantee is marginal coverage under exchangeability, not guaranteed coverage for every subgroup or future distribution. A shift in the data can break the guarantee. Use a separate calibration set and do not tune repeatedly on the final test set.

**Practice:** Change α from 0.2 to 0.1. Explain why the interval should generally become wider.

**Guided practice:** Reproduce the worked example with a different set of small numbers. Write down your expected result before using the matching notebook, then compare the calculation and explain any difference.

**Knowledge check:** Define the main term in your own words. Which assumption makes this method appropriate, and what is one limitation?

## Lesson 12. Communicating uncertainty for decisions

**Source basis:** [Murphy (2022)](references.md#murphy-pml-2022); [Gneiting and Raftery (2007)](references.md#gneiting-raftery-2007); [Shafer and Vovk (2008)](references.md#shafer-vovk-2008).


An uncertainty estimate is useful only when its meaning is communicated accurately. State the target, population, time period, method, interval type, coverage or probability interpretation, assumptions and known limitations.

**Worked example:** "The model predicts 120 requests next week" hides uncertainty. A more informative statement is: "The point forecast is 120 requests; the 90% split-conformal prediction interval is 92 to 148 on a held-out synthetic evaluation. The interval's coverage relies on calibration and future cases being exchangeable; a major service change could invalidate it."

Do not turn a model interval into a guaranteed operational range. Pair probabilities with the decision threshold, the costs of false positives and false negatives, and a plan for monitoring.

**Practice:** Write a five-sentence uncertainty note for a decision-maker. Include what the model knows, what it does not know and what would trigger a reassessment.

**Guided practice:** Reproduce the worked example with a different set of small numbers. Write down your expected result before using the matching notebook, then compare the calculation and explain any difference.

**Knowledge check:** Define the main term in your own words. Which assumption makes this method appropriate, and what is one limitation?


## Further study

Continue with the [worked examples](worked-examples.md), [exercises and solutions](exercises-solutions.md), [case study](case-study.md), [assessment](assessment.md) and [portfolio project](project.md).

**References:** See the [module bibliography and lesson-to-source map](references.md) for verified publication details and topic-specific source links.

## Continue through the course

<div class="module-path-nav" markdown>

<div markdown>

<span class="path-label">PREVIOUS MODULE</span>

[Module 09: Ensemble Learning](../module-09/index.md)

</div>

<div markdown>

<span class="path-label">MODULE OVERVIEW</span>

[Module 10 overview](index.md)

</div>

</div>

