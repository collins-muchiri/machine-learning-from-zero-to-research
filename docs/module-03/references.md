# Module 03 references and section-level source map

The sources in this page support the calculus, multivariable differentiation and numerical optimisation taught in Module 03. Sections are named to help a learner or reviewer trace a definition, theorem or procedure to a precise part of the source.

## References

### 1. Strang and Herman (2016): *Calculus Volume 1* {#openstax-calculus-1}

Strang, G., & Herman, E. J. (2016). *Calculus Volume 1*. OpenStax. https://openstax.org/books/calculus-volume-1/pages/preface. Licensed CC BY-NC-SA 4.0.

**Relevant sections:** §§1.1–1.2 and 1.5 (functions and function families); §§2.2 and 2.4 (limits and continuity); §§3.1, 3.3–3.4 and 3.6 (derivative definition, differentiation rules, rates of change and chain rule); §§4.2–4.3 and 4.7 (linear approximation, extrema and optimisation applications).

### 2. Strang and Herman (2016): *Calculus Volume 3* {#openstax-calculus-3}

Strang, G., & Herman, E. J. (2016). *Calculus Volume 3*. OpenStax. https://openstax.org/books/calculus-volume-3/pages/preface. Licensed CC BY-NC-SA 4.0.

**Relevant sections:** §§4.1–4.2 (functions of several variables, limits and continuity); §4.3 (partial derivatives); §4.4 (tangent planes and linear approximations); §4.5 (multivariable chain rule); §4.6 (directional derivatives and gradients); §4.7 (maxima and minima); §4.8 (Lagrange multipliers).

### 3. Boyd and Vandenberghe (2004): *Convex Optimization* {#boyd-vandenberghe-2004}

Boyd, S., & Vandenberghe, L. (2004). *Convex Optimization*. Cambridge University Press. https://www.stanford.edu/~boyd/cvxbook/.

**Relevant sections:** Chapters 2–5 for convex sets, convex functions, convex optimisation problems and duality; §§9.1–9.4 for unconstrained minimisation, descent methods, gradient descent and steepest descent; Chapter 10 for equality-constrained minimisation; Chapter 11 for inequality-constrained minimisation and interior-point methods. Use the exact section or theorem when attributing an algorithm or optimality condition.

### 4. Nocedal and Wright (2006): *Numerical Optimization*, 2nd edition {#nocedal-wright-2006}

Nocedal, J., & Wright, S. J. (2006). *Numerical Optimization* (2nd ed.). Springer. https://doi.org/10.1007/978-0-387-40065-5.

**Relevant material:** numerical methods, line searches, convergence, numerical differentiation, constrained optimisation and practical algorithm behaviour. Add the relevant chapter or section when a specific convergence theorem or finite-difference error result is used.

### 5. Baydin et al. (2018): “Automatic Differentiation in Machine Learning: A Survey” {#baydin-2018}

Baydin, A. G., Pearlmutter, B. A., Radul, A. A., & Siskind, J. M. (2018). Automatic differentiation in machine learning: A survey. *Journal of Machine Learning Research, 18*(153), 1–43. https://jmlr.org/papers/v18/17-468.html.

**Relevant material:** forward- and reverse-mode automatic differentiation, computational graphs, derivative propagation and the relationship between automatic differentiation and backpropagation.

## Lesson-to-source map

| Lesson | Topic | Source sections and use |
|---|---|---|
| 1 | Functions, limits and continuity | OpenStax Volume 1 §§1.1–1.2, 2.2 and 2.4 |
| 2 | Derivatives and rates of change | OpenStax Volume 1 §§3.1, 3.3–3.4 |
| 3 | Partial derivatives and gradients | OpenStax Volume 3 §§4.3 and 4.6; Boyd and Vandenberghe, Chapters 2–3 for optimisation context |
| 4 | Chain rule and computational graphs | OpenStax Volume 1 §3.6 and Volume 3 §4.5; Baydin et al. (2018) for automatic differentiation |
| 5 | Jacobians and Hessians | OpenStax Volume 3 §§4.3, 4.6–4.7; Nocedal and Wright for numerical optimisation context |
| 6 | Taylor approximation | OpenStax Volume 1 §4.2 and Volume 3 §4.4; Nocedal and Wright for optimisation models |
| 7 | Gradient descent and learning rates | Boyd and Vandenberghe §§9.1–9.4; Nocedal and Wright for line-search and convergence treatment |
| 8 | Convexity and optimisation | Boyd and Vandenberghe, Chapters 2–5; Nocedal and Wright for numerical methods |
| 9 | Constrained optimisation | OpenStax Volume 3 §4.8 for Lagrange multipliers; Boyd and Vandenberghe Chapters 10–11 for equality and inequality constrained methods |
| 10 | Numerical differentiation and gradient checking | Nocedal and Wright for numerical optimisation; Baydin et al. (2018) for automatic differentiation as a distinct derivative-computation method |

## Audit notes and limitations

- OpenStax Volume 1 is appropriate for single-variable functions, limits and derivatives. Volume 3 is the relevant reference for partial derivatives, gradients, multivariable chain rules, Hessians and Lagrange multipliers. Do not cite Volume 1 alone for these multivariable topics.
- The gradient is the direction of steepest increase under the standard Euclidean inner product. A different metric changes the meaning of steepest direction.
- A Hessian definiteness test classifies a stationary point under its stated differentiability conditions. A semidefinite Hessian can leave the second-derivative test inconclusive.
- A local Taylor approximation is not a global error bound unless additional assumptions and a remainder bound are supplied.
- Gradient descent convergence depends on assumptions about the objective, step size and gradient behaviour. Do not infer convergence from the update formula alone.
- OpenStax textbooks are linked, not reproduced, in this course. Respect the source licence if adapting figures, text or exercises.
