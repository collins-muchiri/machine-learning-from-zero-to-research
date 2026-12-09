# Module 11 lessons: Advanced Optimisation

This guide contains ten sequenced lessons. Each lesson begins with a practical question, explains the idea in plain language, develops the mathematics, works through a small example and finishes with practice. Equations are accompanied by symbol definitions and assumptions.

## Lesson 01: Numerical conditioning and stability

### Learning objectives
Define conditioning, distinguish conditioning from algorithmic stability, calculate a simple matrix condition number and explain why scaling can change optimisation behaviour.

### Start with the problem
Imagine walking through a valley whose floor is long and narrow. You can see the bottom, but one direction is steep and the other is almost flat. A step that is safe across the valley may be far too large along the steep direction. An optimisation algorithm can face the same difficulty.

### What is numerical conditioning?
Conditioning describes how sensitive the solution of a mathematical problem is to small changes in its input. A well-conditioned problem changes modestly when the input changes slightly. An ill-conditioned problem may change greatly.

Conditioning belongs to the problem itself. Numerical stability concerns how an algorithm behaves while solving that problem. A stable algorithm cannot make an inherently ill-conditioned problem well-conditioned, but a poor algorithm can make an otherwise manageable problem worse.

### A mathematical example
Consider the quadratic objective:

\[
f(x,y)=\frac12(x^2+100y^2).
\]

The variables x and y are real numbers. The factor one-half makes the derivative convenient. The minimum is at (0,0), because both squared terms are non-negative and both become zero there.

The gradient and Hessian are:

\[
\nabla f(x,y)=
\begin{bmatrix}x\\100y\end{bmatrix},
\qquad
H=
\begin{bmatrix}1&0\\0&100\end{bmatrix}.
\]

The Hessian eigenvalues are 1 and 100. For this positive-definite matrix, the spectral condition number is the largest eigenvalue divided by the smallest:

\[
\kappa_2(H)=\frac{100}{1}=100.
\]

The curvature is one hundred times larger in the y direction than in the x direction. This is why the contours are elongated.

![Well-conditioned and ill-conditioned quadratic contours](../assets/learning/module-11/conditioning.svg)

### How should you recognise the problem?
Look for very different scales in feature columns, a Hessian whose eigenvalues differ greatly, long narrow contours, or optimisation that zigzags and makes slow progress. These are clues, not proof: inspect the data and objective before deciding that conditioning is the cause.

### Scaling and numerical stability
Feature scaling changes the units or ranges of input variables. It can make the geometry easier for an optimiser, but scaling must be fitted using training data only and then applied unchanged to validation and test data. Otherwise, information can leak across the evaluation boundary.

Floating-point numbers have finite precision. Repeated calculations can accumulate rounding error. Subtracting two nearly equal large numbers can lose significant digits. A mathematically correct formula can therefore behave poorly when implemented naively.

### Worked example
For H = diag(1,100), the condition number is 100. If a rescaling produces comparable curvature in each direction, the transformed problem can be easier for gradient-based methods. The rescaling does not remove the need to map the final solution back to the original variable units.

### Guided practice
1. Calculate the condition number of a diagonal matrix with entries 2 and 8.
2. Explain why a condition number of 4 indicates less disparity than 100 in these examples.
3. Identify two data-processing steps that must be fitted on training data only.

### Knowledge check
- Is conditioning a property of the problem or the algorithm?
- Why can a narrow valley slow gradient descent?
- Does scaling automatically guarantee convergence?

**Answer guidance:** Conditioning is a property of the mathematical problem; the narrow valley has very different curvature by direction; scaling can improve geometry but does not by itself guarantee convergence.

### Application and limitations
In regression, features measured in thousands and fractions can create poorly scaled numerical problems. Scaling is often useful, but retain original units for interpretation and document the transformation. A condition number is meaningful only after specifying the matrix and norm being used.

