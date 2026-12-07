# Module 04 exercises and solutions

Try each exercise before opening the solution. Use the notebooks to verify numerical results.

## Exercise 1: Probability rules

A case review classifies records as urgent with probability 0.2. What is the probability that a randomly selected record is not urgent?

**Solution:** 1-0.2=0.8, provided urgent and not urgent are exhaustive categories.

## Exercise 2: Bayes' theorem

Use the screening example in the worked examples. Calculate the positive predictive value.

**Solution:** P(+)=0.90(0.02)+0.05(0.98)=0.067. Therefore P(D|+)=0.018/0.067≈0.269.

## Exercise 3: Distribution selection

Choose a plausible starting distribution for (a) the number of requests in a day, (b) whether one referral is completed, and (c) waiting time between arrivals.

**Solution:** Poisson count, Bernoulli outcome and Exponential waiting time are plausible starting models under their respective assumptions. They are not universal defaults. Check exposure, dependence, changing rates and observed dispersion.

## Exercise 4: Expected value

A Bernoulli outcome has probability 0.7. Calculate its expectation and variance.

**Solution:** E[X]=0.7; Var(X)=0.7(0.3)=0.21.

## Exercise 5: Sampling distribution

Why does the standard error of a sample mean decrease as sample size grows for independent observations with finite variance?

**Solution:** Var(x-bar)=sigma²/n, so the standard error is sigma/sqrt(n). This result depends on the sampling assumptions and does not repair selection bias.

## Exercise 6: Hypothesis testing

A test returns p=0.03. Give a correct interpretation.

**Solution:** If the null hypothesis and test assumptions were true, the probability of observing a test statistic at least as extreme as the one obtained is 3%. It is not a 3% probability that the null is true.

## Exercise 7: Beta-Binomial update

A Beta(3,3) prior is updated with 14 successes in 20 trials. Find the posterior.

**Solution:** Beta(3+14,3+6)=Beta(17,9).

## Exercise 8: Gamma-Poisson update

A Gamma(1.5,0.5) prior in shape-rate form is updated with counts [3,4,2,5]. Find the posterior.

**Solution:** The sum is 14 and there are 4 observations, so the posterior is Gamma(15.5,4.5).

## Exercise 9: Correlation and causation

A dataset shows that teams with more training sessions have higher completion rates. Why is a causal conclusion not justified from this association alone?

**Solution:** Team capacity, staffing, case complexity, management quality or selection into training may influence both training exposure and completion. A causal design and defensible assumptions are needed.

## Exercise 10: Multiple comparisons

A team tests 20 independent null hypotheses at alpha=0.05 without adjustment. What is the probability of at least one false positive if all nulls are true?

**Solution:** 1-(1-0.05)^20≈0.642. This illustrates family-wise error inflation. Independence is an assumption in this calculation.

## Reflection

Write a short analysis that states the target population, sampling process, estimand, model assumptions, uncertainty interval, practical effect and at least two limitations.
