# Module 03 worked examples

Each example shows the mathematical steps and the computational interpretation. Work through the derivation before consulting the answer.

## Example 1. Limit and continuity

Evaluate:

$$
\\lim_{x\\to 2}(x^2+3x)
$$

Polynomials are continuous everywhere, so substitute the limiting input:

$$
2^2+3(2)=10
$$

The limit is 10. The function value at 2 is also 10, so the function is continuous there.

## Example 2. Power rule and marginal change

Let total cost be $C(q)=4q^2+10q+100$, where $q$ is an activity-volume measure.

Differentiate:

$$
C'(q)=8q+10
$$

At $q=5$, the marginal rate is 50 cost units per additional activity unit. This is a local model of change, not necessarily the exact cost of a finite additional activity.

## Example 3. Partial derivatives

For:

$$
f(x,y)=x^2+3xy+y^2
$$

Differentiate each variable separately:

$$
f_x=2x+3y,\\qquad f_y=3x+2y
$$

At $(2,1)$:

$$
\\nabla f(2,1)=
\\begin{bmatrix}7\\\\8\\end{bmatrix}
$$

The gradient norm is $\\sqrt{7^2+8^2}=\\sqrt{113}$. Its negative direction is the steepest local descent direction.

## Example 4. Chain rule

Let $u=2x+1$ and $y=u^3$.

Then:

$$
\\frac{dy}{du}=3u^2,\\qquad\\frac{du}{dx}=2
$$

So:

$$
\\frac{dy}{dx}=6(2x+1)^2
$$

At $x=1$, the derivative is 54.

## Example 5. Jacobian

For:

$$
f(x,y)=
\\begin{bmatrix}
x^2+y\\\\xy
\\end{bmatrix}
$$

The Jacobian is:

$$
J_f(x,y)=
\\begin{bmatrix}
2x&1\\\\y&x
\\end{bmatrix}
$$

At $(2,3)$:

$$
J_f(2,3)=
\\begin{bmatrix}
4&1\\\\3&2
\\end{bmatrix}
$$

The first row describes changes in the first output; the second row describes changes in the second output.

## Example 6. Hessian and curvature

For $f(x,y)=x^2+3xy+y^2$:

$$
H=
\\begin{bmatrix}2&3\\\\3&2\\end{bmatrix}
$$

Its eigenvalues are 5 and -1. Since one is positive and one is negative, the Hessian is indefinite. The stationary point at the origin is a saddle point, not a local minimum.

## Example 7. Taylor approximation

Suppose at an expansion point the function value is 4, gradient is $[2,-1]^T$, and Hessian is:

$$
H=\\begin{bmatrix}4&0\\\\0&2\\end{bmatrix}
$$

For displacement $\\Delta=[0.1,0.2]^T$, first-order approximation:

$$
4+[2,-1]\\begin{bmatrix}0.1\\\\0.2\\end{bmatrix}=4
$$

Second-order approximation adds:

$$
\\frac12\\Delta^TH\\Delta
=\\frac12(4(0.1)^2+2(0.2)^2)=0.06
$$

So the second-order estimate is 4.06.

## Example 8. One gradient descent update

Minimise $J(w)=(w-4)^2$. Its derivative is $2(w-4)$.

Starting at $w_0=0$ with learning rate $\\alpha=0.1$:

$$
w_1=0-0.1(2(0-4))=0.8
$$

The loss decreases from 16 to 10.24. Repeated updates move the parameter towards 4.

## Example 9. Linear regression gradient

Take:

$$
X=\\begin{bmatrix}1\\\\2\\end{bmatrix},\\quad
y=\\begin{bmatrix}2\\\\4\\end{bmatrix},\\quad w=1,\\quad b=0
$$

Predictions are $[1,2]^T$ and residuals are $[-1,-2]^T$.

With half-MSE:

$$
J=\\frac{1}{4}(1+4)=1.25
$$

Gradients:

$$
\\frac{dJ}{dw}=\\frac12(1(-1)+2(-2))=-2.5
$$

$$
\\frac{dJ}{db}=\\frac12(-1-2)=-1.5
$$

At learning rate 0.1, the next parameters are $w=1.25$ and $b=0.15$.

## Example 10. Convex least squares

For $J(\\theta)=\\|A\\theta-y\\|^2/(2m)$:

$$
\\nabla^2J=\\frac{1}{m}A^TA
$$

For any vector $v$:

$$
v^T\\nabla^2Jv=\\frac{1}{m}(Av)^T(Av)
=\\frac{1}{m}\\|Av\\|^2\\ge0
$$

The Hessian is positive semidefinite and the objective is convex. It is strictly convex when $A$ has full column rank.

## Example 11. Equality constraint

Minimise $f(x,y)=x^2+y^2$ subject to $x+y=2$.

Define:

$$
\\mathcal L=x^2+y^2+\\lambda(x+y-2)
$$

Stationarity gives $2x+\\lambda=0$, $2y+\\lambda=0$, and $x+y=2$. Thus $x=y=1$, $\\lambda=-2$, with minimum objective 2.

## Example 12. Central finite difference

For $f(x)=x^2$ at $x=3$:

$$
\\frac{f(3+h)-f(3-h)}{2h}
=\\frac{(3+h)^2-(3-h)^2}{2h}=6
$$

For this quadratic, central difference gives the exact derivative for any nonzero $h$ in exact arithmetic. In floating-point arithmetic, the result is still affected by round-off.



## Complete worked walkthroughs

### Walkthrough A: Perform one gradient descent update

Minimise f(w) = (w - 3)^2. Its derivative is f'(w) = 2(w - 3). Start at w_0 = 0 and use learning rate eta = 0.1.

1. Evaluate the gradient at the current value: f'(0) = 2(0 - 3) = -6.
2. Apply the update: w_1 = w_0 - eta f'(w_0) = 0 - 0.1(-6) = 0.6.
3. Evaluate the new loss: f(0.6) = (0.6 - 3)^2 = 5.76.
4. Compare with the starting loss: f(0) = 9. The update reduced the loss.

The negative gradient points toward increasing w, so subtracting the gradient moves the parameter to the right. The minimum is at w = 3, where the gradient is zero. Repeating the update approaches the minimum for this learning rate.

**Check:** A much larger learning rate can jump across the minimum and may cause oscillation or divergence. Always inspect the loss curve rather than assuming that a larger step is faster.

### Walkthrough B: Verify a derivative numerically

Let f(x) = x squared. The exact derivative is f'(x) = 2x, so f'(2) = 4.

Use the central finite-difference approximation with h = 0.001:

[f(2 + h) - f(2 - h)] / (2h)
= [4.004001 - 3.996001] / 0.002
= 4.

The numerical estimate agrees with the analytical derivative to the displayed precision. In code, compare several coordinates and use a scale-aware tolerance. Very small h can amplify floating-point cancellation; very large h introduces approximation error.

**Check:** A gradient check is a debugging tool for an implementation. It does not prove that the objective is scientifically appropriate.
