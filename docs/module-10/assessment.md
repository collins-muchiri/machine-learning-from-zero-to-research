# Module 10 assessment

## Part A. Knowledge quiz (30 points)

Choose the best answer. Each question is worth 3 points.

1. A likelihood describes:
   - A. The probability that a parameter is true
   - B. How compatible observed data are with a proposed parameter value
   - C. The probability of every possible dataset under all models
   - D. The model's training accuracy

2. For 12 successes in 20 Bernoulli trials, the MLE of p is:
   - A. 0.20
   - B. 0.40
   - C. 0.60
   - D. 0.80

3. With a Beta(a,b) prior and s successes plus f failures, the posterior is:
   - A. Beta(a+s,b+f)
   - B. Beta(a+f,b+s)
   - C. Normal(a+s,b+f)
   - D. Binomial(a,b)

4. A posterior predictive distribution describes:
   - A. Only the prior parameter
   - B. A future observation after accounting for parameter uncertainty
   - C. Only the training residuals
   - D. The fixed unknown parameter with no uncertainty

5. A 95% frequentist confidence interval is best described as:
   - A. A 95% probability that the fixed parameter lies in this realised interval
   - B. A procedure that covers the fixed parameter in about 95% of repeated samples under its assumptions
   - C. A prediction range for 95% of future observations
   - D. A range containing 95% of training data

6. Aleatoric uncertainty is:
   - A. Uncertainty from limited knowledge only
   - B. Outcome variability that remains even if model parameters were known
   - C. Always removed by collecting more data
   - D. The same as data leakage

7. A calibrated group of predictions near 0.7 should have:
   - A. About 7% observed events
   - B. About 30% observed events
   - C. About 70% observed events
   - D. Exactly 100% observed events

8. For a correct binary outcome y=1 and prediction p=0.8, the Brier score is:
   - A. 0.04
   - B. 0.20
   - C. 0.64
   - D. 0.80

9. Split conformal prediction relies on which key condition for its usual marginal coverage guarantee?
   - A. Every model is linear
   - B. Calibration and future examples are exchangeable
   - C. Training error is zero
   - D. The target is normally distributed

10. A distribution shift can:
   - A. Guarantee narrower intervals
   - B. Make historical calibration unreliable for future cases
   - C. Prove the model is causal
   - D. Eliminate aleatoric uncertainty

## Part B. Short-answer questions (20 points)

11. Explain the difference between a likelihood and a posterior distribution. (5)
12. Explain the difference between a credible interval and a prediction interval. (5)
13. Give one example each of aleatoric and epistemic uncertainty. (5)
14. Explain why feature importance or predictive probability is not causal evidence. (5)

## Part C. Practical assessment (30 points)

Use one of the supplied notebooks or the module project data.

- Estimate a Bernoulli probability using MLE. (5)
- Update a Beta prior and interpret the posterior mean. (5)
- Calculate Brier score and log loss for a set of predictions. (5)
- Produce a prediction interval and calculate empirical coverage. (5)
- Compare at least two models or interval methods on held-out data. (5)
- Explain one assumption and one failure mode. (5)

## Part D. Communication memo (20 points)

Write a one-page memo for a non-technical decision-maker. Include the target and horizon, point estimate, interval type and level, validation evidence, operational implication, assumptions and limitations.

## Marking rubric

| Criterion | Strong (80–100%) | Developing (50–79%) | Needs revision (0–49%) |
|---|---|---|---|
| Statistical reasoning | Correctly distinguishes likelihood, posterior and interval types | Mostly correct with minor ambiguity | Confuses core quantities |
| Computation | Reproducible calculations and validated code | Small errors or incomplete checks | Results cannot be reproduced |
| Evaluation | Reports calibration, coverage and width | Reports some metrics without full interpretation | Uses training fit as evidence |
| Communication | Clear uncertainty statement and limitations | Understandable but missing context | Overstates certainty or causality |

**Pass guidance:** 70/100 overall, with at least half the points in the practical section. Revisit the relevant lesson and repeat any calculation you could not explain.
