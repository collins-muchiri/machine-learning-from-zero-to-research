# Module 03 lessons: Calculus and Optimisation Foundations

This guide contains the ten core lessons. Work through the mathematical example before using code. In each lesson, write down the meaning of every symbol and check dimensions when vectors or matrices appear.

---


## Visual roadmap

Use this map to see how the module's ideas connect. Read the explanation, trace the example, run the linked practical, attempt the questions, and record one limitation before moving on.

~~~mermaid
flowchart TD
 A[Define objective or loss] --> B[Compute gradient]
 B --> C[Choose learning rate]
 C --> D[Update parameters]
 D --> E{Has stopping rule been met?}
 E -- No --> B
 E -- Yes --> F[Check loss and gradient behaviour]
~~~

![Quadratic loss curve with successive gradient descent steps moving toward a low-loss point.](../assets/learning/module-03-gradient-descent.svg)

*Each update uses the gradient at the current parameter value. A learning rate that is too large can overshoot or diverge.*

**Follow-up materials:** [Worked examples](worked-examples.md) | [Exercises and solutions](exercises-solutions.md) | [Case study](case-study.md) | [Assessment](assessment.md) | [Project brief](project.md)  
**Practical notebooks:** [Notebook 1](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/07_functions_and_derivatives.ipynb) | [Notebook 2](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/08_gradients_and_computational_graphs.ipynb) | [Notebook 3](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/09_gradient_descent_linear_regression.ipynb)


## Lesson 1. Functions, limits and continuity

### Learning objectives

- Explain a function as a mapping from inputs to outputs.
- Identify domain, range, independent variable and dependent variable.
- Evaluate simple linear, quadratic and composite functions.
- Explain a limit and the condition for continuity at a point.
- Relate continuity and limits to the definition of a derivative.

### 1.1 Functions as models

A function describes a rule that maps an input to an output. For example:

$$
f(x)=2x+3
$$

If $x=4$, then $f(4)=11$. The domain is the set of valid inputs; the range is the set of outputs the function can produce.

Functions can represent physical quantities, costs, demand, prediction rules and model loss. In linear regression, the prediction function maps features and parameters to predictions:

$$
\\hat y=Xw+b
$$

The loss function then maps a choice of parameters to a single number measuring prediction error.

### 1.2 Function families: what they are, where they come from and how to recognise them

A **function** is a rule that takes an input and produces exactly one output for that input. Think of it as a machine: put a value in, apply the rule, and get a result.

For example, the rule "multiply by 2, then add 3" is written:

$$
f(x)=2x+3
$$

Here, $x$ is the input, $f(x)$ is the output, 2 is the multiplier and 3 is added afterwards. If $x=4$, then $f(4)=2(4)+3=11$. A graph shows what happens to the output as the input changes.

#### A. Linear functions

**Meaning:** A linear relationship changes at a constant rate. Every one-unit increase in the input produces the same change in the output.

A common form is:

$$
f(x)=mx+c
$$

- $x$ is the input.
- $f(x)$ is the output.
- $m$ is the slope or rate of change: how much the output changes when the input increases by one.
- $c$ is the intercept: the output when the input is zero.

**Where it comes from:** Suppose a programme spends KES 500 for every activity and also pays a fixed KES 2,000 setup cost. The variable cost is $500x$ and the fixed cost is 2,000. Add them to get $C(x)=500x+2000$. The formula is simply fixed amount plus constant cost per activity.

**Worked example:** With 4 activities, $C(4)=500(4)+2000=4000$. One extra activity always adds KES 500.

**How to recognise it:** The input appears only to power 1. Its graph is a straight line, and equal increases in $x$ produce equal changes in the output.

**Terminology note:** In everyday machine-learning teaching, $mx+c$ is often called a linear model. Strictly, a mathematical linear function has no intercept and passes through the origin: $f(x)=mx$. The form $mx+c$ is an *affine* function. Both terms are common in books and software.

#### B. Quadratic functions

**Meaning:** A quadratic function contains an input squared, $x^2$:

$$
f(x)=ax^2+bx+c,\qquad a\ne0
$$

It describes a relationship whose rate of change changes steadily. Its graph is a U-shape or upside-down U, called a **parabola**.

**Where it comes from:** Squaring appears when a quantity is multiplied by itself, such as the area of a square with side $x$: $A=x\times x=x^2$. It also appears in machine learning because squared prediction error is $(\hat y-y)^2$.

