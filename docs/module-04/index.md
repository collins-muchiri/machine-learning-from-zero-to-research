# Module 04: Probability and Statistics

> **New to this material?** Start with the [Beginner learning guide](../beginner-learning-guide.md) for help with mathematical notation, formulas, technical vocabulary and code examples.

> **Visual revision:** [Open the course gallery](../visual-learning-gallery.md) for a labelled chart, concept prompt and revision questions linked to this module.


**Stage:** Mathematical foundations  
**Suggested duration:** 3–4 weeks | **Study effort:** 30–40 hours  
**Level:** Beginner to advanced  
**Prerequisites:** Algebra, Python and the linear algebra foundations in Modules 01–02. Calculus from Module 03 is recommended.

## Purpose

Machine learning systems operate under uncertainty. Data are samples rather than complete descriptions of a population, measurements contain variation, and model predictions are not guarantees. Probability provides a formal language for uncertainty; statistics provides tools for learning from data and communicating the strength and limits of evidence.

This module moves from events and probability rules to random variables, distributions, sampling, statistical inference, likelihood and Bayesian updating. It uses public-service and humanitarian-style examples such as weekly service requests, referral completion and resource demand. All supplied data are synthetic and must not be interpreted as evidence about a real programme or population.

## Learning outcomes

By the end of the module, learners will be able to:

1. Define sample spaces, events and probability models and apply the probability axioms.
2. Calculate conditional probabilities, use Bayes' theorem and distinguish independence from mutual exclusivity.
3. Identify discrete and continuous random variables and select appropriate probability distributions.
4. Calculate and interpret expectation, variance, covariance and correlation.
5. Work with joint, marginal and conditional distributions.
6. Explain sampling variability, estimators, standard errors, the Law of Large Numbers and the Central Limit Theorem.
7. Construct and interpret confidence intervals and conduct basic hypothesis tests.
8. Explain likelihood and maximum likelihood estimation.
9. Update Beta-Binomial and Gamma-Poisson models and interpret posterior distributions.
10. Distinguish confidence intervals, credible intervals, p-values and posterior probabilities.
11. Identify confounding, selection bias, multiple-comparison risks and low statistical power.
12. Communicate statistical results with assumptions, uncertainty and limitations.

## Connection to previous modules

| Prior module | Connection |
|---|---|
| 00: Problem framing and evaluation | Define the target population, estimand, evidence and limitations |
| 01: Python and data workflows | Use NumPy, pandas, visualisation and tests to analyse samples |
| 02: Linear algebra | Use vectors, covariance matrices and matrix representations |
| 03: Calculus and optimisation | Connect likelihood to objectives and understand parameter estimation |

## Lesson sequence

| Lesson | Core concepts | Practical question |
|---|---|---|
| 1. Events and probability axioms | Outcomes, sample spaces, events, complements, unions | What is the probability that a randomly selected service request is urgent? |
| 2. Conditional probability and Bayes' theorem | Conditional probability, total probability, Bayes' rule, base rates | How should a screening result change an initial risk estimate? |
| 3. Independence and dependence | Independence, mutual exclusivity, conditional independence | Are two service disruptions independent? |
| 4. Random variables and distributions | PMF, PDF, CDF, Bernoulli, Binomial, Poisson, Uniform, Normal, Exponential | Which distribution can represent arrivals or completion outcomes? |
| 5. Expectation, variance and covariance | Moments, spread, covariance, correlation | What are the expected weekly requests and their variability? |
| 6. Joint and conditional distributions | Joint, marginal and conditional models | How do demand and completion rates vary together? |
| 7. Sampling and estimators | Population, sample, bias, consistency, standard error | How representative is a sample of recorded cases? |
| 8. LLN and CLT | Convergence, sampling distribution, normal approximation | Why do sample averages stabilise as sample size grows? |
| 9. Confidence intervals and hypothesis tests | Null/alternative hypotheses, test statistics, p-values, errors | Is an observed difference compatible with a reference value? |
| 10. Likelihood and Bayesian inference | Likelihood, MLE, priors, posteriors, conjugacy | How can prior knowledge and new observations be combined transparently? |
| 11. Correlation and confounding | Association, confounders, selection and measurement bias | Does a relationship support a causal claim? |
| 12. Multiple comparisons and power | Family-wise error, FDR, effect size, power | How should teams interpret many simultaneous comparisons? |

