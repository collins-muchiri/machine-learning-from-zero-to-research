# Module 10 worked examples\n\n## Complete worked walkthroughs

Each example shows the reasoning before the calculation. Use the matching notebook after you can reproduce the hand calculation.

## Example 1. Estimate a Bernoulli probability with maximum likelihood

**Question:** In 10 independent service cases, 7 were completed on the first attempt. Estimate the common success probability p using maximum likelihood.

**Step 1: Identify the model.** Each case has two possible outcomes: success or failure. Represent success as 1 and failure as 0. The Bernoulli model assumes the cases are independent and share one success probability p.

**Step 2: Count outcomes.** There are s=7 successes and f=3 failures.

**Step 3: Write the likelihood.** Ignoring the binomial coefficient, which does not depend on p, L(p)=p^7(1-p)^3.

**Step 4: Take the logarithm.** ℓ(p)=7 log(p)+3 log(1-p).

**Step 5: Differentiate and solve.** dℓ/dp=7/p-3/(1-p)=0. Therefore 7(1-p)=3p, so 7=10p and p-hat=0.7.

**Interpretation:** The MLE is 70%. It is an estimate from this sample, not certainty about the long-run rate.

## Example 2. Update a Beta prior

**Question:** Start with Beta(2,2). After observing 7 successes and 3 failures, find the posterior mean.

**Step 1:** The Beta prior parameters are a=2 and b=2.

**Step 2:** Add successes to a and failures to b. The posterior is Beta(2+7,2+3)=Beta(9,5).

**Step 3:** The mean of Beta(a,b) is a/(a+b). Therefore the posterior mean is 9/14≈0.643.

**Interpretation:** The posterior mean is lower than the sample proportion 0.7 because the prior contributes balanced prior information. The prior's influence becomes relatively smaller as more observations accumulate.

## Example 3. Calculate Brier score and log loss

**Question:** The outcome is y=1 and a model predicts p=0.8.

Brier score: (p-y)^2=(0.8-1)^2=(-0.2)^2=0.04.

Log loss: -[y log(p)+(1-y)log(1-p)]=-log(0.8)≈0.223.

**Interpretation:** Both scores reward a high probability for the event that occurred. A wrong confident prediction receives a larger penalty.

## Example 4. Construct a split conformal interval

**Question:** Sorted absolute calibration residuals are [1,1,2,2,3,4,5,6,8]. Construct an 80% interval for a point prediction of 20.

**Step 1:** Set α=1-0.80=0.20.

**Step 2:** There are n=9 residuals. The rank is ceil((n+1)(1-α))=ceil(10×0.8)=8.

**Step 3:** The eighth ordered residual is q=6.

**Step 4:** Add and subtract q from the point prediction. The interval is [20-6,20+6]=[14,26].

**Interpretation:** Under exchangeability, the procedure targets at least 80% marginal coverage. It does not promise that every subgroup has 80% coverage.

## Example 5. Separate parameter and outcome uncertainty

A posterior distribution may place most of its mass near a success probability of 0.64. That spread represents uncertainty about the parameter. Even if p were known exactly to be 0.64, the next Bernoulli outcome could still be either zero or one. That remaining outcome variation is aleatoric. The predictive distribution combines both sources.