**Worked example:** Let $f(x)=x^2-4x+3$.

| Input $x$ | Calculation | Output |
|---:|---|---:|
| 0 | $0^2-4(0)+3$ | 3 |
| 1 | $1^2-4(1)+3$ | 0 |
| 2 | $2^2-4(2)+3$ | -1 |
| 3 | $3^2-4(3)+3$ | 0 |
| 4 | $4^2-4(4)+3$ | 3 |

The output falls, reaches -1 at $x=2$, then rises. Because $a=1$ is positive, the parabola opens upward. If $a$ were negative, it would open downward.

**How to recognise it:** Look for an $x^2$ term and no higher power such as $x^3$. If $a>0$, the graph opens upward and has a minimum. If $a<0$, it opens downward and has a maximum. A larger absolute value of $a$ makes the curve narrower.

**How to find the turning point:** For $ax^2+bx+c$, the vertex input is $x=-b/(2a)$. Here, $a=1$ and $b=-4$, so $x=2$ and $f(2)=-1$. Later lessons derive turning points using derivatives; completing the square gives another derivation.

#### C. Polynomial functions

**Meaning:** A polynomial is a sum of terms in which the input is raised to non-negative whole-number powers and multiplied by constants.

$$
f(x)=a_nx^n+a_{n-1}x^{n-1}+\cdots+a_1x+a_0
$$

Examples are $3x+2$, $x^2-4x+3$ and $2x^3-x+5$. Linear and quadratic functions are therefore special cases of polynomials.

**Where it comes from:** Polynomials are built by adding and scaling powers of an input. They can represent straight trends, curves and more complex smooth shapes, while remaining relatively easy to calculate and differentiate.

**How to recognise it:** Find the highest power of $x$. Power 1 is linear/affine, power 2 is quadratic, and power 3 is cubic. The input is not in an exponent: $x^2$ is polynomial, while $2^x$ is exponential.

#### D. Exponential functions

**Meaning:** In an exponential function, the input appears in the exponent:

$$
f(x)=a^x,\qquad a>0,\ a\ne1
$$

The base is repeatedly multiplied by itself. For example, $2^3=2\times2\times2=8$. When $x$ increases by one, the output is multiplied by 2, rather than having 2 added to it.

**Where it comes from:** Exponential relationships describe repeated percentage growth or decay. If a quantity grows by 10% each period, multiply by $1.10$ each period. Starting at 100 gives $Q(t)=100(1.10)^t$.

**Worked example:** $Q(0)=100$, $Q(1)=110$, and $Q(2)=121$. The increases are 10 and then 11 because each period adds 10% of the current amount.

**How to recognise it:** The variable is in the exponent. For base $a>1$, it grows; for $0<a<1$, it decays.

#### E. Logarithmic functions

**Meaning:** A logarithm asks: "To what power must I raise the base to get this number?"

$$
y=\log_a(x)\quad\Longleftrightarrow\quad a^y=x
$$

For example, $\log_2(8)=3$ because $2^3=8$. A logarithm reverses exponentiation, so logarithmic and exponential functions are inverses.

**Where it comes from:** It helps find how many repeated growth periods were needed to reach a value. Logarithms also turn multiplication into addition: $\log(ab)=\log(a)+\log(b)$ for positive inputs and a consistent base.

**How to recognise it:** Look for $\log(x)$ or $\ln(x)$. For real-valued logarithms, the input must be positive. The graph of $\log_a(x)$ for $a>1$ increases slowly and passes through $(1,0)$.

#### F. Multivariable functions

**Meaning:** A multivariable function uses two or more inputs to calculate one output.

$$
C(q,d)=100q+20d+500
$$

Here, $q$ might be the number of activities and $d$ the number of delivery trips. Both affect total cost $C$.

**Where it comes from:** Real decisions depend on several factors. A machine-learning prediction may use age, distance, price and previous activity together. We represent these inputs as $x_1,x_2,\ldots,x_p$ and write $f(x_1,x_2,\ldots,x_p)$.

**How to recognise it:** More than one independent input appears. In a dataset, each row may contain several feature columns, which the model combines to produce one prediction.

#### Quick comparison: identify the family

