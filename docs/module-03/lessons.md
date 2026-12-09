# Module 03 lessons: Calculus and Optimisation Foundations

> **New to this material?** Start with the [Beginner learning guide](../beginner-learning-guide.md) for help with mathematical notation, formulas, technical vocabulary and code examples.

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

**Source basis:** [OpenStax Calculus Volume 1](references.md#openstax-calculus-1).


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

### 1.2 Function families: what they mean and how to recognise them

A **function** is a rule that takes an input and returns one output for that input. For example, a rule might take the number of items produced and return the total cost. We write \(C(q)\): read this as "the cost function of quantity \(q\)".

A **function family** groups functions with a similar mathematical form and pattern. The family tells us how the output changes when the input changes.

First learn the parts of an equation:

- **Variable:** a letter representing a value that can change, such as \(x\), \(q\), or \(t\).
- **Function value:** \(f(x)\) is the output produced when the input is \(x\).
- **Coefficient:** a number multiplying a variable or term. In \(5x\), the coefficient of \(x\) is 5.
- **Constant:** a number that does not depend on the variable. In \(5x+8\), the constant is 8.
- **Exponent or power:** the raised number. In \(x^2\), the exponent 2 means \(x\) is multiplied by itself.
- **Base:** the number being raised to a power. In \(2^x\), 2 is the base and \(x\) is the exponent.

For example, in \(f(3)=2(3)+4=10\), the input is 3, the coefficient is 2, the constant is 4, and the output is 10.

#### Why do these families exist? Where do the formulas come from?

They describe different ways quantities can change. Linear relationships describe the same added amount each step. Quadratics describe patterns where the rate of change itself changes. Polynomials combine powers. Exponentials describe repeated multiplication. Logarithms reverse exponential questions. Multivariable functions describe outputs that depend on several inputs.

In practice, a function is proposed from a known mechanism, subject knowledge or a pattern in data. A small number of observations does not prove which formula is correct: several families may fit the same points. We check the proposal against more observations, graphs, residuals and the real process.

#### 1.2.1 Linear functions: a constant change for each step

A common form is:

\[
f(x)=mx+c
\]

The **slope** \(m\) says how much the output changes when the input increases by one. The **intercept** \(c\) is the output when \(x=0\).

**Derivation from a simple situation:** a service point has a fixed opening cost of KES 100 and spends another KES 20 for every item handled.

| Items \(q\) | Total cost \(C\) |
|---:|---:|
| 0 | 100 |
| 1 | 120 |
| 2 | 140 |
| 3 | 160 |

The output increases by 20 every time the input increases by one, so the slope is \(m=20\). At zero items the cost is 100, so \(c=100\). Therefore \(C(q)=20q+100\). For 5 items, \(C(5)=20(5)+100=200\) KES.

**How to identify it:** the input has power 1; the first differences are constant for equally spaced inputs; and the graph is a straight line.

**Terminology note:** strictly, \(f(x)=mx\) is linear because it passes through the origin. \(f(x)=mx+c\) is affine when \(c\ne0\). Introductory machine learning commonly calls the latter a linear model or linear regression model.

#### 1.2.2 Quadratic functions: a squared input and a parabola

A quadratic has the form:

\[
f(x)=ax^2+bx+c,\qquad a\ne0
\]

The highest power is 2. The graph is a parabola.

**Where the squared term comes from:** the area of a square is side multiplied by side. If the side is \(s\), then \(A=s\times s=s^2\). A square with side 3 m has area 9 m². Doubling the side to 6 m gives area 36 m², four times as large. The output therefore does not rise by a fixed amount for each extra metre.

In \(ax^2+bx+c\), \(a\) controls the opening direction: positive opens upward, negative opens downward. Its absolute size affects how narrow the curve is. \(b\) also affects the turning point, while \(c\) is the output at \(x=0\).

For \(f(x)=x^2-4x+3\), values at \(x=0,1,2,3,4\) are 3, 0, -1, 0, 3. The output falls, reaches a minimum, then rises. That U-shape is a clue that the function is quadratic.

**How to identify it:** the highest non-zero power is 2, the graph is a parabola, and the second differences are constant for equally spaced inputs.

#### 1.2.3 Polynomial functions: combinations of powers

A polynomial is a finite sum of terms made from constants and non-negative whole-number powers:

\[
p(x)=a_nx^n+\cdots+a_2x^2+a_1x+a_0
\]

For \(p(x)=3x^3-2x^2+4x-1\), the highest power is 3, so its degree is 3. Polynomials are built by adding simpler power terms. Linear and quadratic functions are also polynomials of degree 1 and 2.

**How to identify it:** there are finitely many terms; variable powers are non-negative whole numbers; and the largest non-zero exponent gives the degree. The variable is not in a denominator or exponent.

#### 1.2.4 Exponential functions: repeated multiplication

An exponential function has the variable in the exponent:

\[
f(x)=Ab^x,\qquad b>0,\ b\ne1
\]

\(A\) is the starting amount and \(b\) is the repeated multiplication factor. When \(b>1\), the function grows; when \(0<b<1\), it decays.

Suppose KES 1,000 grows by 10% each month. Each month the amount is multiplied by 1.10. After two months it is \(1000(1.10)(1.10)=1000(1.10)^2\). After \(n\) months it is \(S(n)=1000(1.10)^n\). This repeated multiplication is why the variable is in the exponent.

**How to identify it:** the input is in the exponent, and the ratio between outputs for equal input steps is constant. Do not confuse \(x^2\) (input is the base) with \(2^x\) (input is the exponent).

#### 1.2.5 Logarithmic functions: asking which power is needed

A logarithm reverses an exponential operation:

\[
y=\log_b(x)\quad\Longleftrightarrow\quad b^y=x
\]

For example, \(\log_2(8)=3\) because \(2^3=8\). It asks, "To what power must I raise 2 to get 8?"

A logarithmic function is defined only for positive inputs \(x>0\). The variable appears inside the logarithm, as in \(\log(x)\), \(\ln(x)\), or \(\log_{10}(x)\). The notation \(\ln(x)\) means logarithm with base \(e\), approximately 2.718.

#### 1.2.6 Multivariable functions: more than one input

A multivariable function takes two or more inputs and returns one output:

\[
f(x,y)=x^2+3y
\]

For \(x=2\) and \(y=4\), \(f(2,4)=2^2+3(4)=4+12=16\). Both inputs affect the output. In a service-demand example, inputs might be the number of open days and average requests per day; the output is total requests.

**How to identify it:** look at the input list. If the function needs both \(x\) and \(y\), it is multivariable. With two inputs and one output, its graph is a three-dimensional surface; a contour plot shows lines with the same output value.

"Multivariable" describes the number of inputs, while "quadratic", "polynomial", "exponential" and "logarithmic" describe mathematical forms. They can overlap. For example, \(f(x,y)=x^2+3y\) is both multivariable and quadratic in \(x\).

#### Compare the families at a glance

| Family | Example | What to look for | Typical pattern |
|---|---|---|---|
| Linear / affine | \(3x+2\) | Input to the first power | Constant change; straight line |
| Quadratic | \(x^2-4x+3\) | Highest power is 2 | Parabola; turning point |
| Polynomial | \(3x^3-2x+1\) | Finite sum of whole-number powers | Smooth curve with possible turning points |
| Exponential | \(1.1^x\) | Variable is in the exponent | Constant ratio for equal input steps |
| Logarithmic | \(\log_2(x)\) | Variable is inside a logarithm | Inverse of exponential; slow increase |
| Multivariable | \(x^2+3y\) | Two or more inputs | Output depends on several quantities |

![Six labelled examples of linear, quadratic, polynomial, exponential, logarithmic and multivariable function forms.](../assets/learning/module-03-function-families.svg)

*Use equations and shapes together. The plotted curves illustrate typical forms; they do not prove what generated real data.*

#### Try identifying the function form

1. \(g(x)=5x-7\)
2. \(h(x)=2x^2+3x+1\)
3. \(r(x)=3^x\)
4. \(u(x)=\log_{10}(x)\)
5. \(v(x,y)=x^2+2y\)

**Answers and reasoning**

1. Linear / affine: the highest power is 1.
2. Quadratic polynomial: the highest power is 2.
3. Exponential: the variable is in the exponent.
4. Logarithmic: the variable is inside a logarithm, so \(x\) must be positive.
5. Multivariable and quadratic in \(x\): the rule requires both \(x\) and \(y\).

#### How function families connect to machine learning

A linear regression model often has the form:

\[
\hat y=w_0+w_1x_1+\cdots+w_px_p
\]

Here \(x_1,\ldots,x_p\) are input features, \(w_1,\ldots,w_p\) are coefficients learned from data, \(w_0\) is the intercept, and \(\hat y\) is the prediction. The model is linear in its coefficients.

We can also create new features such as \(x^2\) or \(x^3\), then fit a linear model using those features. This is called polynomial feature expansion. The prediction can curve with respect to the original input even though the model is still linear in the learned coefficients.

The important idea is this: understand the relationship the function describes, then learn how calculus measures its rate of change and how optimisation adjusts its parameters.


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

**Source basis:** [OpenStax Calculus Volume 1](references.md#openstax-calculus-1).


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

**Source basis:** [OpenStax Calculus Volume 3](references.md#openstax-calculus-3); [Boyd and Vandenberghe (2004)](references.md#boyd-vandenberghe-2004).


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

### Worked example

Let (f(x,y)=x^2+3xy+y^2). To find the partial derivative with respect to (x), hold (y) fixed: (f_x=2x+3y). To find the partial derivative with respect to (y), hold (x) fixed: (f_y=3x+2y).

At (2, 1), the gradient is [7, 8]. This means the function's local rate of change is 7 in the x direction and 8 in the y direction. The gradient combines these partial derivatives into one vector.

### Practical activity

Calculate a two-variable gradient by hand, verify it with numerical partial derivatives and check the output shapes. Then derive and verify the regression gradients.

### Check your understanding

1. What is held fixed when calculating a partial derivative?
2. Why is the gradient the same length as the parameter vector?
3. What does the negative gradient tell a minimisation algorithm?

---

## Lesson 4. Chain rule and computational graphs

**Source basis:** [OpenStax Calculus Volume 1](references.md#openstax-calculus-1); [Nocedal and Wright (2006)](references.md#nocedal-wright-2006).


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

### Worked example

Let (u=x^2+1) and (y=3u). The output (y) depends on (x) through the intermediate value (u). First differentiate the outer rule: (dy/du=3). Then differentiate the inner rule: (du/dx=2x). Multiply the two rates:

$$
\frac{dy}{dx}=\frac{dy}{du}\frac{du}{dx}=3(2x)=6x
$$

At x=2, the derivative is 12. The chain rule multiplies the rate at each link of a sequence of dependent operations.

### Practical activity

Draw the regression computation as a directed graph. Label each node with its value and each backward edge with a local derivative. Verify the final gradients with the package function.

### Check your understanding

1. Why is the chain rule needed for nested functions?
2. What is computed during the forward pass?
3. Why are contributions from multiple graph paths added?

---

## Lesson 5. Jacobians and Hessians

**Source basis:** [OpenStax Calculus Volume 3](references.md#openstax-calculus-3); [Nocedal and Wright (2006)](references.md#nocedal-wright-2006).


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

### Worked example

Let (F(x,y)=[x^2+y,xy]^T). There are two inputs and two outputs. Its Jacobian is:

$$
J_F(x,y)=\begin{bmatrix}2x&1\y&x\end{bmatrix}
$$

At (2,3), this becomes [[4,1],[3,2]]. The first row describes how the first output changes with x and y; the second row does the same for the second output.

For a scalar function (g(x,y)=x^2+3xy+y^2), the Hessian is [[2,3],[3,2]]. It records second derivatives and therefore describes local curvature.

### Practical activity

Use the numerical Jacobian and Hessian functions for small functions. Compare the numerical Hessian with the analytic quadratic Hessian and inspect its eigenvalues with NumPy.

### Check your understanding

1. What determines the shape of a Jacobian?
2. Why is a Hessian symmetric for a sufficiently smooth scalar function?
3. What does a negative Hessian eigenvalue suggest about curvature?

---

## Lesson 6. Taylor approximation

**Source basis:** [OpenStax Calculus Volume 1](references.md#openstax-calculus-1); [OpenStax Calculus Volume 3](references.md#openstax-calculus-3); [Nocedal and Wright (2006)](references.md#nocedal-wright-2006).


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

### Worked example

Use (f(x)=x^2) near (x=3). The function value is 9, the first derivative is 6, and the second derivative is 2. Move a small distance (h=0.1).

The first-order approximation is (9+6(0.1)=9.6). The second-order approximation also includes (\frac12(2)(0.1)^2=0.01), giving 9.61. The true value is (3.1^2=9.61).

The example shows why curvature improves a local straight-line approximation.

### Practical activity

Approximate a quadratic function using first- and second-order Taylor expressions. Compare the approximations at nearby and distant points. Confirm that the second-order approximation is exact for a quadratic function when its Hessian is constant.

### Check your understanding

1. Which derivative information is used in a first-order approximation?
2. What does the quadratic term contribute?
3. Why can a local Taylor approximation become inaccurate far from its expansion point?

---

## Lesson 7. Gradient descent and learning rates

**Source basis:** [Boyd and Vandenberghe (2004)](references.md#boyd-vandenberghe-2004); [Nocedal and Wright (2006)](references.md#nocedal-wright-2006).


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

### Worked example

Minimise (J(w)=(w-4)^2), starting with (w_0=0) and learning rate (alpha=0.1). The derivative is (J'(w)=2(w-4)). At zero, the gradient is -8. The update is:

$$
w_1=0-0.1(-8)=0.8
$$

The starting loss is 16. The new loss is ((0.8-4)^2=10.24), which is smaller. Subtracting a negative gradient moves the weight to the right, towards 4.

### Practical activity

Train the same regression model with several learning rates. Plot the loss histories. Record convergence, update count and any divergence. Compare the learned parameters to a least-squares reference.

### Check your understanding

1. Why does gradient descent subtract the gradient?
2. What symptoms suggest that the learning rate is too high?
3. Why does feature scaling affect learning-rate selection?

---

## Lesson 8. Convexity and optimisation

**Source basis:** [Boyd and Vandenberghe (2004)](references.md#boyd-vandenberghe-2004); [Nocedal and Wright (2006)](references.md#nocedal-wright-2006).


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

### Worked example

The function (f(x)=x^2) has second derivative 2, which is positive everywhere. Its graph is a bowl opening upward and its minimum at zero is also its global minimum. By contrast, (g(x)=-x^2) has second derivative -2 and opens downward.

For a twice-differentiable function of one variable, a non-negative second derivative throughout an interval indicates convexity there. For multiple variables, the equivalent test uses the Hessian matrix and its eigenvalues.

### Practical activity

Construct a quadratic objective from a symmetric matrix. Use its eigenvalues to classify curvature. Compare a well-conditioned bowl with a narrow, elongated bowl and discuss the gradient descent path.

### Check your understanding

1. Does convexity guarantee that gradient descent converges for every learning rate?
2. Why can a least-squares objective have multiple parameter vectors with the same predictions?
3. What role does feature scaling play in conditioning?

---

## Lesson 9. Constrained optimisation

**Source basis:** [Boyd and Vandenberghe (2004)](references.md#boyd-vandenberghe-2004); [Nocedal and Wright (2006)](references.md#nocedal-wright-2006).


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

### Worked example

Minimise (f(x,y)=x^2+y^2) while requiring (x+y=2). The constraint says the chosen point must lie on a straight line. Without the constraint, the smallest value is at (0,0), but that point is not allowed because its coordinates sum to zero.

On the allowed line, the symmetric point (1,1) gives (f=1+1=2). It is the constrained minimum. The constraint changes which points are eligible, so the best allowed point can differ from the unconstrained minimum.

### Practical activity

Solve a two-variable quadratic objective under a linear equality constraint. Draw the feasible line, find the unconstrained minimum and then identify the constrained minimum using substitution or a Lagrangian.

### Check your understanding

1. What makes a point feasible?
2. Why can a constrained minimum lie on a boundary?
3. What additional conditions are introduced for inequality constraints?

---

## Lesson 10. Numerical differentiation and gradient checking

**Source basis:** [Nocedal and Wright (2006)](references.md#nocedal-wright-2006).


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

### Worked example

Estimate the derivative of (f(x)=x^2) at x=3 using central difference with h=0.1:

$$
\frac{f(3+0.1)-f(3-0.1)}{2(0.1)}
=\frac{9.61-8.41}{0.2}=6
$$

The exact derivative is (2x), which is also 6 at x=3. A numerical derivative uses nearby function values to approximate the slope. It is useful for checking code, but its accuracy depends on the step size and floating-point precision.

### Practical activity

Use the package gradient checker on the regression loss. Then deliberately change one analytical gradient component and confirm that the check fails.

### Check your understanding

1. Why is central difference often preferred for checking?
2. Why does an extremely small step not guarantee a more accurate result?
3. What does a passing gradient check establish, and what does it not establish?

**References:** See the [module bibliography and lesson-to-source map](references.md) for verified publication details and topic-specific source links.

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
