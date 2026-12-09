# Module 11 references and lesson-level source map

The references below support the mathematical methods, algorithms and software APIs taught in Module 11. A source map identifies suitable source locations; it does not replace a nearby citation where a lesson states a theorem, convergence rate, algorithmic guarantee or non-obvious mathematical identity.

## Core numerical optimisation

### Nocedal and Wright (2006): Numerical Optimization, 2nd edition

Nocedal, J., & Wright, S. J. (2006). Numerical Optimization (2nd ed.). Springer. https://doi.org/10.1007/978-0-387-40065-5.

Relevant chapters: Chapter 1 (fundamentals); Chapter 2 (line search); Chapter 3 (trust-region methods); Chapter 5 (conjugate-gradient methods); Chapter 6 (quasi-Newton methods); Chapter 7 (large-scale unconstrained optimisation); Chapter 8 (calculating derivatives); Chapters 12–17 (constrained optimisation and related methods). Use an exact chapter, theorem or page locator when attributing a result.

### Bottou, Curtis and Nocedal (2018): Optimization Methods for Large-Scale Machine Learning

Bottou, L., Curtis, F. E., & Nocedal, J. (2018). Optimization methods for large-scale machine learning. SIAM Review, 60(2), 223–311. https://doi.org/10.1137/16M1080173.

Relevant material: stochastic gradient methods, large-scale machine learning objectives, convergence theory and practical behaviour. This is a key source for the distinction between large-scale stochastic learning and traditional deterministic optimisation.

### Boyd and Vandenberghe (2004): Convex Optimization

Boyd, S., & Vandenberghe, L. (2004). Convex Optimization. Cambridge University Press. Author-hosted text: https://www.seas.ucla.edu/~vandenbe/cvxbook.html.

Relevant chapters: Chapter 2 (convex sets); Chapter 3 (convex functions); Chapter 4 (convex optimisation problems); Chapter 5 (duality); Chapter 10 (unconstrained minimisation); Chapter 11 (equality-constrained minimisation); Chapter 12 (inequality-constrained minimisation). Use the exact section and assumptions for KKT or convergence claims.

## First-order, stochastic and adaptive methods

### Polyak (1964): Some Methods of Speeding Up the Convergence of Iteration Methods

Polyak, B. T. (1964). Some methods of speeding up the convergence of iteration methods. USSR Computational Mathematics and Mathematical Physics, 4, 1–17. https://doi.org/10.1016/0041-5553(64)90137-5.

Relevant material: the heavy-ball momentum method and acceleration ideas.

### Duchi, Hazan and Singer (2011): Adaptive Subgradient Methods for Online Learning and Stochastic Optimization

Duchi, J., Hazan, E., & Singer, Y. (2011). Adaptive subgradient methods for online learning and stochastic optimization. Journal of Machine Learning Research, 12, 2121–2159. https://jmlr.org/papers/v12/duchi11a.html.

Relevant material: AdaGrad, adaptive geometry, proximal regularisation and online/stochastic optimisation.

### Kingma and Ba (2015): Adam: A Method for Stochastic Optimization

Kingma, D. P., & Ba, J. (2015). Adam: A method for stochastic optimization. International Conference on Learning Representations. https://arxiv.org/abs/1412.6980.

Relevant material: first and second moment estimates, bias correction and the Adam update.

### Reddi, Kale and Kumar (2018): On the Convergence of Adam and Beyond

Reddi, S. J., Kale, S., & Kumar, S. (2018). On the convergence of Adam and beyond. International Conference on Learning Representations. https://openreview.net/forum?id=ryQu7f-RZ.

Relevant material: a counterexample to convergence for Adam under a convex online setting, and the motivation for AMSGrad. Cite this paper when explaining that empirical performance is not a universal convergence guarantee.

### Learning-rate schedules\n\nLearning-rate schedules are algorithm design choices rather than convergence guarantees. Use the schedule definition and the installed framework version when describing exact implementation semantics.\n\n### Smith (2017): Cyclical Learning Rates for Training Neural Networks

Smith, L. N. (2017). Cyclical learning rates for training neural networks. 2017 IEEE Winter Conference on Applications of Computer Vision, 464–472. https://doi.org/10.1109/WACV.2017.58.

Relevant material: cyclical learning-rate schedules and practical learning-rate range tests.

## Coordinate descent and proximal methods

### Wright (2015): Coordinate Descent Algorithms

Wright, S. J. (2015). Coordinate descent algorithms. Mathematical Programming, 151, 3–34. https://doi.org/10.1007/s10107-015-0892-3.

Relevant material: coordinate-wise minimisation, variants, machine-learning applications and convergence properties.

### Parikh and Boyd (2014): Proximal Algorithms

Parikh, N., & Boyd, S. (2014). Proximal algorithms. Foundations and Trends in Optimization, 1(3), 127–239. https://web.stanford.edu/~boyd/papers/prox_algs.html.

Relevant material: proximal operators, proximal gradient methods, non-smooth convex optimisation and common closed-form operators, including soft thresholding.