**Further study:** Nocedal and Wright, Chapters 1–3; NumPy linear algebra documentation. See [References](references.md#core-numerical-optimisation).

---

## Lesson 02: Stochastic and mini-batch gradient descent

### Learning objectives
Explain full-batch, stochastic and mini-batch updates; calculate a gradient estimate by hand; and compare update cost, noise and convergence behaviour.

### Why do we need different batch sizes?
Suppose a model has one million training observations. A full-batch update calculates the gradient using all one million observations before changing its parameters. This can be expensive. Stochastic gradient descent uses one observation per update. Mini-batch gradient descent uses a manageable group of observations.

The choice is a trade-off: larger batches give a more stable estimate of the full-data gradient but require more computation and memory for each update. Small batches can make progress more frequently but introduce more variation.

### Build the objective from individual losses
Let there be n observations, and let ℓᵢ(w) be the loss for observation i, where w is the model parameter vector. The empirical average loss is:

\[
J(w)=\frac1n\sum_{i=1}^{n}\ell_i(w).
\]

Differentiating the sum gives:

\[
\nabla J(w)=\frac1n\sum_{i=1}^{n}\nabla\ell_i(w).
\]

This is the full-batch gradient. If Bₜ is a mini-batch of indices at step t, its average gradient is:

\[
g_t=\frac1{|B_t|}\sum_{i\in B_t}\nabla\ell_i(w_t).
\]

With uniform sampling, this is an unbiased estimate of the full-data gradient under the stated empirical-risk setup. Non-uniform sampling requires appropriate weighting if the goal is to preserve that expectation.

The update is \(w_{t+1}=w_t-\eta_tg_t\), where ηₜ is the learning rate.

### Work through a numerical example
Suppose the per-observation gradients at the current parameter are 2, 4, 6 and 8.

- Full batch: (2+4+6+8)/4 = 5.
- A mini-batch containing the first two observations: (2+4)/2 = 3.
- A stochastic update using the third observation: 6.

The three estimates differ, but each is based on a clearly identified amount of data. Do not conclude that the stochastic estimate is wrong simply because it differs from the full-batch value.

### Visual comparison
![Batch, stochastic and mini-batch gradient behaviour](../assets/learning/module-11/batch-methods.svg)

### Important vocabulary
An **iteration** is one parameter update. An **epoch** is one pass through the training dataset. With a batch size of 100 and 1,000 observations, one epoch normally contains 10 mini-batch updates when every observation is used once and the final batch is not dropped.

### Practical decision guide
- Full batch is useful for small datasets and deterministic comparisons.
- Stochastic updates can be useful for online learning and streaming settings.
- Mini-batches are common for larger datasets because they balance vectorised computation and gradient noise.

### Guided practice
Use the four gradients above. Calculate the average for observations two and four. Then explain why two different mini-batches may produce different updates.

### Common mistakes
Do not compare epochs without accounting for how many updates each method performs. Do not claim that the smallest batch is always fastest. Measure wall-clock time and function evaluations on the same hardware and data.

**Further study:** Bottou, Curtis and Nocedal (2018), especially the discussion of stochastic gradient methods. See [References](references.md#core-numerical-optimisation).

---

## Lesson 03: Momentum and adaptive optimisers

### Learning objectives
Explain momentum, calculate an update, describe adaptive learning rates, and identify why an optimiser's empirical popularity is not a universal convergence guarantee.

### Momentum as accumulated direction
Basic gradient descent uses only the current gradient. Momentum also retains a fraction of the previous update direction. Think of a ball rolling down a valley: its current motion is influenced by what happened just before.

One common heavy-ball convention is:

\[
v_t=\beta v_{t-1}+g_t,\qquad
w_{t+1}=w_t-\eta v_t.
\]

Here gₜ is the current gradient, vₜ is the accumulated direction, β is the momentum coefficient and η is the learning rate. The convention is stated explicitly because libraries may use different scaling or update conventions.

### Worked momentum calculation
Let v₀=0, g₁=4, g₂=2 and β=0.5. Then:

\[
v_1=0.5(0)+4=4,
\]

\[
v_2=0.5(4)+2=4.
\]

The second gradient is 2, but the accumulated direction is 4 because part of the previous direction remains. If η=0.1, the second parameter change is -0.4.

Momentum can accelerate progress in persistent directions and reduce some oscillations. It can also overshoot when the learning rate or momentum is poorly chosen.

### Adaptive methods
Adaptive methods use information from past gradients to scale updates by parameter. AdaGrad accumulates squared gradients. RMSProp uses an exponentially weighted average of squared gradients. Adam combines moving averages of gradients and squared gradients.

For Adam:

\[
m_t=\beta_1m_{t-1}+(1-\beta_1)g_t,
\]

\[
v_t=\beta_2v_{t-1}+(1-\beta_2)g_t^2.
\]

Because both moving averages start at zero, early values are biased towards zero. Adam corrects this using:

\[
\hat m_t=\frac{m_t}{1-\beta_1^t},\qquad
\hat v_t=\frac{v_t}{1-\beta_2^t}.
\]

The parameter update is:

\[
w_{t+1}=w_t-\eta\frac{\hat m_t}{\sqrt{\hat v_t}+\epsilon}.
\]

The square and square root operate element-wise. The small positive ε stabilises division. See Kingma and Ba (2015).

### What do the methods remember?

| Method | Main accumulated information |
|---|---|
| AdaGrad | Sum of past squared gradients |
| RMSProp | Exponentially weighted squared gradients |
| Adam | Moving averages of gradients and squared gradients |
| AMSGrad | A non-decreasing second-moment maximum in its update rule |

![Momentum and adaptive optimiser comparison](../assets/learning/module-11/optimisers.svg)

### Important limitation
Adam and related methods can work well in practice, but they are not guaranteed to outperform SGD or converge on every problem. Reddi, Kale and Kumar (2018) construct cases where Adam fails to converge and propose an adjusted method. Discuss this paper whenever making a convergence claim.

### Guided practice
Calculate the first two momentum states for gradients 3 and -1 with β=0.8 and initial velocity zero. Explain why the second velocity need not have the same sign as the second gradient.

### Application
Compare SGD with momentum and Adam on identical training and validation data. Record learning-rate settings, number of updates, training time and validation performance. Avoid changing the model architecture while comparing optimisers.

**Further study:** Polyak (1964); Duchi, Hazan and Singer (2011); Kingma and Ba (2015); Reddi, Kale and Kumar (2018). See [References](references.md#first-order-stochastic-and-adaptive-methods).

---

## Lesson 04: Learning-rate schedules and warm-up

### Learning objectives
Explain the learning rate, calculate schedule values, compare constant, step, exponential and cosine schedules, and describe warm-up without assuming that one schedule is best for every task.

### Why change the learning rate?
The learning rate controls the size of a parameter update. If it is too large, updates can jump over a minimum or become unstable. If it is too small, progress can be slow. A schedule changes the learning rate during training.

### Exponential decay from first principles
A simple schedule multiplies the current learning rate by a constant factor at each step. If the factor is e to the power negative k, repeated multiplication gives:

\[
\eta_t=\eta_0e^{-kt}.
\]

Here η₀ is the initial learning rate, k≥0 controls decay and t is the schedule step. The formula is a chosen schedule, not a theorem that guarantees convergence.

For η₀=0.1, k=0.2 and t=5:

\[
\eta_5=0.1e^{-1}\approx0.0368.
\]

The learning rate has decreased to about 0.0368.

### Other schedules
- **Constant:** keep the same learning rate.
- **Step decay:** reduce the rate at specified milestones.
- **Cosine decay:** smoothly reduce the rate along a half-cosine curve.
- **Warm-up:** begin with a small rate and increase it during an initial period.
- **Cyclical:** move the rate within selected lower and upper bounds.

A warm-up phase may be followed by cosine decay. Warm-up is a practical strategy, not a universal requirement.

![Learning-rate schedules](../assets/learning/module-11/schedules.svg)

### How should a schedule be selected?
Start from a documented baseline. Inspect training and validation curves. If loss oscillates or diverges, check the rate and gradient scale. If progress stalls, check whether the rate is too small or whether another issue, such as poor conditioning, is limiting progress. Do not diagnose from a single curve alone.

### Guided practice
For exponential decay with η₀=0.2 and k=0.1, calculate the rate at t=0, t=5 and t=10. Explain whether the rate is increasing or decreasing.

### Common mistakes
A decreasing learning rate does not automatically make a run stable. A schedule can hide an unsuitable starting rate. Record whether the schedule is measured in epochs, batches or optimizer steps.

**Further study:** Smith (2017) for cyclical learning rates; official scheduler documentation for implementation examples. See [References](references.md#learning-rate-schedules).

---

## Lesson 05: Coordinate descent and proximal methods

### Learning objectives
Explain coordinate-wise minimisation, recognise non-smooth penalties, calculate a soft-thresholding result, and describe proximal gradient descent.

### Coordinate descent
Coordinate descent changes one parameter, or one block of parameters, while temporarily holding the others fixed. It can be effective when coordinate updates are cheap or the objective has useful structure.

Consider:

\[
J(w_1,w_2)=(w_1-3)^2+2(w_2-2)^2.
\]

If w₂ is fixed, the best w₁ is 3. If w₁ is fixed, the best w₂ is 2. One coordinate update at a time reaches the minimiser in this separable example. A coupled objective may require many updates and may behave differently.

![Coordinate descent movement](../assets/learning/module-11/coordinate-descent.svg)

### Why proximal methods are needed
Some objectives contain a non-smooth component. For example, L1 regularisation adds λ times the sum of absolute coefficient values. The absolute value has a corner at zero, so an ordinary derivative is not defined there.

Proximal gradient methods split an objective into a smooth part and a non-smooth part:

\[
F(w)=f(w)+\lambda\|w\|_1.
\]

A gradient step handles the smooth component. A proximal step handles the non-smooth penalty.

For the L1 penalty, the proximal operation is soft thresholding:

\[
S_{\tau\lambda}(z)
=\operatorname{sign}(z)\max(|z|-\tau\lambda,0).
\]

Here z is the value after the gradient step, τ is the step size and λ is the penalty strength.

### Work through the numbers
If z=0.8 and τλ=0.3, then S(0.8)=0.5. If z=-0.8, then S(-0.8)=-0.5. If z=0.2, then the magnitude is below the threshold and the result is zero.

This is why L1 regularisation can produce exactly zero coefficients. It does not mean every L1 fit will be sparse or that zero coefficients prove a feature is scientifically irrelevant.

![Soft-thresholding function](../assets/learning/module-11/soft-threshold.svg)

### Proximal gradient update

\[
w_{t+1}=\operatorname{prox}_{\tau\lambda\|\cdot\|_1}
\left(w_t-\tau\nabla f(w_t)\right).
\]

The gradient step moves towards a lower value of the smooth component. The proximal step then applies the L1 penalty's thresholding operation.

### Guided practice
Apply a threshold of 0.25 to the values 0.1, 0.4, -0.7 and -0.2. Explain why two values become zero.

### Limitations
Coordinate descent may be slow when variables are strongly coupled. Proximal-gradient convergence depends on conditions such as convexity and an appropriate step size. Do not claim a global solution for arbitrary non-convex objectives.

**Further study:** Wright (2015) on coordinate descent; Parikh and Boyd (2014) on proximal algorithms. See [References](references.md#coordinate-descent-and-proximal-methods).

---

## Lesson 06: Second-order optimisation

### Learning objectives
Explain the Hessian, derive the Newton direction from a local quadratic model, calculate a one-dimensional Newton step, and compare Newton, BFGS and L-BFGS.

### First-order and second-order information
A gradient gives the local direction of steepest increase under the usual Euclidean geometry. The Hessian describes how the gradient changes. It provides curvature information.

Newton's method uses a quadratic approximation around the current point. For a small parameter change p:

\[
J(w+p)\approx J(w)+\nabla J(w)^Tp+\frac12p^TH(w)p.
\]

The approximation contains a constant term, a linear term and a quadratic term. To minimise this local quadratic model, differentiate it with respect to p:

\[
\nabla J(w)+H(w)p=0.
\]

Rearrange to obtain the Newton system:

\[
H(w)p=-\nabla J(w).
\]

If the system can be solved safely, the update is w new = w + αp, where α may be selected by a line search. The derivation assumes a sufficiently accurate local model; it does not mean the original function is globally quadratic.

### One-dimensional worked example
Let J(w)=(w-4)². Its derivative is 2(w-4), and its second derivative is 2. Starting from w₀=0, the Newton direction solves 2p=-2(0-4)=8, so p=4. With a full Newton step, w₁=0+4=4, which is the minimum.

For a non-quadratic objective, a full step may be poor. Line searches and trust-region methods limit or assess the step.

![Newton and gradient-descent paths](../assets/learning/module-11/newton.svg)

### BFGS and L-BFGS
Computing and storing a full Hessian can be expensive for many parameters. Quasi-Newton methods build an approximation to curvature from changes in parameter vectors and gradients. BFGS stores a dense approximation; L-BFGS uses limited memory to reduce storage.

### When can second-order methods fail?
A Hessian can be singular, indefinite or poorly conditioned. Newton directions can point towards a maximum or saddle in non-convex problems. Damping, trust regions or alternative methods may be needed. A solver's success flag and termination message should always be examined.

### Practical activity
Use SciPy's minimisation interface to compare BFGS and L-BFGS-B on a suitable objective. Provide the function and gradient, record iteration and function-evaluation counts, and inspect the termination message.

**Further study:** Nocedal and Wright, Chapters 3–7; official SciPy optimisation documentation. See [References](references.md#core-numerical-optimisation).

---

## Lesson 07: Constrained and regularised optimisation

### Learning objectives
Distinguish an objective from a constraint and a regularisation penalty; formulate a small constrained problem; explain feasibility and the KKT conditions; and interpret a projected-gradient update.

### Start with an operational decision
Suppose two services need staff-hours x₁ and x₂. The organisation has at most 100 available hours. A model that minimises its objective by allocating 150 hours is not a feasible operational solution.

A constrained problem is:

\[
\min_w f(w)
\quad\text{subject to}\quad
g_i(w)\leq0,\quad h_j(w)=0.
\]

The vector w contains decision variables. The functions gᵢ define inequality constraints and hⱼ define equality constraints.

A point is **feasible** when it satisfies every constraint. The feasible region contains all such points.

For the staff example, x₁+x₂≤100, x₁≥0 and x₂≥0. A solution with 60 and 40 hours is feasible. A solution with 70 and 40 hours is not.

![Feasible region and objective contours](../assets/learning/module-11/constraints.svg)

### Lagrange multipliers and KKT conditions
For a differentiable constrained problem, form the Lagrangian:

\[
\mathcal{L}(w,\lambda,\nu)
=f(w)+\sum_i\lambda_i g_i(w)+\sum_j\nu_jh_j(w).
\]

Here λᵢ are inequality multipliers and νⱼ are equality multipliers. Under suitable constraint qualifications, a local optimum satisfies the Karush-Kuhn-Tucker conditions:

- Stationarity: the gradient of the Lagrangian with respect to w is zero.
- Primal feasibility: the original constraints hold.
- Dual feasibility: λᵢ≥0.
- Complementary slackness: λᵢgᵢ(w)=0.

These are necessary conditions under the stated qualifications. They are sufficient for a global optimum in an appropriate convex setting, but not for every non-convex problem.

### Regularisation is not the same as a hard constraint
A penalty changes the objective, for example:

\[
J(w)=L(w)+\lambda\|w\|_2^2.
\]

The penalty discourages large coefficients. A hard constraint instead restricts which parameter values are permitted. The two can be related in some optimisation settings, but should not be treated as interchangeable without conditions.

### Projected gradient descent
A projected step first moves along a negative gradient direction and then projects the result back into a feasible set:

\[
w_{t+1}=\Pi_{\mathcal{C}}\left(w_t-\eta\nabla f(w_t)\right).
\]

The projection Π returns a nearest feasible point under the chosen norm. For box constraints, this can be implemented by clipping each coordinate to its lower and upper bounds.

### Guided practice
A problem has the constraint x₁+x₂≤10, with both variables non-negative. Classify (4,5), (6,5) and (-1,3) as feasible or infeasible. Explain which constraint each infeasible point violates.

**Further study:** Boyd and Vandenberghe, Chapters 4–5 and 10–12; SciPy constrained optimisation documentation. See [References](references.md#core-numerical-optimisation).

---

## Lesson 08: Multi-objective optimisation

### Learning objectives
Define objective vectors, explain Pareto dominance, identify non-dominated solutions, and communicate trade-offs without claiming that one solution is best for every stakeholder.

### Why one score may not be enough
A deployed prediction system may need low prediction error, short response time and modest memory use. Improving one measure can worsen another. A single weighted score hides how the weights were chosen.

A multi-objective problem can be written as:

\[
\min_w\big(f_1(w),f_2(w),\ldots,f_m(w)\big).
\]

Each fⱼ is an objective. We usually do not have one solution that minimises every objective at once.

### Pareto dominance
For minimisation, solution A dominates solution B if A is no worse than B on every objective and strictly better on at least one. A solution is non-dominated when no other candidate dominates it. The set of non-dominated feasible solutions forms the Pareto set; their objective values form the Pareto frontier.

Suppose lower error and lower latency are better:

| Model | Error | Latency |
|---|---:|---:|
| A | 8.0 | 10 ms |
| B | 6.0 | 35 ms |
| C | 5.5 | 120 ms |
| D | 9.0 | 50 ms |

D is dominated by A because A has both lower error and lower latency. A, B and C represent trade-offs. Which one should be deployed depends on requirements such as a maximum latency budget.

![Pareto frontier for prediction error and latency](../assets/learning/module-11/pareto.svg)

### Ways to make a decision
- Weighted sum: combine objectives after defining scales and weights.
- Epsilon constraint: optimise one objective while putting explicit limits on others.
- Pareto analysis: show non-dominated options, then apply stakeholder constraints.

Weighted sums are convenient but can miss parts of a non-convex frontier. Objectives with different units must be handled thoughtfully.

### Guided practice
Use the table above. Identify the dominated model. Then add a latency requirement of at most 40 ms. Which models remain feasible?

### Ethical and operational considerations
Do not hide subgroup performance or resource use inside one aggregate score. State who selected the objectives, what constraints were imposed, and which trade-offs are being accepted.

**Further study:** Miettinen, *Nonlinear Multiobjective Optimization*; Boyd and Vandenberghe for convex formulations. See [References](references.md#multi-objective-optimisation).

---

## Lesson 09: Hyperparameter optimisation

### Learning objectives
Distinguish parameters from hyperparameters, describe grid and random search, explain successive halving and Bayesian optimisation, and design a search that protects the final test set.

### Parameters and hyperparameters
Model parameters are learned from training data. A regression coefficient is a parameter. A learning rate, regularisation strength or maximum tree depth is a hyperparameter selected by the training procedure or experiment designer.

Let λ denote a hyperparameter configuration and let Lvalidation(λ) be its validation loss. The search problem is:

\[
\lambda^*=\arg\min_{\lambda\in\Lambda}
L_{\mathrm{validation}}(\lambda),
\]

where Λ is the declared search space.

The observed validation score is an estimate, not a guarantee of future performance. Repeatedly selecting configurations against the same validation data can overfit the validation process.

### Compare the strategies
- Grid search evaluates every combination in a finite grid.
- Random search samples configurations from specified distributions.
- Successive halving starts many candidates with limited resources and allocates more resources to promising candidates.
- Bayesian optimisation fits a surrogate model of the objective and uses an acquisition function to choose the next experiment.

Random search can be more efficient than a grid when only a subset of hyperparameters materially affects performance, as shown by Bergstra and Bengio (2012). Bayesian optimisation is useful when evaluations are expensive, but introduces modelling choices and overhead.

![Grid, random and Bayesian search](../assets/learning/module-11/hyperparameter-search.svg)

### Leakage-safe procedure
1. Define a training and validation strategy that reflects the deployment setting.
2. Fit preprocessing inside each training fold using a pipeline.
3. Search using training/validation folds only.
4. Select the configuration using the declared metric.
5. Refit according to the chosen protocol.
6. Evaluate once on an untouched test set.

For grouped or time-dependent data, random cross-validation may be inappropriate. Reuse the validation design principles from Module 07.

### Practical activity
Use scikit-learn's randomized search with a fixed random state and a pipeline. Report the search space, number of candidates, cross-validation design, metric, best configuration and final held-out result.

### Guided practice
A search has five hyperparameters, but evidence suggests only one or two strongly affect performance. Explain why a grid with ten values for every parameter may be wasteful compared with a fixed-budget randomized search.

**Further study:** Bergstra and Bengio (2012); Snoek, Larochelle and Adams (2012); current scikit-learn model-selection documentation. See [References](references.md#hyperparameter-optimisation).

---

## Lesson 10: Reproducible optimisation experiments

### Learning objectives
Design a controlled algorithm comparison, record settings and software versions, distinguish convergence from a small objective value, and communicate limitations.

### What makes an experiment reproducible?
A second learner should be able to recover the main results from the documented code, environment, data-generation process, random seeds and evaluation procedure. A fixed seed helps reproduce one random stream, but does not prove that a result is robust. Repeat experiments across multiple seeds when randomness materially affects outcomes.

### What should be recorded?

| Record | Why it matters |
|---|---|
| Objective and gradient | Defines the problem |
| Initial point | Affects the optimisation path |
| Algorithm and version | Identifies the method |
| Learning rate and schedule | Defines update scale |
| Stopping criteria | Defines when the run ends |
| Random seed and batch size | Controls stochastic choices |
| Iterations and evaluations | Shows computational work |
| Final objective and gradient norm | Describes the result |
| Constraint violation | Checks feasibility |
| Wall-clock time and hardware | Adds computational context |
| Validation protocol | Prevents misleading model selection |

### Convergence is not one number
A small gradient norm can indicate a stationary point, but in a non-convex problem it may be a local minimum, maximum or saddle point. A small change in objective can also occur because the learning rate is too small. Always inspect multiple diagnostics.

### Controlled comparisons
When comparing algorithms, keep the objective, starting points, data, stopping rules and computational budget as comparable as possible. Report failures and non-converged runs rather than silently excluding them. Wall-clock time depends on hardware and software, so include the environment.

### Worked experiment plan
Compare gradient descent, momentum and BFGS on a two-dimensional convex quadratic with known minimum. Use the same starting point. Record objective values, gradient norms and function evaluations. Then repeat on a non-convex Rosenbrock objective and explain why the second experiment is more difficult.

### Guided practice
Write a reproducibility checklist for an optimisation experiment. Include at least one numerical diagnostic, one computational measure, one data-protection step and one limitation.

### Capstone connection
Lesson 10 provides the reporting standard for the Module 11 capstone. Your final report must justify why the selected optimiser is appropriate for the stated objective and constraints, not merely report which run had the lowest score.

**Further study:** Bottou, Curtis and Nocedal (2018); Nocedal and Wright; the repository's research reproduction protocol. See [References](references.md#reproducible-optimisation-experiments).


## Continue through the course

<div class="module-path-nav" markdown>

<div markdown>

<span class="path-label">PREVIOUS MODULE</span>

[Module 10: Advanced Statistical and Probabilistic Learning](../module-10/index.md)

</div>

<div markdown>

<span class="path-label">MODULE OVERVIEW</span>

[Module 11 overview](index.md)

</div>

<div markdown>

<span class="path-label">NEXT MODULE</span>

[Module 12: Feature Engineering and Representation Learning](../curriculum/classical-ml.md#module-12-feature-engineering-and-representation-learning)

</div>

</div>
