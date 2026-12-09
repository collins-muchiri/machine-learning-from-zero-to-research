# Module 11 exercises and solutions

Complete the questions before opening the solutions. The problems progress from foundational calculations to algorithm selection and research judgement.

## Part A: Foundational exercises

### Exercise 1: Conditioning

A positive diagonal matrix has diagonal entries 3 and 15. Calculate its spectral condition number. State what the number says and what it does not say.

### Exercise 2: Batch gradients

Five per-observation gradients are 1, 3, 5, 7 and 9. Calculate the full-batch gradient and the mini-batch gradient for the first three observations.

### Exercise 3: Momentum

Using \(v_t=0.6v_{t-1}+g_t\), with v₀=0, calculate the first two velocities when the gradients are 5 and -1.

### Exercise 4: Learning-rate decay

An exponential schedule starts at 0.5 and uses k=0.2. Calculate the rate at step 5 to three decimal places.

### Exercise 5: Proximal thresholding

Apply a soft threshold of 0.4 to -1.1, 0.3 and 0.6. Show the sign and magnitude operation.

## Part B: Applied mathematical exercises

### Exercise 6: Coordinate descent

For J(x,y)=(x-2)²+3(y+1)², find the minimiser with respect to x while y is fixed. Then find the minimiser with respect to y while x is fixed. Does the order change the solution for this separable objective?

### Exercise 7: Newton's method

For J(w)=one-half times (w-5)², calculate one Newton step from w₀=1. Explain why the result is exact.

### Exercise 8: Feasibility

A resource allocation requires x₁+x₂≤12, x₁≥2 and x₂≥0. Determine whether (5,6), (8,5) and (1,4) are feasible.

### Exercise 9: Pareto dominance

Three models have (error, latency) values A=(4,20), B=(5,15), C=(6,30), where lower is better. Identify any dominated model and justify your answer.

### Exercise 10: Search leakage

A researcher runs 100 hyperparameter configurations and chooses the configuration with the lowest test error. Explain the problem and propose a corrected evaluation sequence.

## Part C: Intermediate and advanced exercises

### Exercise 11: Select an optimiser

You have a small smooth convex objective with an accurate gradient and a modest number of parameters. Compare the reasons to try BFGS and mini-batch SGD. What additional information would influence your choice?

### Exercise 12: Adaptive optimiser caution

A colleague says, “Adam always converges faster than SGD and is guaranteed to find the global minimum.” Explain at least three problems with this statement.

### Exercise 13: Experimental design

Design an experiment comparing momentum SGD and Adam. List the factors that should be held constant, the diagnostics to record and the limitations of a single random seed.

### Exercise 14: Constraint and penalty

Explain the difference between requiring the L2 norm of w to be at most c and adding λ times the squared L2 norm of w to the objective. Under what circumstances may the two formulations be related?

### Exercise 15: Convergence diagnosis

An optimisation run stops because the change in objective is smaller than a tolerance, but the gradient norm remains large. Give at least three possible explanations and describe what you would inspect next.

---

# Solutions and reasoning

## Solution 1

The condition number is 15/3=5. The largest singular value is five times the smallest. It indicates relative scale disparity for this matrix and norm. It does not alone describe every aspect of algorithm performance or guarantee convergence.

## Solution 2

The full-batch gradient is:

\[
(1+3+5+7+9)/5=25/5=5.
\]

The first-three mini-batch gradient is:

\[
(1+3+5)/3=9/3=3.
\]

The mini-batch value differs because it uses only a subset.

## Solution 3

First velocity:

\[
v_1=0.6(0)+5=5.
\]

Second velocity:

\[
v_2=0.6(5)-1=2.
\]

The previous positive direction is partly retained, so the second velocity remains positive even though the current gradient is negative.

## Solution 4

\[
\eta_5=0.5e^{-0.2(5)}
=0.5e^{-1}
\approx0.184.
\]

The learning rate decreases because the exponent becomes more negative as the step increases.

## Solution 5

- -1.1 becomes -max(1.1-0.4,0)=-0.7.
- 0.3 becomes zero because its magnitude is below 0.4.
- 0.6 becomes 0.6-0.4=0.2.

## Solution 6

For fixed y, the x-dependent term is (x-2)², minimised at x=2. For fixed x, the y-dependent term is 3(y+1)², minimised at y=-1. Because the terms are separable, the order does not change the final minimiser (2,-1).

## Solution 7

The derivative is w-5 and the Hessian is 1. At w=1, the Newton direction solves p=-(1-5)=4. The update is 1+4=5. The objective is quadratic with constant positive curvature, so the local quadratic model is the exact objective.

## Solution 8

- (5,6): feasible because the sum is 11, x₁ is at least 2, and x₂ is non-negative.
- (8,5): infeasible because the sum is 13, greater than 12.
- (1,4): infeasible because x₁ is below its lower bound 2.

## Solution 9

C is dominated by A because A has lower error (4<6) and lower latency (20<30). A and B are non-dominated: A has lower error, while B has lower latency.

## Solution 10

The test set has become part of model selection, so its reported error is optimistically biased as an estimate of future performance. Separate data into training, validation and final test roles. Tune configurations using training folds and validation performance. Select the configuration, refit according to the protocol, and evaluate once on the untouched test set.

## Solution 11

BFGS may be attractive for a smooth, modest-dimensional objective because it uses gradient information to build a curvature approximation. Mini-batch SGD is more attractive when data are large and gradients can be estimated from batches. Choice also depends on objective structure, gradient cost, noise, constraints, memory, required precision and wall-clock budget.

## Solution 12

Adam is not universally faster; performance depends on the objective and settings. Convergence guarantees require assumptions and may not apply to arbitrary non-convex objectives. Reddi, Kale and Kumar show a counterexample to convergence for Adam and propose AMSGrad. Global optimality cannot be claimed for a general non-convex objective.

## Solution 13

Hold fixed the data split, model, preprocessing, objective, batch construction where comparable, stopping rules, compute environment and validation metric. Record learning rates, schedules, updates, loss, gradient norm, time and validation results. Repeat across several seeds where stochasticity matters. A single seed gives no estimate of run-to-run variability.

## Solution 14

The hard constraint restricts the feasible parameter set to vectors whose norm is at most c. The penalty changes the objective by adding a cost for larger norms. In convex settings, certain penalty and constraint formulations can correspond through a suitable Lagrange multiplier, but the value of the multiplier and conditions matter. They are not generally interchangeable by choosing an arbitrary lambda.

## Solution 15

Possible explanations include a learning rate that is too small, a flat or poorly conditioned region, finite-precision effects, a plateau, a stopping tolerance that is too loose, or noisy objective estimates. Inspect the gradient norm history, step sizes, parameter changes, precision, objective evaluations and whether the objective is deterministic. Consider alternative stopping rules and a different optimiser only after diagnosing the cause.