## Multi-objective optimisation

### Miettinen (1999): Nonlinear Multiobjective Optimization

Miettinen, K. (1999). Nonlinear Multiobjective Optimization. Springer. https://doi.org/10.1007/978-1-4615-5563-6.

Relevant material: Pareto optimality, dominance, scalarisation, trade-offs and multi-objective decision methods. State whether objectives are minimised or maximised and specify feasibility before comparing solutions.

## Hyperparameter optimisation

### Bergstra and Bengio (2012): Random Search for Hyper-Parameter Optimization

Bergstra, J., & Bengio, Y. (2012). Random search for hyper-parameter optimization. Journal of Machine Learning Research, 13, 281–305. https://www.jmlr.org/papers/v13/bergstra12a.html.

Relevant material: why random search can be more efficient than grid search when only a subset of hyperparameters strongly affects performance.

### Snoek, Larochelle and Adams (2012): Practical Bayesian Optimization of Machine Learning Algorithms

Snoek, J., Larochelle, H., & Adams, R. P. (2012). Practical Bayesian optimization of machine learning algorithms. Advances in Neural Information Processing Systems 25. https://papers.nips.cc/paper_files/paper/2012/hash/05311655a15b75fab86956663e1819cd-Abstract.html.

Relevant material: surrogate models, acquisition functions, expensive objective evaluations and Bayesian optimisation for model hyperparameters.

## Official software documentation

### SciPy

SciPy Developers. scipy.optimize.minimize API documentation: https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.minimize.html.

Use the method-specific notes for BFGS, L-BFGS-B, Newton-CG, SLSQP, trust-constr and other solvers. Verify method support for gradients, Hessians, bounds and constraints before choosing a solver. The course CI lock is the authority for the exact installed version used in a particular run.

### scikit-learn

scikit-learn Developers. Model selection and hyperparameter tuning: https://scikit-learn.org/stable/model_selection.html.

Relevant APIs: GridSearchCV, RandomizedSearchCV, HalvingGridSearchCV and HalvingRandomSearchCV. Successive-halving estimators may require the experimental enablement import documented by the installed scikit-learn release. Check the pinned version before using that API.

### NumPy

NumPy Developers. Array operations and linear algebra: https://numpy.org/doc/stable/reference/routines.linalg.html. Use version-aware documentation when a numerical API or default is version-sensitive.

## Reproducible optimisation experiments\n\nBottou, Curtis and Nocedal (2018) discuss large-scale optimisation methods and practical experiment behaviour. Nocedal and Wright (2006) provide the numerical optimisation foundations for line searches, stopping rules and computational diagnostics. Reproducibility claims should also cite the exact software environment, dataset-generation procedure and experiment protocol used by the course.\n\n## Lesson-to-source map

| Lesson | Core claims and methods | Primary source locator |
|---|---|---|
| 01 Numerical conditioning | Condition numbers, sensitivity, numerical methods | Nocedal and Wright, Chapter 1; NumPy linear algebra documentation |
| 02 Stochastic gradient methods | Empirical risk, stochastic and mini-batch updates | Bottou et al. (2018), stochastic-gradient sections |
| 03 Momentum and adaptive methods | Heavy-ball, AdaGrad, Adam, convergence caveats | Polyak (1964); Duchi et al. (2011); Kingma and Ba (2015); Reddi et al. (2018) |
| 04 Learning-rate schedules | Step-size schedules and cyclical rates | Smith (2017); official scheduler documentation used in the lab |
| 05 Coordinate and proximal methods | Coordinate updates, L1 proximal operator | Wright (2015); Parikh and Boyd (2014) |
| 06 Second-order methods | Newton derivation, line search, BFGS, L-BFGS | Nocedal and Wright, Chapters 2–7; SciPy method documentation |
| 07 Constrained optimisation | Feasibility, Lagrangians, KKT, projections | Boyd and Vandenberghe, Chapters 4–5 and 10–12 |
| 08 Multi-objective optimisation | Dominance, Pareto set and frontier | Miettinen (1999) |
| 09 Hyperparameter optimisation | Grid, random, successive halving and Bayesian search | Bergstra and Bengio (2012); Snoek et al. (2012); scikit-learn model-selection docs |
| 10 Reproducibility | Stochastic optimisation behaviour and experimental reporting | Bottou et al. (2018); Nocedal and Wright; repository reproduction protocol |

## Citation and verification notes

- A chapter-level map is not proof that a specific equation, theorem or convergence rate has been correctly attributed. Add paragraph-level citations and exact page, equation or theorem locators during the claim audit.
- Convergence statements must specify the objective class, smoothness/convexity assumptions, step-size rule, stochastic assumptions and relevant constraint qualifications.
- Do not describe Adam, SGD, Newton or a search procedure as universally best.
- The software lock used by CI records the installed library versions. Update this page when a version-sensitive API or documented default changes.
- Software documentation supports API behaviour; it does not replace mathematical literature for algorithmic guarantees.
