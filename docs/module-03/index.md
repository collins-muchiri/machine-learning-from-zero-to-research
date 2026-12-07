# Module 03: Calculus and Optimisation Foundations

> **New to this material?** Start with the [Beginner learning guide](../beginner-learning-guide.md) for help with mathematical notation, formulas, technical vocabulary and code examples.

> **Visual revision:** [Open the course gallery](../visual-learning-gallery.md) for a labelled chart, concept prompt and revision questions linked to this module.


**Stage:** Mathematical foundations  
**Suggested duration:** 2 weeks | **Study effort:** 20–30 hours  
**Level:** Beginner to intermediate calculus, with computational extensions  
**Prerequisites:** Modules 00, 01 and 02; algebra, functions, vectors, matrices and least-squares regression

## Purpose

Modules 00 to 02 established how to frame machine learning problems, write Python programs and represent data and models using linear algebra. Module 03 connects those skills to optimisation: how a model can adjust its parameters to reduce an objective such as prediction error.

Calculus describes how functions change. Optimisation uses that information to identify useful parameter values. In machine learning, gradients provide a practical direction for changing model parameters to reduce loss.

The central example throughout this module is linear regression. Learners derive its loss and gradients, implement gradient descent using NumPy, check their derivatives numerically and compare the fitted model with the least-squares solution developed in Module 02.

## Learning outcomes

By the end of this module, you should be able to:

1. Explain functions, limits and continuity and relate limits to derivative definitions.
2. Differentiate basic functions and interpret derivatives as rates of change.
3. Calculate partial derivatives, gradients and directional derivatives.
4. Apply the chain rule and trace derivatives through a computational graph.
5. Explain and calculate Jacobians and Hessians for small functions.
6. Use first- and second-order Taylor approximations.
7. Implement gradient descent and explain the effect of learning-rate choice.
8. Identify convex objectives and distinguish local from global minima.
9. Formulate simple equality- and inequality-constrained optimisation problems.
10. Approximate derivatives with finite differences and validate analytical gradients.
11. Train and evaluate a multivariable linear regression model using NumPy gradient descent.
12. Explain when the gradient-descent solution should agree with a least-squares solution and why numerical results require validation.

## Connection to previous modules

| Prior knowledge | Module 03 connection |
|---|---|
| Python functions, arrays and tests from Module 01 | Implement objective functions, gradients and optimisation routines |
| Vectors and matrix multiplication from Module 02 | Express predictions and gradients compactly |
| Least-squares regression from Module 02 | Compare iterative training with a direct numerical solution |
| Train, validation and test splits from Module 00 | Evaluate optimisation without leaking test information |

The capstone uses the same linear model in two forms:

$$
\\hat{y}=Xw+b
$$

and the half mean squared error objective:

$$
J(w,b)=\\frac{1}{2m}\\sum_{i=1}^{m}(\\hat y_i-y_i)^2
$$

The factor one half simplifies differentiation. With residual vector $r=Xw+b-y$, the gradients are:

$$
\\nabla_w J=\\frac{1}{m}X^Tr,
\\qquad
\\frac{\\partial J}{\\partial b}=\\frac{1}{m}\\sum_{i=1}^{m}r_i
$$

## Lesson sequence

| Lesson | Main concepts | Evidence |
|---|---|---|
| 1. Functions, limits and continuity | Inputs, outputs, limits, continuity and composite functions | Function plots and limit reasoning |
| 2. Derivatives and rates of change | Difference quotients and differentiation rules | Analytical and numerical slopes |
| 3. Partial derivatives and gradients | Multivariable functions, gradients and directional change | Verified gradient calculations |
| 4. Chain rule and computational graphs | Composite derivatives and backward propagation | Annotated regression graph |
| 5. Jacobians and Hessians | First- and second-order multivariable derivatives | Jacobian and curvature calculations |
| 6. Taylor approximation | Local linear and quadratic approximations | Approximation comparison plots |
| 7. Gradient descent and learning rates | Iterative updates, convergence and diagnostics | Working optimiser |
| 8. Convexity and optimisation | Curvature, stationary points and least squares | Convexity analysis |
| 9. Constrained optimisation | Feasible sets and Lagrange multipliers | Small constrained problem |
| 10. Numerical differentiation and gradient checking | Finite differences, numerical precision and verification | Passing gradient check |

## Learning materials

- [All ten lessons](lessons.md)
- [Worked mathematical examples](worked-examples.md)
- [Exercises and worked solutions](exercises-solutions.md)
- [Case study: service-delivery planning](case-study.md)
- [Assessment, answer key and rubric](assessment.md)
- [Portfolio project: gradient descent from scratch](project.md)

## Practical notebooks

1. [Notebook 07: Functions and derivatives](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/07_functions_and_derivatives.ipynb)
2. [Notebook 08: Gradients and computational graphs](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/08_gradients_and_computational_graphs.ipynb)
3. [Notebook 09: Gradient descent and linear regression](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/09_gradient_descent_linear_regression.ipynb)

## Reusable Python package

The package in [src/module03](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/tree/main/src/module03) contains:

- Numerical derivatives, partial derivatives, Jacobians and Hessians.
- First- and second-order Taylor approximation.
- Analytical linear regression loss and gradients.
- Central finite-difference numerical gradients and gradient checking.
- General gradient descent and a linear regression trainer.
- Regression evaluation metrics.

The implementation is intentionally based on NumPy. The objective is to understand the algorithm rather than hide it behind a high-level estimator.

## Suggested two-week study plan

| Study block | Focus | Deliverable |
|---|---|---|
| Days 1–2 | Functions, limits and single-variable derivatives | Notebook 07 and derivative exercises |
| Days 3–4 | Partial derivatives, gradients and chain rule | First half of Notebook 08 |
| Days 5–6 | Jacobians, Hessians and Taylor approximation | Completed Notebook 08 |
| Days 7–8 | Gradient descent, learning rates and convexity | Optimisation experiments |
| Day 9 | Constraints and gradient checking | Constraint worksheet and gradient-check report |
| Day 10 | Capstone integration | Executed Notebook 09 and project report |

The schedule is a guide. Spend extra time on algebra and array shapes if the gradient derivations are not yet comfortable.

## Completion standard

To complete this module, derive the linear regression gradients, implement the updates without a machine learning estimator, demonstrate a decreasing loss curve, pass numerical gradient checking, compare the result against least squares and explain any difference. A model that runs without a verified derivative and a held-out evaluation is not a complete submission.

## Software and installation

Use Python 3.11 or later. Install the course lab dependencies from the repository root:

~~~bash
python -m pip install -r requirements-labs.txt
~~~

Run the tests:

~~~bash
PYTHONPATH=src python -m pytest tests/test_module03_calculus.py tests/test_module03_gradients.py tests/test_module03_optimisation.py tests/test_module03_evaluation.py -q
~~~

Open notebooks using JupyterLab or the notebook interface in your preferred editor. The automated course workflow also executes all three notebooks.


## Next step

Continue to [Module 04: Probability and Statistics](../module-04/index.md). Review the completion standard above before progressing.

## Continue through the course

<div class="module-path-nav" markdown>

<div markdown>

<span class="path-label">PREVIOUS MODULE</span>

[Module 02: Linear Algebra for Machine Learning](../module-02/index.md)

</div>

<div markdown>

<span class="path-label">NEXT MODULE</span>

[Module 04: Probability and Statistics](../module-04/index.md)

</div>

</div>
