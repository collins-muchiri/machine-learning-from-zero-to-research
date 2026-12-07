# Module 03 exercises and worked solutions

Attempt each problem before opening the solution. Show enough working that another learner can follow the reasoning.

## Part A. Functions, limits and derivatives

### Exercise 1

Evaluate $f(3)$ for $f(x)=2x^2-5x+1$. State whether this polynomial is continuous at 3.

<details><summary>Worked solution</summary>

$f(3)=2(9)-15+1=4$. Every polynomial is continuous for every real input, so it is continuous at 3.

</details>

### Exercise 2

Find $\\lim_{x\\to 2}(x^2-4)/(x-2)$.

<details><summary>Worked solution</summary>

Factor the numerator: $(x-2)(x+2)/(x-2)=x+2$ for $x\\ne2$. The limit is 4. The original expression is undefined at 2, so it has a removable discontinuity there.

</details>

### Exercise 3

Differentiate $f(x)=5x^4-3x^2+7$ and evaluate the derivative at 2.

<details><summary>Worked solution</summary>

$f'(x)=20x^3-6x$. At 2, the derivative is $160-12=148$.

</details>

### Exercise 4

A cost function is $C(q)=q^2+6q+40$. Find the marginal cost at $q=8$ and explain its units if cost is measured in KES and q in activities.

<details><summary>Worked solution</summary>

$C'(q)=2q+6$, so $C'(8)=22$. The units are KES per additional activity unit.

</details>

## Part B. Multivariable calculus

### Exercise 5

For $f(x,y)=2x^2+xy+4y^2$, calculate both partial derivatives and the gradient at $(1,2)$.

<details><summary>Worked solution</summary>

$f_x=4x+y$ and $f_y=x+8y$. At $(1,2)$, the gradient is $[8,17]^T$.

</details>

### Exercise 6

For $f(x,y)=x^2y+3y$, calculate the directional derivative at $(1,2)$ in the direction $u=[3,4]^T$.

<details><summary>Worked solution</summary>

The gradient is $[2xy,x^2+3]^T$. At $(1,2)$ it is $[4,4]^T$. The unit direction is $[3/5,4/5]^T$. The directional derivative is $4(3/5)+4(4/5)=28/5$.

</details>

### Exercise 7

Let $f(x,y)=[x^2+y,xy]^T$. Write its Jacobian and evaluate it at $(2,3)$.

<details><summary>Worked solution</summary>

The Jacobian is $[[2x,1],[y,x]]$. At $(2,3)$ it is $[[4,1],[3,2]]$.

</details>

### Exercise 8

Find the Hessian of $f(x,y)=3x^2+2xy+5y^2$ and determine whether it is positive definite.

<details><summary>Worked solution</summary>

The Hessian is $[[6,2],[2,10]]$. Its leading principal minors are 6 and $60-4=56$, both positive. It is positive definite, so the quadratic is strictly convex.

</details>

## Part C. Chain rule and Taylor approximation

### Exercise 9

Let $u=4x-1$ and $y=u^2$. Differentiate y with respect to x.

<details><summary>Worked solution</summary>

$dy/du=2u$ and $du/dx=4$. Therefore $dy/dx=8u=8(4x-1)$.

</details>

### Exercise 10

A function has value 5 and gradient $[2,1]^T$ at a point. Calculate its first-order approximation for displacement $[0.2,-0.1]^T$.

<details><summary>Worked solution</summary>

$5+[2,1][0.2,-0.1]^T=5+0.4-0.1=5.3$.

</details>

## Part D. Optimisation

### Exercise 11

Minimise $J(w)=(w-5)^2$ using one gradient descent update from $w_0=1$ with learning rate 0.2.

<details><summary>Worked solution</summary>

$J'(w)=2(w-5)$. At 1 the gradient is -8. The update is $1-0.2(-8)=2.6$.

</details>

### Exercise 12

Explain what may happen if the learning rate is much too large.

<details><summary>Worked solution</summary>

Updates may overshoot the minimum. The loss can oscillate, increase or become non-finite. Reduce the learning rate and inspect the loss history and parameter scale.

</details>

### Exercise 13

Show that $f(x)=4x^2-8x+9$ is convex.

<details><summary>Worked solution</summary>

$f''(x)=8$, which is positive everywhere. The function is strictly convex and has a unique global minimum at the stationary point $x=1$.

</details>

### Exercise 14

Minimise $x^2+y^2$ subject to $x+y=6$.

<details><summary>Worked solution</summary>

By symmetry or a Lagrange multiplier, the optimum has $x=y=3$. The minimum value is 18.

</details>

## Part E. Numerical verification

### Exercise 15

For $f(x)=x^3$, use the central difference formula at x=2 with h=0.01. Compare with the analytical derivative.

<details><summary>Worked solution</summary>

The analytical derivative is $3x^2=12$. The central approximation is $[2.01^3-1.99^3]/0.02=12.0001$. The small difference is truncation error.

</details>

### Exercise 16

A gradient check reports a large relative error. List four possible causes.

<details><summary>Worked solution</summary>

Possible causes include an incorrect analytical derivative, inconsistent loss scaling, a parameter-order or shape error, an incorrect finite-difference step, a non-smooth objective at the check point, or an implementation bug in the objective.

</details>

## Coding exercises

1. Write a NumPy function that computes the derivative of a scalar function using central differences.
2. Calculate a numerical gradient for $f(\\theta)=\\theta^T\\theta$ and compare with $2\\theta$.
3. Implement one gradient descent update for a one-dimensional quadratic.
4. Train a linear regression model and compare its parameters with a least-squares reference.
5. Change one component of the analytical regression gradient and verify that gradient checking detects the error.

## Reflection prompts

- When is a closed-form least-squares solution preferable to gradient descent?
- Why can two parameter vectors give nearly identical predictions?
- Why is low training loss not evidence of generalisation?
- What additional evidence would be needed before using a predictive model to allocate public resources?
