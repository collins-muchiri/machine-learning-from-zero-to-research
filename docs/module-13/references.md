# Module 13 references and source map

The following sources support the conceptual and methodological material. Use the edition or version linked at the time of study; methods and software APIs evolve.

## Core causal-inference texts

1. Hernán, M. A. and Robins, J. M. (2020). *Causal Inference: What If*. Chapman & Hall/CRC. [Current free online book and associated materials](https://miguelhernan.org/whatifbook).
2. Pearl, J., Glymour, M. and Jewell, N. P. (2016). *Causal Inference in Statistics: A Primer*. Wiley. [Publisher record and DOI](https://doi.org/10.1002/9781119186847).
3. Imbens, G. W. and Rubin, D. B. (2015). *Causal Inference for Statistics, Social, and Biomedical Sciences*. Cambridge University Press. [Publisher record](https://doi.org/10.1017/CBO9781139025751).

## Estimation and modern methods

4. Robins, J. M., Hernán, M. A. and Brumback, B. (2000). Marginal structural models and causal inference in epidemiology. *Epidemiology*, 11(5), 550–560. [DOI](https://doi.org/10.1097/00001648-200009000-00011).
5. Chernozhukov, V. et al. (2018). Double/debiased machine learning for treatment and structural parameters. *The Econometrics Journal*, 21(1), C1–C68. [DOI](https://doi.org/10.1111/ectj.12097).
6. Athey, S. and Imbens, G. (2016). Recursive partitioning for heterogeneous causal effects. *PNAS*, 113(27), 7353–7360. [DOI](https://doi.org/10.1073/pnas.1510489113).
7. Callaway, B. and Sant'Anna, P. H. C. (2021). Difference-in-differences with multiple time periods. *Journal of Econometrics*, 225(2), 200–230. [DOI](https://doi.org/10.1016/j.jeconom.2020.12.001).

## Software references

8. scikit-learn: [LogisticRegression](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html), [LinearRegression](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LinearRegression.html), and [model selection](https://scikit-learn.org/stable/model_selection.html).
9. NumPy: [random Generator](https://numpy.org/doc/stable/reference/random/generator.html) and [linear algebra](https://numpy.org/doc/stable/reference/routines.linalg.html).

## Lesson-to-source map

| Lessons | Main sources |
|---|---|
| 1–2: causal questions and potential outcomes | Hernán & Robins; Imbens & Rubin |
| 3–4: DAGs, confounding and selection | Pearl et al.; Hernán & Robins |
| 5: experiments and target trials | Hernán & Robins |
| 6–7: propensity scores, weighting and AIPW | Hernán & Robins; Robins et al.; Chernozhukov et al. |
| 8: instrumental variables | Imbens & Rubin |
| 9: difference-in-differences | Callaway & Sant'Anna |
| 10: regression discontinuity | Imbens & Lemieux (2008), *Journal of Econometrics*, [DOI](https://doi.org/10.1016/j.jeconom.2007.05.001) |
| 11: heterogeneous effects | Athey & Imbens |
| 12: reporting and reproducibility | Hernán & Robins; the course module development standard |

## Interpretation notes

The estimation code is illustrative and intentionally transparent. It does not replace design expertise, robust inference or causal identification. The simulated example reveals both potential outcomes by construction; real observational records do not. The supplied RD and IV functions calculate simple teaching contrasts; a research analysis must add design diagnostics and suitable uncertainty estimation. The common “doubly robust” property is conditional on the identification and regularity assumptions in the underlying theory.
