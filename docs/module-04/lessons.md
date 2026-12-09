# Module 04 lessons: Probability and Statistics

> **New to this material?** Start with the [Beginner learning guide](../beginner-learning-guide.md) for help with mathematical notation, formulas, technical vocabulary and code examples.

This guide develops probability and statistical reasoning for machine learning. Work through the ideas in order, complete the calculations by hand before using code, and interpret every result in the context of the question being asked.

**Study sequence:** Lessons 1–6 build probability models and random-variable reasoning. Lessons 7–9 explain sampling and frequentist inference. Lesson 10 introduces likelihood and Bayesian updating. Lessons 11–12 address interpretation, bias and the reliability of statistical conclusions.

**Companion notebooks:** [10 Probability Fundamentals](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/10_probability_fundamentals.ipynb), [11 Distributions, Sampling and Inference](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/11_distributions_sampling_inference.ipynb), and [12 Bayesian Probabilistic Modelling Project](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/12_bayesian_probabilistic_modeling_project.ipynb).


## Visual roadmap

Use this map to see how the module's ideas connect. Read the explanation, trace the example, run the linked practical, attempt the questions, and record one limitation before moving on.

~~~mermaid
flowchart TD
 A[Define population and question] --> B[Specify probability model]
 B --> C[Observe sample data]
 C --> D[Calculate likelihood and uncertainty]
 D --> E[Check assumptions and sensitivity]
 E --> F[Communicate estimate and uncertainty]
~~~

![Binomial probability mass function for ten independent trials with a 0.30 success probability.](../assets/learning/module-04-binomial-distribution.svg)

*The distribution shows uncertainty across possible counts. Its expected value is three, but other outcomes remain possible.*

**Follow-up materials:** [Worked examples](worked-examples.md) | [Exercises and solutions](exercises-solutions.md) | [Case study](case-study.md) | [Assessment](assessment.md) | [Project brief](project.md)  
**Practical notebooks:** [Notebook 1](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/10_probability_fundamentals.ipynb) | [Notebook 2](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/11_distributions_sampling_inference.ipynb) | [Notebook 3](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/12_bayesian_probabilistic_modeling_project.ipynb)


## Lesson 1: Events, sample spaces and probability axioms

