# Module 03 assessment and marking rubric

## Assessment blueprint

| Component | Weight | Evidence |
|---|---:|---|
| Mathematical concepts and explanations | 15% | Concept checks and written responses |
| Derivatives, partial derivatives and gradients | 15% | Correct worked calculations |
| Chain rule, Jacobians, Hessians and Taylor approximation | 15% | Derivations and numerical examples |
| Optimisation and convexity | 15% | Learning-rate experiment and curvature analysis |
| Numerical differentiation and gradient checking | 10% | Verified gradient report |
| NumPy capstone | 25% | Executable implementation and evaluation |
| Documentation and reflection | 5% | Reproducibility and limitations |
| **Total** | **100%** | |

Suggested pass mark: 70%. Learners should also meet the minimum standard for the capstone and gradient verification rather than relying on a high quiz score alone.

## Knowledge check

Select one answer for each question.

1. A derivative at a point is best interpreted as:
   - A. Total accumulated output
   - B. Instantaneous rate of change
   - C. Average of all function values
   - D. Function domain

2. The partial derivative with respect to x is calculated by:
   - A. Changing every variable together
   - B. Holding other variables fixed
   - C. Setting x to zero
   - D. Removing the function output

3. The gradient of a scalar function:
   - A. Contains one component per input variable
   - B. Always has two components
   - C. Is the Hessian
   - D. Is always zero at every point

4. The chain rule is used to:
   - A. Add matrices
   - B. Differentiate composite functions
   - C. Standardise features
   - D. Split datasets

5. For a vector-valued function, the Jacobian contains:
   - A. Second derivatives only
   - B. First partial derivatives of each output
   - C. Model predictions only
   - D. Eigenvalues only

6. The Hessian contains:
   - A. Second-order partial derivatives
   - B. Residuals
   - C. Dataset labels
   - D. Learning rates

7. The second-order Taylor approximation includes:
   - A. Only the function value
   - B. A gradient term and a Hessian curvature term
   - C. Only the learning rate
   - D. A random parameter update

8. Gradient descent updates parameters by moving:
   - A. Along the positive gradient
   - B. Opposite the gradient
   - C. To a random point
   - D. To the largest parameter

9. A learning rate that is too large can:
   - A. Guarantee the global minimum
   - B. Cause overshooting or divergence
   - C. Remove the need for gradients
   - D. Make the loss convex

10. For a convex objective:
   - A. Every local minimum is global
   - B. Every point is a minimum
   - C. The gradient is always zero
   - D. The Hessian must be negative definite

11. A feasible solution to a constrained problem:
   - A. Has the smallest possible objective automatically
   - B. Satisfies the stated constraints
   - C. Must be at the origin
   - D. Must be unconstrained

12. Central finite differences estimate a derivative using:
   - A. A point on only one side
   - B. Function values on both sides of the point
   - C. A matrix inverse
   - D. The model test score

### Answer key

| Question | Answer | Explanation |
|---:|:---:|---|
| 1 | B | A derivative is the limiting local rate of change. |
| 2 | B | Other independent variables are held fixed. |
| 3 | A | The gradient collects all first partial derivatives. |
| 4 | B | The chain rule differentiates nested functions. |
| 5 | B | Jacobian rows correspond to output components. |
| 6 | A | The Hessian collects second partial derivatives. |
| 7 | B | The quadratic term uses the Hessian. |
| 8 | B | Subtracting the gradient moves in a local descent direction. |
| 9 | B | Excessive steps can overshoot or diverge. |
| 10 | A | A local minimum of a convex function is global. |
| 11 | B | Feasibility means all constraints are satisfied. |
| 12 | B | Central differences use symmetric perturbations. |

## Applied assessment

### Section A. Written reasoning (20 points)

1. Explain why limits are used in the definition of a derivative. (5)
2. Distinguish a gradient from a Hessian. (5)
3. Explain why convexity is useful but does not make every learning rate safe. (5)
4. Explain why a passing gradient check is not proof of model validity. (5)

### Section B. Mathematical work (30 points)

1. Differentiate $f(x)=4x^3-5x+2$. (5)
2. Calculate the gradient of $f(x,y)=x^2+2xy+3y^2$ at $(1,2)$. (8)
3. Find the Hessian of the same function and classify its curvature. (7)
4. Perform one gradient descent update for $J(w)=(w-2)^2$ from $w=0$ using learning rate 0.25. (5)
5. State the central finite-difference formula and one numerical limitation. (5)

### Section C. Practical implementation (50 points)

Submit the capstone in project.md. The work must include analytical gradients, NumPy training, a gradient check, least-squares comparison, held-out evaluation, tests and limitations.

## Capstone rubric

| Criterion | Points | Full-credit standard |
|---|---:|---|
| Mathematical derivation | 8 | Loss and gradients derived consistently |
| Code structure and validation | 7 | Clear functions, shapes and finite-value checks |
| Optimisation implementation | 10 | Correct updates, history and stopping diagnostics |
| Gradient verification | 8 | Numerical comparison, tolerance and interpretation |
| Evaluation and benchmark | 7 | Test metrics and least-squares comparison |
| Reproducibility and communication | 5 | Fixed seed, instructions, plots and limitations |
| Documentation and reflection | 5 | Clear technical explanation and responsible interpretation |
| **Total** | **50** | |

## Performance levels

- **Excellent (90–100):** Correct derivations, robust implementation, strong numerical verification, thoughtful diagnostics and clear limitations.
- **Proficient (70–89):** Correct core mathematics and working implementation with minor gaps in diagnostics or explanation.
- **Developing (50–69):** Partial implementation or conceptual weaknesses; gradient verification or evaluation is incomplete.
- **Beginning (below 50):** Major mathematical or implementation errors; results cannot be reproduced or validated.

## Academic integrity and responsible work

Use synthetic or appropriately licensed datasets. Attribute external material and explain any code adapted from other sources. Do not place personal or sensitive beneficiary information in public notebooks. Report failed experiments as well as successful ones.