| Expression | Family | Recognition clue |
|---|---|---|
| $3x+2$ | Linear/affine | Input to power 1 |
| $x^2-4x+3$ | Quadratic | Highest power is 2 |
| $2x^3-x+5$ | Polynomial (cubic) | Highest power is 3 |
| $2^x$ | Exponential | Input is the exponent |
| $\log_2(x)$ | Logarithmic | Log reverses exponentiation |
| $3x+2y+5$ | Multivariable affine | Two inputs |

![Illustrative plots of linear, quadratic, polynomial and exponential function shapes.](../assets/learning/function-families.svg)

*The plots show typical shapes. A logarithmic function is the inverse of an exponential function; a multivariable function requires more than one input and is not represented by a single ordinary x-y curve.*

#### Visual recognition guide

~~~mermaid
flowchart TD
 A[Look at the function rule] --> B{Where is the input?}
 B -->|Power 1| C[Linear or affine]
 B -->|Power 2| D[Quadratic]
 B -->|Several whole-number powers| E[Polynomial]
 B -->|In the exponent| F[Exponential]
 B -->|Inside log| G[Logarithmic]
 B -->|Two or more inputs| H[Multivariable]
~~~

**Before moving on, ask:** What is the input? What is the output? Which operation is applied? What changes when the input increases by one? Can I calculate an output by hand and recognise the same relationship in a graph?

**Machine-learning connection:** A model is a function. Linear regression combines features using a weighted sum; polynomial terms can represent curved relationships; exponential and logarithmic transformations can describe multiplicative patterns; and a loss function maps model parameters to a measure of error. Knowing the function family helps you understand which patterns a model can represent.

### 1.3 Limits

A limit describes the value a function approaches as the input approaches a point:

$$
\\lim_{x\\to a}f(x)=L
$$

The limit is about nearby behaviour, not necessarily the value assigned at $a$. A two-sided limit exists when the left-hand and right-hand limits agree.

For example:

$$
\\lim_{x\\to 2}(x^2+1)=5
$$

A limit can fail to exist if the function diverges, oscillates without approaching one value, or has unequal one-sided limits.

### 1.4 Continuity

A function is continuous at $x=a$ when:

1. $f(a)$ is defined.
2. $\\lim_{x\\to a}f(x)$ exists.
3. The limit equals the function value.

Continuity means there is no break, jump or hole at the point. Polynomials are continuous everywhere. Piecewise functions need their joining points checked.

### 1.5 Why limits precede derivatives

A derivative is defined as a limit of average rates of change. The limit makes it possible to shrink an interval towards zero while studying the slope at a point. This is why the limit concept is not optional background: it is the mathematical foundation of instantaneous rate of change.

### Worked example

For $f(x)=x^2$, the average rate of change from $x$ to $x+h$ is:

$$
\\frac{f(x+h)-f(x)}{h}
=\\frac{(x+h)^2-x^2}{h}=2x+h
$$

As $h$ approaches zero, this expression approaches $2x$.

### Machine learning connection

A loss is a function of parameters. A parameter vector is one input to the loss, and the loss is the output. Training searches for parameter values that make that output small.

### Practical activity

Use NumPy to evaluate and plot $f(x)=x^2-4x+5$ over a range. Identify the input that produces the smallest plotted value. Repeat with a discontinuous piecewise function and discuss the location of its jump.

### Check your understanding

1. Can a function be defined at a point but fail to be continuous there?
2. Why do left and right limits matter?
3. Why does derivative construction use a limit rather than simply dividing by a fixed interval?

---

## Lesson 2. Derivatives and rates of change

### Learning objectives

- Calculate an average rate of change.
- Explain instantaneous rate of change and tangent slope.
- Use the power, constant, sum, product and quotient rules.
- Differentiate common elementary functions.
- Interpret the sign and magnitude of a derivative.

### 2.1 Average rate of change

Between two inputs $a$ and $b$, the average rate is:

$$
\\frac{f(b)-f(a)}{b-a}
$$

It is the slope of the secant line joining the two points on the graph.

In a real setting, if expenditure rises from KES 10,000 to KES 13,000 as the number of activities increases from 4 to 5, the observed average change is KES 3,000 per additional activity. This is a descriptive rate, not proof that the additional activity caused the increase.

### 2.2 Instantaneous rate of change

The derivative is the limit of the average rate as the interval shrinks:

$$
f'(x)=\\lim_{h\\to0}\\frac{f(x+h)-f(x)}{h}
$$

Geometrically, it is the slope of the tangent line. A positive derivative indicates local increase; a negative derivative indicates local decrease; a zero derivative indicates a stationary point.