## Three practical notebooks

1. **Notebook 10: Probability fundamentals.** Events, conditional probability, Bayes' theorem, simulation and common discrete distributions.
2. **Notebook 11: Distributions, sampling and inference.** Continuous distributions, moments, sampling distributions, bootstrap intervals and hypothesis tests.
3. **Notebook 12: Bayesian probabilistic modelling project.** A synthetic service-demand case study using Gamma-Poisson and Beta-Binomial conjugate updates, posterior predictive simulation and an evidence brief.

## Practical applications

- **Humanitarian operations:** Model uncertain weekly arrivals, referral volumes and stock requirements.
- **Public health:** Interpret screening results with base rates and evaluate uncertainty in sample estimates.
- **Monitoring and evaluation:** Describe sampling uncertainty, compare groups carefully and report effect sizes.
- **Climate and resilience:** Represent variability in rainfall or event counts without confusing historical frequencies with certainty.
- **Financial inclusion:** Estimate proportions and communicate uncertainty in service uptake.
- **Machine learning:** Understand probabilistic predictions, likelihood-based training, calibration and uncertainty.

## Differentiated learning pathways

### Beginner
Focus on Lessons 1–5. Draw sample spaces, calculate simple conditional probabilities, interpret PMFs and PDFs, and compute means and variances. Use visualisations and small hand-worked examples before coding.

### Intermediate
Complete Lessons 1–10. Implement simulations, sampling distributions, confidence intervals and basic tests. Compare analytical results with Monte Carlo estimates and explain assumptions.

### Advanced
Complete all 12 lessons. Derive likelihoods, implement conjugate Bayesian updates, assess prior sensitivity, run posterior predictive checks, examine multiple testing and power, and critique causal interpretations.

## Interactive learning

Each notebook includes prediction prompts before code execution, parameter changes, visual comparisons and interpretation questions. Learners should change sample sizes, event rates, prior parameters and confidence levels, then explain how the outputs change. The notebooks use fixed random seeds for reproducibility.

## Capstone: Probabilistic modelling for service demand

Use a synthetic dataset representing weekly service requests and referral completion.

- Model weekly request counts with a Poisson likelihood and Gamma prior.
- Model completed referrals with a Binomial likelihood and Beta prior.
- Derive posterior parameters and simulate posterior predictive outcomes.
- Compare frequentist confidence intervals with Bayesian credible intervals.
- Explain assumptions, model checks, sensitivity and the consequences of overconfidence.

The Gamma distribution uses the **shape-rate** parameterisation throughout: if the prior is Gamma(alpha, beta), beta is the rate, not the scale. With counts y_1,...,y_n, the posterior is Gamma(alpha + sum(y), beta + n).

## Assessment

| Component | Points |
|---|---:|
| Probability concepts and calculations | 15 |
| Distributions and descriptive statistics | 15 |
| Sampling and frequentist inference | 20 |
| Likelihood and Bayesian reasoning | 15 |
| Capstone analysis and reproducibility | 30 |
| Communication and reflection | 5 |
| **Total** | **100** |

Suggested completion threshold: 70/100, with all capstone reproducibility checks passed.

## Learning materials

- [All lessons](lessons.md)
- [Worked examples](worked-examples.md)
- [Exercises and solutions](exercises-solutions.md)
- [Case study](case-study.md)
- [Assessment and rubric](assessment.md)
- [Capstone project brief](project.md)

## Installation and verification

Install the lab dependencies from the repository root:

~~~bash
python -m pip install -r requirements-labs.txt
PYTHONPATH=src python -m pytest tests/test_module04_*.py -q
~~~

Run the notebooks with JupyterLab. The course CI workflow executes notebooks 00–12 and runs the full test suite.


## Next step

Continue to [Module 05: Data Science and Scientific Computing](../module-05/index.md). Review the completion standard above before progressing.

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
