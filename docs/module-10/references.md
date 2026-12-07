# Module 10 references and source map

These sources support likelihood, maximum likelihood estimation, Bayesian updating, predictive distributions, intervals, calibration, proper scoring and conformal prediction.

## References

### 1. Murphy (2022): *Probabilistic Machine Learning: An Introduction* {#murphy-pml-2022}

Murphy, K. P. (2022). *Probabilistic Machine Learning: An Introduction*. MIT Press. <https://mitpress.mit.edu/9780262046824/probabilistic-machine-learning/>.

**Relevant material:** probability models, likelihood, Bayesian inference, predictive distributions and probabilistic machine learning.

### 2. Wasserman (2004): *All of Statistics* {#wasserman-all-statistics}

Wasserman, L. (2004). *All of Statistics: A Concise Course in Statistical Inference*. Springer. <https://doi.org/10.1007/978-0-387-21736-9>.

**Relevant material:** mathematical statistics, estimation, Bayesian and frequentist inference, uncertainty and prediction.

### 3. Guo et al. (2017): “On Calibration of Modern Neural Networks” {#guo-2017}

Guo, C., Pleiss, G., Sun, Y., & Weinberger, K. Q. (2017). On calibration of modern neural networks. *Proceedings of the 34th International Conference on Machine Learning*, PMLR 70, 1321–1330. <https://proceedings.mlr.press/v70/guo17a.html>.

**Relevant material:** classifier confidence calibration and temperature scaling. The paper's empirical focus is neural networks.

### 4. Brier (1950): “Verification of Forecasts Expressed in Terms of Probability” {#brier-1950}

Brier, G. W. (1950). Verification of forecasts expressed in terms of probability. *Monthly Weather Review, 78*(1), 1–3. <https://doi.org/10.1175/1520-0493(1950)078%3C0001%3AVOFEIT%3E2.0.CO%3B2>.

**Relevant material:** the Brier score for probabilistic forecasts.

### 5. Gneiting and Raftery (2007): “Strictly Proper Scoring Rules, Prediction, and Estimation” {#gneiting-raftery-2007}

Gneiting, T., & Raftery, A. E. (2007). Strictly proper scoring rules, prediction, and estimation. *Journal of the American Statistical Association, 102*(477), 359–378. <https://doi.org/10.1198/016214506000001437>.

**Relevant material:** proper scoring rules and evaluation of predictive distributions.

### 6. Shafer and Vovk (2008): “A Tutorial on Conformal Prediction” {#shafer-vovk-2008}

Shafer, G., & Vovk, V. (2008). A tutorial on conformal prediction. *Journal of Machine Learning Research, 9*, 371–421. <https://www.jmlr.org/papers/v9/shafer08a.html>.

**Relevant material:** conformal prediction, exchangeability and validity guarantees.

### 7. Romano, Patterson and Candès (2019): “Conformalized Quantile Regression” {#romano-2019}

Romano, Y., Patterson, E., & Candès, E. (2019). Conformalized quantile regression. *Advances in Neural Information Processing Systems, 32*. <https://proceedings.neurips.cc/paper/2019/hash/5103c3584b063c431bd1268e9b5e76fb-Abstract.html>.

**Relevant material:** adaptive conformal prediction intervals and conformalised quantile regression.

## Lesson-to-source map

| Lesson | Topic | Source basis |
|---|---|---|
| 1 | Probability models and random variables | [1], [2] |
| 2 | Likelihood | [1], [2] |
| 3 | Maximum likelihood estimation | [1], [2] |
| 4 | Bayesian inference | [1], [2] |
| 5 | Beta-Binomial updating | [1], [2] |
| 6 | Posterior predictive distributions | [1], [2] |
| 7 | Confidence, credible and prediction intervals | [1], [2] |
| 8 | Aleatoric and epistemic uncertainty | [1], [2] |
| 9 | Probability calibration | [3] |
| 10 | Proper scoring rules, log loss and Brier score | [4], [5] |
| 11 | Conformal prediction intervals | [6], [7] |
| 12 | Communicating uncertainty for decisions | [2], [5], [6] |

## Audit note

The MIT Press, Springer, PMLR, AMS, JMLR and NeurIPS source records were checked on 7 December 2026. Source 3 concerns neural network calibration, source 4 introduces the Brier score, source 5 develops proper scoring rules generally, source 6 presents conformal prediction foundations, and source 7 focuses on conformalised quantile regression. These sources are not interchangeable; cite the one matching the exact claim.