A zero derivative alone does not prove a minimum. It may occur at a maximum or a saddle-like stationary point.

### 2.3 Differentiation rules

Constant rule:

$$
\\frac{d}{dx}c=0
$$

Power rule:

$$
\\frac{d}{dx}x^n=nx^{n-1}
$$

Constant multiple and sum rules:

$$
\\frac{d}{dx}[cf(x)+g(x)]=cf'(x)+g'(x)
$$

Product rule:

$$
(fg)'=f'g+fg'
$$

Quotient rule:

$$
\\left(\\frac{f}{g}\\right)'=\\frac{f'g-fg'}{g^2},\\quad g\\ne0
$$

Exponential and logarithmic examples:

$$
\\frac{d}{dx}e^x=e^x,
\\qquad
\\frac{d}{dx}\\ln x=\\frac{1}{x},\\quad x>0
$$

### 2.4 Worked example

Let $f(x)=3x^4-2x^2+5x-7$.

Differentiate term by term:

$$
f'(x)=12x^3-4x+5
$$

At $x=1$, the slope is $13$. The tangent line at that point is:

$$
y=f(1)+13(x-1)
$$

### 2.5 Units and interpretation

A derivative has units of output divided by input. If cost is measured in shillings and output in units, marginal cost is measured in shillings per additional unit. In model training, the derivative of loss with respect to a weight measures loss change per unit change in that weight.

### Practical activity

Differentiate several polynomials by hand. Use the central difference utility in Module 03 to estimate the same derivatives and compare the answers.

### Check your understanding

1. What does a negative derivative mean locally?
2. Why is a stationary point not necessarily a minimum?
3. What are the units of the derivative of cost with respect to production volume?

---

## Lesson 3. Partial derivatives and gradients

### Learning objectives

- Distinguish single-variable and multivariable functions.
- Calculate partial derivatives while holding other variables fixed.
- Construct a gradient vector.
- Explain directional derivatives and steepest descent.
- Derive gradients for a linear regression loss.

### 3.1 Partial derivatives

Consider:

$$
f(x,y)=x^2+3xy+y^2
$$

To differentiate with respect to $x$, treat $y$ as constant:

$$
\\frac{\\partial f}{\\partial x}=2x+3y
$$

To differentiate with respect to $y$, treat $x$ as constant:

$$
\\frac{\\partial f}{\\partial y}=3x+2y
$$

At $(x,y)=(2,1)$, the two partial derivatives are 7 and 8.

### 3.2 The gradient

For a scalar function of $p$ variables, the gradient is the column vector of its first partial derivatives:

$$
\\nabla f(\\theta)=
\\begin{bmatrix}
\\partial f/\\partial\\theta_1\\\\
\\vdots\\\\
\\partial f/\\partial\\theta_p
\\end{bmatrix}
$$

The gradient points in the direction of steepest local increase. Its negative points in the direction of steepest local decrease under the ordinary Euclidean metric.

The directional derivative along a unit vector $u$ is:

$$
D_uf(\\theta)=\\nabla f(\\theta)^Tu
$$

### 3.3 Linear regression gradients

Let $X$ contain $m$ observations and $p$ features. Predictions are:

$$
\\hat y=Xw+b
$$

Define the residual $r=Xw+b-y$ and half mean squared error:

$$
J(w,b)=\\frac{1}{2m}r^Tr
$$

Using matrix differentiation:

$$
\\nabla_wJ=\\frac{1}{m}X^Tr
$$

and:

$$
\\frac{\\partial J}{\\partial b}=\\frac{1}{m}\\mathbf{1}^Tr
$$

The weight gradient has one component for each feature weight. The bias is a separate scalar parameter.

### 3.4 Shape reasoning

For $X$ shaped $(m,p)$, $w$ has shape $(p,)$, predictions and residuals have shape $(m,)$, and $X^Tr$ has shape $(p,)$. Shape checks are part of mathematical correctness in a NumPy implementation.

### Practical activity

Calculate a two-variable gradient by hand, verify it with numerical partial derivatives and check the output shapes. Then derive and verify the regression gradients.

### Check your understanding

1. What is held fixed when calculating a partial derivative?
2. Why is the gradient the same length as the parameter vector?
3. What does the negative gradient tell a minimisation algorithm?

---

## Lesson 4. Chain rule and computational graphs

### Learning objectives

