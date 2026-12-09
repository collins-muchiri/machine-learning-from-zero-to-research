# Module 14 worked examples

The values below are small teaching calculations. They are not benchmark claims.

## Example 1: A neuron calculation

Inputs are x₁=2 and x₂=−1. Weights are w₁=0.5 and w₂=1.5, and the bias is b=0.2. The pre-activation is:

\[
z=w_1x_1+w_2x_2+b=(0.5)(2)+(1.5)(-1)+0.2=-0.3.
\]

A threshold-at-zero perceptron predicts class 0. The bias shifts the boundary, while each weight controls the contribution of its feature.

## Example 2: Forward pass through a tiny network

For one row, let X=[1,2], W₁=[[0.2,0.4],[0.5,−0.3]] and b₁=[0.1,0.2]. Then Z₁=[1.3,0.0]. ReLU gives H=[1.3,0.0]. Let W₂=[[0.5],[−1.0]] and b₂=0.1. The output logit is 0.75 and the predicted probability is σ(0.75)≈0.679.

Write the matrix shapes before multiplying: X is (1,2), W₁ is (2,2), H is (1,2), W₂ is (2,1), and the output is (1,1).

## Example 3: Binary cross-entropy

For a positive target y=1 and predicted probability p=0.8:

\[
L=-\log(0.8)\approx0.223.
\]

For p=0.1, the loss is −ln(0.1)≈2.303. A confident but incorrect prediction receives a much larger penalty.

## Example 4: One-neuron backpropagation

Let z=wx+b, p=σ(z) and the binary target y=1. For sigmoid followed by binary cross-entropy, the derivative with respect to the logit is p−y. Since ∂z/∂w=x and ∂z/∂b=1:

\[
\frac{\partial L}{\partial w}=(p-y)x,\qquad
\frac{\partial L}{\partial b}=p-y.
\]

With x=2 and p=0.7, the gradients are −0.6 and −0.3. Under gradient descent with learning rate 0.1, w increases by 0.06 and b increases by 0.03.

## Example 5: A gradient-descent update

A parameter is θ=2.0, its gradient is 0.5 and η=0.1. The update is θ_new=2.0−0.1×0.5=1.95. Subtracting the gradient moves in the direction of decreasing loss for a sufficiently small step.

## Example 6: Reproduce a small XOR experiment

~~~python
from module14 import NumpyMLP, make_xor_classification

X, y = make_xor_classification(1000, noise=0.05, random_state=14)
model = NumpyMLP(hidden_units=16, epochs=350, learning_rate=0.02, random_state=14)
model.fit(X, y)
print("Final training accuracy:", model.history_["accuracy"][-1])
~~~

Interpret the result together with a held-out validation score and a plot of the decision surface. A training score alone is not evidence of generalisation.
