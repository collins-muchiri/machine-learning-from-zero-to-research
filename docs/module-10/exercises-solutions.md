# Module 10 exercises and solutions

Try each question before opening its solution. The exercises progress from recall to applied reasoning.

## Exercises

### A. Probability and likelihood

1. A discrete variable X has P(X=0)=0.1, P(X=1)=0.6 and P(X=2)=0.3. Calculate E[X].
2. A sample has 8 successes and 2 failures. Write the Bernoulli likelihood, ignoring the binomial coefficient.
3. Explain why likelihood is not the probability that a parameter is true.

### B. Estimation and Bayesian updating

4. Calculate the Bernoulli MLE when 18 of 30 cases succeed.
5. A Beta(1,1) prior is updated with 4 successes and 6 failures. Give the posterior distribution and mean.
6. Explain why a posterior mean and an MLE can differ.

### C. Predictive uncertainty and evaluation

7. Explain the difference between a 95% confidence interval and a 95% credible interval.
8. A binary event occurs (y=1) and the model predicts p=0.3. Calculate the Brier score and log loss.
9. A model predicts 0.8 for 50 cases, but the event occurs in 25. What calibration concern does this suggest?
10. Sorted calibration residuals are [1,2,2,3,4,5,6,7,9]. Find the split-conformal residual threshold for 80% target coverage.

### D. Applied reasoning

11. Give one example each of aleatoric and epistemic uncertainty in a service-demand forecast.
12. Name two ways a distribution shift could undermine a conformal prediction interval.
13. Write a short uncertainty statement for a forecast. Include interval type, target, assumptions and a limitation.

## Solutions

1. E[X]=0(0.1)+1(0.6)+2(0.3)=1.2.
2. L(p)=p^8(1-p)^2.
3. Likelihood compares how compatible observed data are with parameter values. A posterior probability for a parameter requires a prior and Bayes' rule.
4. p-hat=18/30=0.6.
5. Posterior Beta(1+4,1+6)=Beta(5,7). Its mean is 5/(5+7)=5/12≈0.417.
6. MLE uses the likelihood alone. A Bayesian posterior also incorporates the prior and can be summarised by its mean, median or another statistic.
7. A confidence interval is evaluated by long-run coverage of a repeated-sampling procedure for a fixed parameter. A credible interval contains the stated posterior probability for the parameter, conditional on the model and prior.
8. Brier=(0.3-1)^2=0.49. Log loss=-log(0.3)≈1.204.
9. The forecast appears overconfident: an average prediction of 0.8 corresponds to an observed frequency of 0.5 in this group. Check sample size and uncertainty before drawing a firm conclusion.
10. n=9, α=0.2, rank=ceil(10×0.8)=8. The eighth residual is 7, so q=7.
11. Aleatoric: random daily variation in incoming requests. Epistemic: uncertain seasonal pattern because only a few weeks of observations are available.
12. A changed population or process can make future cases unlike calibration cases. A changed relationship between features and outcomes can also invalidate the residual distribution.
13. Answers vary. A strong answer names the target and time period, states the interval type and level, explains the data or exchangeability assumption, and flags relevant shifts or subgroup limitations.