- Differentiate a composite function with the chain rule.
- Identify intermediate variables in a sequence of operations.
- Explain forward evaluation and reverse derivative propagation.
- Trace derivatives from a regression loss to model weights.

### 4.1 Single-variable chain rule

If $y=f(u)$ and $u=g(x)$, then:

$$
\\frac{dy}{dx}=\\frac{dy}{du}\\frac{du}{dx}
$$

Example:

$$
u=x^2+1,\\qquad y=3u
$$

Then $dy/du=3$ and $du/dx=2x$, so $dy/dx=6x$.

### 4.2 Multivariable chain rule

For intermediate variables depending on a parameter vector, derivative contributions travel through each dependency path and are added where paths meet. This is the principle used in reverse-mode automatic differentiation and neural network backpropagation.

### 4.3 Computational graph

For linear regression:

1. Inputs and parameters enter a matrix multiplication.
2. The bias is added.
3. Predictions are compared with targets.
4. Residuals are squared.
5. Squared residuals are averaged to form the loss.

The forward pass evaluates these operations. The backward pass applies the chain rule in reverse order.

### 4.4 A scalar derivation

Let $e=wx+b-y$ and $J=e^2/2$. Then:

$$
\\frac{\\partial J}{\\partial e}=e,
\\quad
\\frac{\\partial e}{\\partial w}=x,
\\quad
\\frac{\\partial J}{\\partial w}=ex
$$

Similarly, $\\partial J/\\partial b=e$. Summing over observations and dividing by $m$ produces the gradients in Lesson 3.

### Practical activity

Draw the regression computation as a directed graph. Label each node with its value and each backward edge with a local derivative. Verify the final gradients with the package function.

### Check your understanding

1. Why is the chain rule needed for nested functions?
2. What is computed during the forward pass?
3. Why are contributions from multiple graph paths added?

---

## Lesson 5. Jacobians and Hessians

### Learning objectives

- Explain the Jacobian of a vector-valued function.
- Calculate a small Jacobian matrix.
- Explain the Hessian as a matrix of second derivatives.
- Connect Hessian eigenvalues with curvature and local optimisation behaviour.

### 5.1 Jacobian

For a vector function $f:\\mathbb{R}^n\\to\\mathbb{R}^m$, the Jacobian contains every first-order partial derivative:

$$
J_f(x)_{ij}=\\frac{\\partial f_i}{\\partial x_j}
$$

It has $m$ rows and $n$ columns. Each row describes the gradient of one output component.

For $f(x,y)=[x^2+y,xy]^T$:

$$
J_f(x,y)=
\\begin{bmatrix}
2x&1\\\\
y&x
\\end{bmatrix}
$$

### 5.2 Hessian

For a scalar function of $n$ variables, the Hessian contains second-order partial derivatives:

$$
H_f(x)_{ij}=\\frac{\\partial^2 f}{\\partial x_i\\partial x_j}
$$

For a sufficiently smooth function, mixed partial derivatives agree, so the Hessian is symmetric.

For $f(x,y)=x^2+3xy+y^2$:

$$
H_f=
\\begin{bmatrix}
2&3\\\\
3&2
\\end{bmatrix}
$$

### 5.3 Curvature and stationary points

At a stationary point, the gradient is zero. The Hessian can help classify the local behaviour:

- Positive definite Hessian: strict local minimum.
- Negative definite Hessian: strict local maximum.
- Indefinite Hessian: saddle point.
- Positive or negative semidefinite Hessian: the test can be inconclusive without further analysis.

### 5.4 Linear regression Hessian

For the half-MSE objective with an intercept included as a column of ones in the design matrix $A$, the objective is:

$$
J(\\theta)=\\frac{1}{2m}\\|A\\theta-y\\|^2
$$

Its Hessian is:

$$
H=\\frac{1}{m}A^TA
$$

For any vector $v$, $v^THv=\\|Av\\|^2/m\\ge0$. Therefore the least-squares objective is convex. If $A$ has full column rank, the Hessian is positive definite and the minimiser is unique.

### Practical activity

Use the numerical Jacobian and Hessian functions for small functions. Compare the numerical Hessian with the analytic quadratic Hessian and inspect its eigenvalues with NumPy.

### Check your understanding

1. What determines the shape of a Jacobian?
2. Why is a Hessian symmetric for a sufficiently smooth scalar function?
3. What does a negative Hessian eigenvalue suggest about curvature?

---

## Lesson 6. Taylor approximation

