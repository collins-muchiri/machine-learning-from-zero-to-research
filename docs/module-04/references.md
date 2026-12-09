# Module 04 references and section-level source map

This page identifies sources for probability, random variables, distributions, sampling, estimation, frequentist inference, Bayesian updating, association, multiple testing and power analysis. The lesson-to-source map gives chapters and named NIST sections where those locators were verified.

## References

### 1. Wasserman (2004): *All of Statistics* {#wasserman-all-statistics}

Wasserman, L. (2004). *All of Statistics: A Concise Course in Statistical Inference*. Springer. https://doi.org/10.1007/978-0-387-21736-9.

**Relevant chapters:** Ch. 1 (probability); Ch. 2 (random variables); Ch. 3 (expectation); Ch. 5 (convergence of random variables); Ch. 7 (estimating the CDF and statistical functionals); Ch. 9 (parametric inference); Ch. 10 (hypothesis testing and p-values); Ch. 11 (Bayesian inference); Ch. 13 (linear and logistic regression); Ch. 15 (inference about independence); Ch. 16 (causal inference).

### 2. NIST/SEMATECH: *e-Handbook of Statistical Methods* {#nist-stat-handbook}

Heckert, N. A., Filliben, J. J., Croarkin, C. M., Hembree, B., Guthrie, W. F., Tobias, P., & Prinz, J. (2002). *Handbook 151: NIST/SEMATECH e-Handbook of Statistical Methods*. National Institute of Standards and Technology. https://doi.org/10.18434/M32189. The handbook records a significant update in April 2012; access the [official online handbook](https://www.itl.nist.gov/div898/handbook/).

**Relevant sections:** §1.3.6 and subsections for probability distributions; §1.3.6.5.2 for maximum likelihood; §§7.1.3.1–7.1.5 for p-values, confidence intervals and the relationship between tests and intervals; §7.4.7.3 for Bonferroni multiple comparisons. These sections give practical statistical-method guidance; they do not replace a theory text for general probability proofs.

### 3. Benjamini and Hochberg (1995): “Controlling the False Discovery Rate” {#benjamini-hochberg-1995}

Benjamini, Y., & Hochberg, Y. (1995). Controlling the false discovery rate: A practical and powerful approach to multiple testing. *Journal of the Royal Statistical Society: Series B, 57*(1), 289–300. https://doi.org/10.1111/j.2517-6161.1995.tb02031.x.

**Relevant material:** the original step-up procedure and false discovery rate control under independent test statistics.

### 4. Benjamini and Yekutieli (2001): “The Control of the False Discovery Rate in Multiple Testing under Dependency” {#benjamini-yekutieli-2001}

Benjamini, Y., & Yekutieli, D. (2001). The control of the false discovery rate in multiple testing under dependency. *The Annals of Statistics, 29*(4), 1165–1188. https://doi.org/10.1214/aos/1013699998.

**Relevant material:** FDR control under positive regression dependency and a conservative modification for more general dependency structures.

### 5. Cohen (1988): *Statistical Power Analysis for the Behavioral Sciences*, 2nd edition {#cohen-power-1988}

Cohen, J. (1988). *Statistical Power Analysis for the Behavioral Sciences* (2nd ed.). Lawrence Erlbaum Associates. Routledge publisher record: https://www.routledge.com/Statistical-Power-Analysis-for-the-Behavioral-Sciences/Cohen/p/book/9780805802832.

**Relevant material:** effect sizes, power, sample-size planning and the assumptions of common significance tests.

## Lesson-to-source map

| Lesson | Topic | Source chapters/sections |
|---|---|---|
| 1 | Events, sample spaces and probability axioms | Wasserman Ch. 1; NIST §1.3.6.1 |
| 2 | Conditional probability and Bayes' theorem | Wasserman Ch. 1; Ch. 11 for Bayesian interpretation |
| 3 | Independence and dependence | Wasserman Chs. 1–2 and 15; Benjamini and Yekutieli (2001) is relevant only to the multiple-testing dependence case |
| 4 | Random variables and common distributions | Wasserman Ch. 2; NIST §1.3.6 and distribution-specific subsections |
| 5 | Expectation, variance and covariance | Wasserman Ch. 3; Strang (2016), §§12.1–12.2 may be used for linear-algebra links to covariance |
| 6 | Joint, marginal and conditional distributions | Wasserman Chs. 1–2 and 15 |
| 7 | Sampling, estimators and sampling distributions | Wasserman Chs. 5 and 7; NIST §7.1.2 for common assumptions |
| 8 | Law of Large Numbers and Central Limit Theorem | Wasserman Ch. 5 |
| 9 | Confidence intervals and hypothesis testing | Wasserman Chs. 9–10; NIST §§7.1.3.1–7.1.5 |
| 10 | Likelihood, maximum likelihood and Bayesian inference | Wasserman Chs. 9 and 11; NIST §1.3.6.5.2 |
| 11 | Correlation, confounding and uncertainty | Wasserman Chs. 13, 15 and 16; use a causal-inference source for stronger causal-identification claims |
| 12 | Multiple comparisons and statistical power | NIST §7.4.7.3; Benjamini and Hochberg (1995); Benjamini and Yekutieli (2001); Cohen (1988) |

## Audit notes and limitations

- The original Benjamini–Hochberg procedure is not an assumption-free guarantee: the 1995 paper establishes control under independent test statistics. Benjamini and Yekutieli (2001) address positive regression dependency and give a conservative modification for more general dependency.
- The Bonferroni union-bound control of family-wise error does not require independent tests.
- The NIST handbook's §7.1.4 explains long-run confidence-interval coverage. It should not be phrased as a posterior probability that a fixed parameter lies in the realised interval.
- A sampling standard error such as s/√n requires an appropriate sampling model; state independence and common-variance or IID assumptions when using the usual formula.
- Cohen's power analysis is tied to particular test families and effect-size conventions. A power calculation must state the test, target effect, variability, alpha, sample size and design assumptions.
- A first-pass reference map does not replace nearby citations for a specific theorem, distribution assumption, derivation, dataset or causal claim.