**Source basis:** [Wasserman (2004)](references.md#wasserman-all-statistics); [NIST/SEMATECH e-Handbook](references.md#nist-stat-handbook).


### Learning objectives
- Define a random experiment, outcome, sample space and event.
- Apply non-negativity, normalisation and additivity.
- Use complements and unions to calculate event probabilities.

### Concept and intuition
A probability model describes uncertainty about outcomes before they are observed. The sample space contains all possible outcomes. An event is a subset of that space. A valid probability assigns each event a value between zero and one, assigns probability one to the full sample space, and adds probabilities for mutually exclusive events.

For an event A, the complement rule is P(Aᶜ) = 1 − P(A). For two events, the general addition rule is P(A ∪ B) = P(A) + P(B) − P(A ∩ B). The intersection term prevents double counting.

### Worked example
A service desk classifies every request as urgent or routine. If the categories are exhaustive and mutually exclusive, and P(urgent) = 0.18, then P(routine) = 1 − 0.18 = 0.82. If a request can be both urgent and escalated, those labels are not mutually exclusive; their overlap must be represented.

### Guided practice
Define a sample space for a two-stage referral process: a case is received, then completed or not completed. Draw a tree diagram and identify the events "completed", "not completed" and "received and completed". Check that the terminal outcome probabilities sum to one.

### Knowledge check
1. Can the probability of an event be 1.2? Why?
2. When is P(A ∪ B) equal to P(A) + P(B)?
3. Explain why two overlapping categories cannot be added without accounting for their intersection.

## Lesson 2: Conditional probability and Bayes' theorem

**Source basis:** [Wasserman (2004)](references.md#wasserman-all-statistics).


### Learning objectives
- Calculate conditional probability and use the multiplication rule.
- Apply the law of total probability.
- Use Bayes' theorem to update a prior probability with evidence.

### Concept and intuition
Conditional probability changes the reference population. P(A | B) asks how likely A is among cases where B is known to have occurred. It is not generally equal to P(B | A). Bayes' theorem reverses the conditioning by combining a prior probability with the likelihood of observed evidence.

P(A | B) = P(A ∩ B) / P(B), provided P(B) > 0.

P(H | E) = P(E | H)P(H) / P(E).

A low base rate can make a positive test result less conclusive than sensitivity alone suggests.

### Worked example
Suppose a hypothetical screening event has a 2% base rate. A test has 90% sensitivity and 95% specificity. In 10,000 cases, about 200 are positive cases and 9,800 are negative cases. The test identifies 180 true positives and produces 490 false positives. The positive predictive value is 180 / (180 + 490), approximately 26.9%. The result depends on the base rate as well as test accuracy.

### Guided practice
Create the four cells of a confusion table for a hypothetical screening programme. Calculate sensitivity, specificity and positive predictive value separately. Change the base rate while keeping sensitivity and specificity fixed, then explain what happens to predictive value.

### Knowledge check
1. Why are P(A | B) and P(B | A) usually different?
2. Which quantities make up Bayes' theorem?
3. Why should a screening decision not be based on sensitivity alone?

## Lesson 3: Independence and dependence

**Source basis:** [Wasserman (2004)](references.md#wasserman-all-statistics).


### Learning objectives
- Distinguish independence from mutual exclusivity.
- Test independence using joint and marginal probabilities.
- Explain conditional independence and identify plausible common causes.

### Concept and intuition
Events A and B are independent when P(A ∩ B) = P(A)P(B). Equivalently, learning that B occurred does not change the probability of A, where the conditional probability is defined. Mutually exclusive events cannot occur together. If both have positive probability, they are not independent because observing one rules out the other.

In applied data, variables may be associated because of a common cause. For example, severe weather may affect both road access and service delays. A correlation between road access and delays does not by itself show that one variable directly causes the other.

### Worked example
Suppose P(A) = 0.4, P(B) = 0.5 and P(A ∩ B) = 0.2. Since 0.4 × 0.5 = 0.2, the events satisfy the independence condition. If the intersection were 0.3, they would be dependent.

### Guided practice
Draw a directed acyclic graph connecting rainfall, road disruption, travel time and delayed delivery. Identify a plausible common cause and explain what additional data would help investigate the relationship.

### Knowledge check
1. Can two events be both mutually exclusive and independent if both have positive probability?
2. What probability equality defines independence?
3. Give an example of a common cause that could create an observed association.

## Lesson 4: Random variables and common distributions

**Source basis:** [Wasserman (2004)](references.md#wasserman-all-statistics); [NIST/SEMATECH e-Handbook](references.md#nist-stat-handbook).


### Learning objectives
- Distinguish discrete and continuous random variables.
- Interpret probability mass functions, probability density functions and cumulative distribution functions.
- Select a distribution based on the process that generated the data.

### Concept and intuition
A random variable maps outcomes to numbers. A discrete variable takes countable values; a continuous variable can take values over an interval. A probability mass function assigns probabilities to discrete outcomes. A probability density describes relative concentration for a continuous variable; probabilities are areas under the density. A cumulative distribution function gives P(X ≤ x).

Common models include:
- **Bernoulli:** one binary outcome.
- **Binomial:** number of successes in a fixed number of independent trials with a common probability.
- **Poisson:** event count over a fixed exposure under a constant-rate approximation.
- **Normal:** continuous symmetric distribution used for some measurement processes and sampling approximations.
- **Exponential:** waiting time between events in a constant-rate Poisson process.
- **Uniform:** constant density over a specified bounded interval.

These are modelling assumptions, not labels to assign only because a histogram looks familiar.

### Worked example
If a call centre receives an average of four independent calls per hour under a constant-rate approximation, a Poisson model with λ = 4 may be a starting point for the number of calls in an hour. The model should be questioned if arrivals cluster, the rate changes sharply by time of day or service capacity affects observed arrivals.

### Guided practice
Choose a variable from a service-delivery setting, state whether it is discrete or continuous, propose a plausible distribution and list the assumptions. Simulate 1,000 observations and compare the sample mean and variance with the model's theoretical values.

### Knowledge check
1. Why is a Poisson distribution suitable for counts rather than continuous measurements?
2. What is the difference between a probability density and a probability?
3. Which assumptions should be checked before using a binomial model?

## Lesson 5: Expectation, variance and covariance

**Source basis:** [Wasserman (2004)](references.md#wasserman-all-statistics); [NIST/SEMATECH e-Handbook](references.md#nist-stat-handbook).


### Learning objectives
- Calculate and interpret expected value and variance.
- Distinguish variance from standard deviation.
- Interpret covariance and correlation without making causal claims.

### Concept and intuition
The expected value is a probability-weighted long-run average. Variance measures the expected squared distance from that mean. Standard deviation is the square root of variance and is expressed in the original units. Covariance describes how two variables vary together, but its magnitude depends on their units. Correlation standardises covariance and ranges from −1 to 1.

For a discrete variable, E[X] = Σ x p(x) and Var(X) = E[X²] − E[X]².

### Worked example
Let X take values 0, 1 and 2 with probabilities 0.2, 0.5 and 0.3. Then E[X] = 0(0.2) + 1(0.5) + 2(0.3) = 1.1. Also E[X²] = 0 + 0.5 + 1.2 = 1.7, so Var(X) = 1.7 − 1.1² = 0.49. The standard deviation is 0.7.

### Guided practice
Compare two service centres with the same average daily demand but different variability. Use a simulation to show why staffing based only on the mean may lead to different service levels.

### Knowledge check
1. Why is standard deviation easier to communicate than variance in many applied settings?
2. Can correlation be close to zero when a strong nonlinear relationship exists?
3. Does positive covariance prove that one variable causes another?

## Lesson 6: Joint, marginal and conditional distributions

**Source basis:** [Wasserman (2004)](references.md#wasserman-all-statistics).


### Learning objectives
- Obtain marginal probabilities from a joint distribution.
- Calculate conditional probabilities from a joint table.
- Assess whether variables appear independent under a probability model.

### Concept and intuition
A joint distribution describes two or more variables together. Marginal probabilities are obtained by summing or integrating over the other variables. Conditional distributions describe one variable after another is known. Independence holds when the joint distribution factorises into the product of the marginals.

For discrete variables, p_X(x) = Σ_y p(x,y) and p(y | x) = p(x,y) / p_X(x), provided p_X(x) > 0.

### Worked example
A hypothetical table records 100 referrals. Among 40 urgent cases, 32 are completed and 8 are not. Among 60 routine cases, 18 are completed and 42 are not. The overall completion rate is 50/100 = 0.50. The completion rate among urgent cases is 32/40 = 0.80; among routine cases it is 18/60 = 0.30. These are conditional rates, not causal effects.

### Guided practice
Recreate the table in pandas, calculate row and column totals, then calculate marginal and conditional probabilities. Check whether the completion outcome is independent of the urgency classification.

### Knowledge check
1. Which operation produces a marginal distribution?
2. What denominator is used for P(completion | urgent)?
3. Why does a difference in conditional rates not establish a causal effect?

## Lesson 7: Sampling, estimators and sampling distributions

**Source basis:** [Wasserman (2004)](references.md#wasserman-all-statistics); [NIST/SEMATECH e-Handbook](references.md#nist-stat-handbook).


### Learning objectives
- Distinguish a population parameter from a sample statistic.
- Explain bias, variance, consistency and standard error.
- Describe how a sampling distribution is generated.

### Concept and intuition
A population parameter describes a target population or data-generating process. A statistic is computed from observed data and estimates a parameter. An estimator's bias is its expected difference from the target parameter across repeated samples. Its variance describes how much the estimate changes between samples. The standard error is the standard deviation of an estimator's sampling distribution.

For an independent, identically distributed sample with finite variance, the standard error of the sample mean is estimated by s / √n, where s estimates the common population standard deviation. The formula assumes a sampling design that supports this calculation; it does not repair selection bias, clustering or dependence between observations.

### Worked example
A programme wants to estimate mean waiting time across all service points. A sample drawn only from the busiest urban site may contain many observations but still fail to represent rural sites. A large sample reduces random sampling variability only under a suitable sampling design; it does not automatically remove selection bias.

### Guided practice
Generate a synthetic population with different waiting-time distributions across three sites. Draw repeated random samples and compare the sample means with the population mean. Repeat using a sample drawn only from one site and explain the bias.

### Knowledge check
1. What does a standard error measure?
2. Can an estimator have low variance and still be biased?
3. Why does increasing sample size not automatically make a convenience sample representative?

## Lesson 8: Law of Large Numbers and Central Limit Theorem

**Source basis:** [Wasserman (2004)](references.md#wasserman-all-statistics); [NIST/SEMATECH e-Handbook](references.md#nist-stat-handbook).


### Learning objectives
- Explain the Law of Large Numbers and the Central Limit Theorem.
- State why independence and finite-variance assumptions matter.
- Distinguish convergence of sample averages from representativeness of the data.

### Concept and intuition
For an independent, identically distributed sequence with a finite expected value, the Law of Large Numbers states that the sample average converges to that expectation under the standard theorem. For independent, identically distributed observations with finite variance, the classical Central Limit Theorem states that the standardised sample mean approaches a standard normal distribution as sample size increases. These are statements about repeated sampling from a specified process. They do not correct measurement error, selection bias, missing-not-at-random data or dependence that violates the assumptions.

### Worked example
A sample mean from a small sample can vary considerably between repetitions. As sample size increases, the distribution of sample means usually becomes more concentrated around the population mean. The distribution of the raw observations does not need to become normal for a central-limit approximation to be useful.

### Guided practice
Use NumPy to draw repeated samples at n = 5, 30, 100 and 500 from a skewed synthetic population. Plot the sample means for each n. Record how the centre and spread change. Repeat with dependent observations and discuss why the usual interpretation may fail.

### Knowledge check
1. What converges under the Law of Large Numbers?
2. Does the Central Limit Theorem say that the population data become normally distributed?
3. Name two data problems that neither theorem automatically fixes.

## Lesson 9: Confidence intervals and hypothesis testing

**Source basis:** [Wasserman (2004)](references.md#wasserman-all-statistics); [NIST/SEMATECH e-Handbook](references.md#nist-stat-handbook).


### Learning objectives
- Construct and interpret a confidence interval for a mean.
- Formulate null and alternative hypotheses.
- Interpret a p-value and distinguish Type I and Type II errors.
- Report effect estimates and uncertainty, not only statistical significance.

### Concept and intuition
A confidence interval is produced by a procedure with a stated long-run coverage under its assumptions. A 95% confidence procedure captures the fixed parameter in 95% of repeated samples in the long run. A p-value is calculated under the null model: it is the probability of obtaining a test statistic at least as extreme as the observed one. It is not the probability that the null hypothesis is true.

Type I error rejects a true null hypothesis. Type II error fails to reject a false null hypothesis. Practical importance depends on effect size, uncertainty and consequences, not only a threshold such as 0.05.

### Worked example
Suppose a random sample of waiting times has mean 42 minutes, sample standard deviation 15 minutes and n = 36 observations. The estimated standard error is 15 / √36 = 2.5 minutes. Under a normal-population model, a two-sided t-based 95% interval uses the t critical value with 35 degrees of freedom, multiplied by 2.5 and added to or subtracted from 42. For non-normal populations, treat this as an approximation only when the sample size and sampling conditions justify it. Report the interval in minutes and state the assumptions.

### Guided practice
Use SciPy to calculate a t interval for a provided sample. State the null and alternative hypotheses before running a test. Report the estimated difference, confidence interval, test statistic and p-value. Explain whether the result is operationally important.

```python
import numpy as np
from scipy import stats

waiting_minutes = np.array([34, 38, 41, 44, 47, 39, 42, 45, 36, 40])
mean = waiting_minutes.mean()
standard_error = stats.sem(waiting_minutes)
interval = stats.t.interval(
    confidence=0.95,
    df=len(waiting_minutes) - 1,
    loc=mean,
    scale=standard_error,
)
print({"mean": mean, "95_percent_interval": interval})
```

### Knowledge check
1. What does 95% long-run coverage mean?
2. Why is a p-value not the probability that the null is true?
3. Why should an effect estimate accompany a test result?

## Lesson 10: Likelihood, maximum likelihood and Bayesian inference

**Source basis:** [Wasserman (2004)](references.md#wasserman-all-statistics).


### Learning objectives
- Interpret likelihood as a function of parameters given observed data.
- Explain maximum likelihood estimation.
- Update a conjugate prior using observed evidence.
- Distinguish confidence intervals from credible intervals.

### Concept and intuition
A likelihood evaluates how compatible different parameter values are with observed data under a specified model. A maximum likelihood estimate selects the parameter value that maximises that function. Bayesian inference combines a prior distribution with the likelihood to produce a posterior distribution.

For n independent Bernoulli trials with a common success probability p and k observed successes, the likelihood is proportional to p^k(1 − p)^(n−k). A Beta(a,b) prior is conjugate for this model and gives a Beta(a+k,b+n−k) posterior.

### Worked example
Start with a Beta(2,2) prior for a completion probability. Observe 7 completed cases out of 10. The posterior is Beta(9,5), with mean 9/(9+5), approximately 0.643. The prior contributes two pseudo-counts to each outcome under this conjugate model. The posterior remains conditional on the prior and likelihood assumptions.

### Guided practice
Calculate a Beta-Binomial update by hand and verify it in the companion Bayesian notebook. Change the prior, retain the same observed data and compare posterior means and intervals. Explain how prior information affects the result.

### Knowledge check
1. What is maximised in maximum likelihood estimation?
2. Which parameters change when a Beta prior is updated with Bernoulli data?
3. What probability statement does a Bayesian credible interval make under the posterior model?

## Lesson 11: Correlation, confounding and uncertainty

**Source basis:** [Wasserman (2004)](references.md#wasserman-all-statistics); [NIST/SEMATECH e-Handbook](references.md#nist-stat-handbook).


### Learning objectives
- Explain why association is not the same as causation.
- Identify confounding, selection bias and measurement error.
- Interpret correlation in relation to variable types and study design.

### Concept and intuition
Correlation measures the strength and direction of a particular form of association. Pearson correlation captures linear association and can be sensitive to outliers. A confounder is a common cause of an exposure and outcome that can distort their observed association. Selection into a dataset can also introduce bias. Conditioning on a collider may create an association that was not present in the source population.

Statistical adjustment is not a universal remedy. It depends on whether the relevant variables were measured correctly and whether the adjustment set is justified by a causal model.

### Worked example
A dataset shows that programme participants with higher training attendance have better service outcomes. Baseline staffing, site capacity and case complexity could influence both attendance and outcomes. Without a suitable study design and justified assumptions, the association should not be reported as the causal effect of training.

### Guided practice
Draw a causal diagram for training attendance, baseline capacity, case complexity and service outcome. Identify possible confounders and a plausible selection mechanism. Write one sentence that describes the observed association and a separate sentence describing what cannot be concluded.

### Knowledge check
1. What makes a variable a confounder?
2. Why can conditioning on a collider introduce bias?
3. What is the difference between an observed association and an identified causal effect?

## Lesson 12: Multiple comparisons and statistical power

**Source basis:** [NIST/SEMATECH e-Handbook](references.md#nist-stat-handbook); [Benjamini and Hochberg (1995)](references.md#benjamini-hochberg-1995); [Benjamini and Yekutieli (2001)](references.md#benjamini-yekutieli-2001); [Cohen (1988)](references.md#cohen-power-1988).


### Learning objectives
- Explain family-wise error and false discovery rate.
- Apply a Bonferroni adjustment.
- Define statistical power and identify the factors that affect it.
- Explain why a non-significant result is not proof of no effect.

### Concept and intuition
When many hypotheses are tested, the chance of at least one false positive can increase. Bonferroni controls family-wise error by comparing each p-value with α/m, where m is the number of tests; this union-bound guarantee does not require independence. The original Benjamini–Hochberg step-up procedure controls the false discovery rate under independent test statistics. Benjamini–Yekutieli establish control under positive regression dependency and provide a conservative modification for more general dependency structures. State the dependence assumptions when choosing an FDR procedure.

Power is the probability of rejecting a specified null when a particular alternative is true. It depends on effect size, variability, sample size, significance threshold and study design. Power calculations should be based on a meaningful target effect, not a desired significant result.

### Worked example
A team tests five outcomes and chooses a family-wise significance level of 0.05. A Bonferroni threshold is 0.05/5 = 0.01 for each test. This is conservative, but it makes the family-wise error target explicit. A result with p = 0.03 would not pass this threshold, even though it would pass an unadjusted 0.05 threshold.

### Guided practice
Create a small vector of hypothetical p-values. Compare unadjusted decisions with Bonferroni-adjusted decisions. Then vary sample size and effect size in a simulation to show how power changes. Record the assumptions behind the simulation.

### Knowledge check
1. What error rate does Bonferroni aim to control?
2. How does the number of tests affect the multiple-comparison problem?
3. Why does a non-significant result not establish that an effect is exactly zero?

## Lesson completion checklist

- [ ] I can define the probability model and assumptions for a problem.
- [ ] I can calculate conditional probabilities and explain Bayes' theorem.
- [ ] I can select and critique a probability distribution.
- [ ] I can interpret expectation, variance, covariance and sampling error.
- [ ] I can explain confidence intervals, p-values and Bayesian credible intervals accurately.
- [ ] I can identify confounding and multiple-testing risks.
- [ ] I can reproduce the probability, inference and Bayesian notebook results.
- [ ] I can communicate uncertainty without overstating the evidence.

**References:** See the [module bibliography and lesson-to-source map](references.md) for verified publication details and topic-specific source links.

## Continue through the course

<div class="module-path-nav" markdown>

<div markdown>

<span class="path-label">PREVIOUS MODULE</span>

[Module 03: Calculus and Optimisation Foundations](../module-03/index.md)

</div>

<div markdown>

<span class="path-label">NEXT MODULE</span>

[Module 05: Data Science and Scientific Computing](../module-05/index.md)

</div>

</div>