### Learning objectives

- Construct first- and second-order Taylor approximations.
- Explain local linear and quadratic models.
- Relate the gradient to the linear term and the Hessian to curvature.
- Explain why local approximations help optimisation.

### 6.1 First-order approximation

Near a point $x$, a differentiable function can be approximated by its tangent line:

$$
f(x+\\Delta x)\\approx f(x)+f'(x)\\Delta x
$$

For a multivariable function:

$$
f(\\theta+\\Delta\\theta)\\approx
f(\\theta)+\\nabla f(\\theta)^T\\Delta\\theta
$$

### 6.2 Second-order approximation

When second derivatives are available:

$$
f(\\theta+\\Delta\\theta)\\approx
f(\\theta)+\\nabla f(\\theta)^T\\Delta\\theta+
\\frac12\\Delta\\theta^TH(\\theta)\\Delta\\theta
$$

The Hessian term describes local curvature.

### 6.3 Why optimisation uses local models

Gradient descent uses first-order information to select a descent direction. Newton-type methods use both gradient and Hessian information to construct a local quadratic model. A local approximation is not guaranteed to remain accurate far from its expansion point.

### Practical activity

Approximate a quadratic function using first- and second-order Taylor expressions. Compare the approximations at nearby and distant points. Confirm that the second-order approximation is exact for a quadratic function when its Hessian is constant.

### Check your understanding

1. Which derivative information is used in a first-order approximation?
2. What does the quadratic term contribute?
3. Why can a local Taylor approximation become inaccurate far from its expansion point?

---

## Lesson 7. Gradient descent and learning rates

### Learning objectives

- Explain iterative minimisation.
- Implement the gradient descent update.
- Explain how learning rate influences convergence.
- Interpret loss and gradient-norm histories.
- Distinguish batch, stochastic and mini-batch updates.

### 7.1 Update rule

For parameters $\\theta$ and objective $J$:

$$
\\theta_{t+1}=\\theta_t-\\alpha\\nabla J(\\theta_t)
$$

The algorithm repeats three operations: evaluate the gradient, update parameters and inspect the stopping condition.

### 7.2 Learning rate

The learning rate $\\alpha$ controls the update size.

- Too small: progress may be slow.
- Suitable: the loss can decrease steadily.
- Too large: the algorithm may overshoot, oscillate or diverge.

There is no universally best learning rate. It depends on feature scales, objective curvature, parameterisation and the optimisation method.

### 7.3 Batch variants

- Batch gradient descent uses all training observations for each update.
- Stochastic gradient descent uses one observation.
- Mini-batch gradient descent uses a subset.

Mini-batches are common in large-scale learning because they balance computational efficiency with noisy gradient estimates. This module focuses on full-batch gradient descent to keep the derivation transparent.

### 7.4 Stopping criteria

Common criteria include maximum iteration count, small gradient norm, small change in loss or lack of improvement over a patience window. A small gradient norm is evidence of a stationary point, not by itself proof of a global minimum for a non-convex function.

### Practical activity

Train the same regression model with several learning rates. Plot the loss histories. Record convergence, update count and any divergence. Compare the learned parameters to a least-squares reference.

### Check your understanding

1. Why does gradient descent subtract the gradient?
2. What symptoms suggest that the learning rate is too high?
3. Why does feature scaling affect learning-rate selection?

---

## Lesson 8. Convexity and optimisation

### Learning objectives

- Define convexity and identify simple convex functions.
- Distinguish local and global minima.
- Use Hessian curvature to assess twice-differentiable objectives.
- Explain why least-squares regression is convex.

### 8.1 Convex functions

A function $f$ is convex on a convex domain if, for any $x$, $y$ in that domain and $t\\in[0,1]$:

$$
f(tx+(1-t)y)\\le tf(x)+(1-t)f(y)
$$

For a twice-differentiable function on a convex domain, a positive semidefinite Hessian everywhere is a sufficient condition for convexity.

### 8.2 Consequences

For a convex objective, every local minimum is global. A strictly convex objective has at most one minimiser. Non-convex functions can contain multiple local minima and saddle points.

### 8.3 Least-squares geometry

The least-squares Hessian is $A^TA/m$, which is positive semidefinite. This establishes convexity regardless of whether the design matrix has full column rank. Full column rank gives a positive definite Hessian and unique parameters.

### 8.4 Conditioning

Even a convex objective can be difficult to optimise when curvature varies substantially by direction. Poor conditioning can make gradient descent zigzag and progress slowly. Scaling features and examining singular values can help diagnose this behaviour.

### Practical activity

Construct a quadratic objective from a symmetric matrix. Use its eigenvalues to classify curvature. Compare a well-conditioned bowl with a narrow, elongated bowl and discuss the gradient descent path.

### Check your understanding

1. Does convexity guarantee that gradient descent converges for every learning rate?
2. Why can a least-squares objective have multiple parameter vectors with the same predictions?
3. What role does feature scaling play in conditioning?

---

## Lesson 9. Constrained optimisation

### Learning objectives

- Distinguish constrained and unconstrained optimisation.
- Describe feasible sets and boundary solutions.
- Formulate equality and inequality constraints.
- Apply the Lagrange multiplier idea to a small example.

### 9.1 Problem formulation

Unconstrained optimisation has the form:

$$
\\min_x f(x)
$$

Constrained optimisation adds restrictions:

$$
\\min_x f(x)
\\quad\\text{subject to}\\quad
h_i(x)=0,\\quad g_j(x)\\le0
$$

The feasible set contains only points satisfying all constraints.

### 9.2 Lagrange multipliers

For an equality-constrained problem $\\min f(x)$ subject to $h(x)=0$, define:

$$
\\mathcal{L}(x,\\lambda)=f(x)+\\lambda h(x)
$$

At a regular constrained optimum, stationary conditions include:

$$
\\nabla_x\\mathcal{L}=0,
\\qquad h(x)=0
$$

The multiplier describes the local sensitivity of the optimum objective to a change in the constraint level, under suitable regularity conditions.

### 9.3 Inequality constraints

Inequality constraints introduce boundary conditions. The Karush-Kuhn-Tucker conditions extend the Lagrange multiplier framework with feasibility, multiplier sign and complementary slackness requirements. They are introduced conceptually here; detailed KKT derivations belong in advanced optimisation.

### 9.4 Applications

A resource allocation plan might minimise travel cost subject to a total budget and minimum service coverage. A model might constrain coefficients to be non-negative where the application requires non-negative effects. Such constraints must be justified by the problem, not imposed merely because they are easy to code.

### Practical activity

Solve a two-variable quadratic objective under a linear equality constraint. Draw the feasible line, find the unconstrained minimum and then identify the constrained minimum using substitution or a Lagrangian.

### Check your understanding

1. What makes a point feasible?
2. Why can a constrained minimum lie on a boundary?
3. What additional conditions are introduced for inequality constraints?

---

## Lesson 10. Numerical differentiation and gradient checking

### Learning objectives

- Implement forward, backward and central finite differences.
- Explain truncation error and floating-point round-off.
- Compare analytical and numerical gradients.
- Use a gradient check before training.

### 10.1 Finite differences

Forward difference:

$$
f'(x)\\approx\\frac{f(x+h)-f(x)}{h}
$$

Backward difference:

$$
f'(x)\\approx\\frac{f(x)-f(x-h)}{h}
$$

Central difference:

$$
f'(x)\\approx\\frac{f(x+h)-f(x-h)}{2h}
$$

Central difference usually has smaller truncation error for a smooth function, but all finite-difference methods are approximations.

### 10.2 Choosing the step

A large step creates truncation error because the local derivative changes across the interval. A very small step can amplify floating-point round-off because nearby function values may be nearly equal. Step size is therefore a numerical trade-off.

### 10.3 Gradient checking

For parameters $\\theta$, compare the analytical gradient with a finite-difference estimate:

$$
g_{\\mathrm{num},i}=
\\frac{J(\\theta+h e_i)-J(\\theta-h e_i)}{2h}
$$

A relative difference can be computed as:

$$
\\frac{\\|g_{\\mathrm{analytical}}-g_{\\mathrm{numerical}}\\|}
{\\|g_{\\mathrm{analytical}}\\|+\\|g_{\\mathrm{numerical}}\\|+\\epsilon}
$$

A passing check does not prove every aspect of the model is correct. It checks consistency of the gradient and objective near the tested point.

### Practical activity

Use the package gradient checker on the regression loss. Then deliberately change one analytical gradient component and confirm that the check fails.

### Check your understanding

1. Why is central difference often preferred for checking?
2. Why does an extremely small step not guarantee a more accurate result?
3. What does a passing gradient check establish, and what does it not establish?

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
