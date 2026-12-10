# Module 14 lessons: Neural Network Foundations

The running example is a two-feature binary classification problem. A neural network will be built from simple arithmetic operations, then checked against numerical derivatives. All illustrative datasets are synthetic.

## Lesson 01: Neurons, perceptrons and multilayer networks

### Learning objectives
Define a neuron, weight, bias, activation, layer and perceptron; calculate a single-neuron output; and explain why one linear unit cannot represent every classification pattern.

### Start with the idea
A neuron receives numbers, multiplies each input by a learned weight, adds a bias, and passes the result through an activation function. The weights determine how strongly each input contributes. The bias shifts the response. The activation can introduce nonlinearity.

For inputs x₁,...,xₚ, weights w₁,...,wₚ and bias b, the pre-activation value is:

\[
z=\sum_{j=1}^{p}w_jx_j+b.
\]

The index j identifies one input feature. A threshold perceptron returns one class when z crosses a threshold. A differentiable network commonly applies an activation such as sigmoid or ReLU instead of a hard step during training.

### Numerical example
Take x₁=2 and x₂=−1, weights w₁=0.5 and w₂=1.5, and bias b=0.2. Then z=(0.5)(2)+(1.5)(−1)+0.2=−0.3. A threshold-at-zero perceptron predicts class 0.

### Why use several layers?
A single sigmoid or threshold neuron produces a linear decision boundary in the original input space. Hidden neurons with nonlinear activations allow a composition of boundaries and regions. XOR is a classic example: points in opposite corners belong to the same class, so one straight line cannot separate the classes.

### Guided activity
Draw a neuron with three input arrows, label each weight and the bias, then calculate z for x=(1,2,−1), w=(0.2,0.5,−0.4) and b=0.1.

### Knowledge check
1. What does the bias change?
2. Does adding a second layer without a nonlinear activation necessarily make the function nonlinear?
3. Why is XOR useful for demonstrating hidden layers?

**Answer guidance:** The bias shifts the pre-activation; compositions of linear transformations remain linear; XOR needs a nonlinear representation.

---

## Lesson 02: Forward propagation and tensor shapes

### Learning objectives
Trace data through an MLP, calculate each matrix shape and explain the forward pass.

In a dense layer, each output unit receives all outputs from the previous layer. For a batch of n examples with d input features, write the feature matrix as X with shape (n,d). Let there be h hidden units. The first layer has weight matrix W₁ of shape (d,h) and bias b₁ of shape (1,h):

\[
Z_1=XW_1+b_1, \qquad H=\phi(Z_1).
\]

Z₁ and H have shape (n,h). The function φ is applied element by element. For one output logit, W₂ has shape (h,1), so S=HW₂+b₂ has shape (n,1). A sigmoid transforms each logit into a binary probability. Broadcasting adds the row bias to each example in the batch.

### Numerical example
For one example, let X=[1,2], W₁=[[0.2,0.4],[0.5,−0.3]], and b₁=[0.1,0.2]. Multiplication gives Z₁=[1.3,0.0]. With ReLU, H=[1.3,0]. If W₂=[[0.5],[−1.0]] and b₂=0.1, the output logit is 0.75. The sigmoid probability is approximately 0.679.

### Shape discipline
A common error is multiplying arrays in the wrong orientation. Before coding, write each shape beside the expression. For a batch, a vector bias typically has shape (1,h) or (h,), and the framework broadcasts it across rows. Keep labels consistently shaped, for example (n,1) for a scalar binary output.

### Guided activity
Use the example values and calculate the hidden activations, output logit and probability by hand. Then change the sign of the second hidden unit's output weight. What changes?

### Knowledge check
- What is the shape of W₁ for d inputs and h hidden units?
- Which operation changes the raw logit into a probability?
- Do parameters change during forward propagation?

**Answer guidance:** (d,h); sigmoid for a binary output; no, parameter updates happen after loss and gradient calculation.

---

## Lesson 03: Loss functions for regression and classification

### Learning objectives
Explain the role of a loss function; calculate mean squared error and binary cross-entropy; and distinguish a logit from a probability.

A loss function assigns a numerical penalty to a prediction. Training adjusts parameters to reduce average loss on training examples. The loss should match the target and modelling objective.

For a numeric target y and prediction ŷ, mean squared error (MSE) is:

\[
L_{MSE}=\frac{1}{n}\sum_{i=1}^{n}(\hat y_i-y_i)^2.
\]

A residual is prediction minus observed value. Squaring prevents positive and negative residuals cancelling and gives larger errors more influence. MSE is sensitive to outliers and is expressed in squared target units.

For binary labels yᵢ∈{0,1} and predicted probabilities pᵢ, binary cross-entropy (BCE) is:

\[
L_{BCE}=-\frac{1}{n}\sum_{i=1}^{n}
[y_i\log(p_i)+(1-y_i)\log(1-p_i)].
\]

For a positive example with p=0.8, the loss is −ln(0.8)≈0.223. For the same example with p=0.1, the loss is −ln(0.1)≈2.303. A confident incorrect prediction is penalised more heavily.

### Logits and numerical stability
A logit is an unconstrained real number s. The sigmoid p=1/(1+exp(−s)) maps it to (0,1). Directly computing log(p) can underflow for extreme logits. Stable implementations therefore calculate BCE from logits using an algebraically equivalent expression. PyTorch's BCEWithLogitsLoss combines these operations for stability.

### Multiclass classification
For K mutually exclusive classes, softmax maps logits sₖ to probabilities exp(sₖ)/Σⱼexp(sⱼ). Categorical cross-entropy penalises the probability assigned to the observed class. Use a numerically stable framework loss rather than separately applying softmax and then taking logs when a combined logits loss is available.

### Guided activity
Calculate MSE for observed values [2,4] and predictions [3,1]. Calculate BCE for one positive label with p=0.7. Explain why the two losses have different scales and interpretations.

### Knowledge check
1. Why does MSE square residuals?
2. Why is BCE larger for a confidently incorrect prediction?
3. What is a logit?

**Answer guidance:** Squaring prevents cancellation and weights large errors; cross-entropy penalises assigning tiny probability to the truth; a logit is the raw unbounded output before sigmoid.

---

## Lesson 04: Computational graphs and backpropagation

### Learning objectives
Explain the chain rule; derive the gradient of a one-neuron binary classifier; and describe backpropagation as efficient gradient calculation through a graph.

A computational graph represents a calculation as connected operations. In a neuron, inputs and parameters flow through multiplication, addition, activation and loss. The chain rule calculates how a small change in an early variable affects the final loss by multiplying local derivatives along each path.

### One-neuron derivation
Let z=wx+b, p=σ(z), and for one binary label y let BCE be L=−[y log(p)+(1−y)log(1−p)]. For sigmoid combined with BCE, the derivative with respect to the logit simplifies to:

\[
\frac{\partial L}{\partial z}=p-y.
\]

Because z=wx+b, its derivatives are ∂z/∂w=x and ∂z/∂b=1. Applying the chain rule gives:

\[
\frac{\partial L}{\partial w}=(p-y)x, \qquad
\frac{\partial L}{\partial b}=p-y.
\]

### Numerical example
Use x=2, w=0.5, b=−0.2 and y=1. Then z=0.8, p=σ(0.8)≈0.690. The logit gradient is 0.690−1=−0.310. Therefore the weight gradient is −0.620 and the bias gradient is −0.310. Gradient descent subtracts a learning-rate multiple of the gradient, so these negative gradients increase w and b, raising the probability for this positive example.

### Hidden-layer backpropagation
For a network, first calculate output error. Then send that error backward through output weights and the derivative of the hidden activation. Each layer receives a gradient contribution from the layer after it. The chain rule avoids separately perturbing every parameter and recomputing the entire model.

### Gradient checking
A central finite-difference approximation for parameter θⱼ is:

\[
g_j^{(num)}\approx
\frac{L(\theta_j+\epsilon)-L(\theta_j-\epsilon)}{2\epsilon}.
\]

Here ε is a small positive perturbation. Compare numerical and analytical gradients on a tiny network. Finite differences are a diagnostic, not a replacement for backpropagation; choose ε carefully because very small values amplify floating-point error.

### Guided activity
Calculate the one-neuron gradients above. In Notebook 40, compare a selected NumPy MLP weight gradient to a central finite-difference estimate. Explain why the two values should be close but not bit-for-bit identical.

### Knowledge check
- Which rule links derivatives through nested operations?
- What is the simplified sigmoid-plus-BCE logit derivative?
- Why is finite-difference checking performed on a small network?

**Answer guidance:** The chain rule; p−y; numerical checking is computationally expensive and easier to inspect on few parameters.

---

## Lesson 05: Activation functions and parameter initialisation

### Learning objectives
Compare sigmoid, tanh, ReLU and softmax; calculate derivatives; and explain why initial weight scale influences signal and gradient propagation.

An activation function transforms the pre-activation values of a layer. Without nonlinear activations, a stack of dense layers collapses algebraically to one affine transformation and cannot express richer nonlinear boundaries.

- **Sigmoid:** σ(z)=1/(1+exp(−z)). It maps to (0,1), often useful for a binary output. Its derivative is σ(z)(1−σ(z)); at large positive or negative inputs it saturates and gradients become small.
- **Tanh:** tanh(z) maps to (−1,1), is zero-centred, and has derivative 1−tanh²(z). It also saturates for large magnitudes.
- **ReLU:** max(0,z). Its derivative is 1 for positive z and 0 for negative z (the derivative at exactly zero is set by the implementation). It is simple but units can become inactive if they remain in the negative region.
- **Softmax:** normalises a vector of logits into class probabilities that sum to one. It is usually applied to mutually exclusive multiclass classification.

### Why initialise weights carefully?
If weights are too small, signals and gradients can shrink through layers. If too large, activations and gradients may grow or saturate. Xavier/Glorot initialisation scales variance using fan-in and fan-out and is often used with tanh-like activations. He initialisation uses a scale suited to ReLU-family activations. These are principled starting points, not guarantees.

For a ReLU layer with n_in inputs, a common He normal standard deviation is √(2/n_in). For a layer with fan-in n_in and fan-out n_out, a common Glorot uniform limit is √(6/(n_in+n_out)), with weights drawn between negative and positive limits.

### Guided activity
Plot sigmoid, tanh and ReLU from −6 to 6. Annotate where sigmoid and tanh saturate and where ReLU has zero derivative.

### Knowledge check
- Why do hidden layers need nonlinear activations?
- Which activation is common for a binary probability output?
- Which initialisation is commonly paired with ReLU?

**Answer guidance:** Nonlinearity enables nonlinear functions; sigmoid; He initialisation.

---

## Lesson 06: Mini-batch training, optimisers and learning rates

### Learning objectives
Define an epoch, batch and update; explain the gradient-descent step; compare SGD and Adam; and describe learning-rate effects.

Let θ represent all learnable weights and biases and J(θ) the training objective. Gradient descent updates:

\[
\theta_{t+1}=\theta_t-\eta_t\nabla_\theta J(\theta_t),
\]

where ηₜ is the learning rate. It controls step size. If it is too large, training can oscillate or diverge. If it is too small, progress may be slow.

**Full-batch gradient descent** uses the entire training set for each update. **Stochastic gradient descent (SGD)** uses one example. **Mini-batch SGD** uses a small batch and is commonly used because matrix operations can be efficiently vectorised. An epoch is one pass over the training set; it may contain several updates.

Adam maintains moving averages of gradients and squared gradients, applies bias correction and scales updates by an adaptive estimate of gradient magnitude. It often provides a useful starting point, but does not guarantee the best final generalisation or remove the need to tune a learning rate.

### Worked update
If one scalar parameter is θ=2, its gradient is 0.5 and the learning rate is 0.1, then θ_new=2−0.1(0.5)=1.95. A negative gradient moves the parameter in the positive direction.

### Training protocol
Split data before fitting learned transformations. Fit on training data, monitor validation data for model selection and reserve test data for final reporting. Keep a fixed seed, record the optimiser and settings, and compare methods using the same split and compute budget.

### Guided activity
Train Notebook 41 with SGD and Adam. Compare loss curves and elapsed time. Repeat with two learning rates. Explain why faster training-loss decline alone does not establish better generalisation.

### Knowledge check
- How many updates are in an epoch?
- What happens when a learning rate is much too large?
- Does Adam remove the need for validation?

**Answer guidance:** It depends on the number and size of batches; oscillation or divergence; no, validation remains necessary.

---

## Lesson 07: Regularisation, dropout and batch normalisation

### Learning objectives
Explain overfitting, L2 regularisation, dropout and batch normalisation; and distinguish their roles during training and inference.

A network can memorise training examples and still perform poorly on new data. This is overfitting. Regularisation constrains or perturbs learning so the fitted model is less dependent on accidental details of the training sample.

**L2 regularisation** adds a penalty proportional to the sum of squared weights to the data loss. A common objective is J_total=J_data+(λ/2)Σⱼθⱼ² for selected weights. The coefficient λ controls penalty strength. Too much regularisation can cause underfitting. The exact parameters penalised depend on the implementation.

**Dropout** randomly sets a subset of activations to zero during training. In inverted dropout, retained activations are divided by the keep probability so their expected scale is maintained. Dropout is disabled at inference; framework implementations handle the scaling and mode change. Dropout is stochastic regularisation, not a substitute for validation.

**Batch normalisation** normalises layer activations using mini-batch statistics during training and maintains running statistics for evaluation. This creates a difference between training and inference modes. Very small or non-representative batches can make statistics noisy. Batch normalisation is not the same as scaling original input features.

### Practical comparison
Start with a baseline. Add one method at a time and compare train and validation curves, not only the final score. Use an untouched test set only once experiment choices are settled.

### Guided activity
In Notebook 42, compare an unregularised MLP and an L2-regularised model over several values of λ. Identify underfitting and overfitting patterns.

### Knowledge check
- Does dropout usually operate identically at inference?
- What does L2 penalise?
- Why do batch-normalisation running statistics matter?

**Answer guidance:** No; squared parameter magnitudes; evaluation uses stored statistics rather than current training mini-batch statistics.

---

## Lesson 08: Training diagnostics and gradient pathologies

### Learning objectives
Interpret learning curves, identify underfitting and overfitting, and describe vanishing gradients, exploding gradients, dead ReLU units and numerical instability.

A training curve shows how a quantity such as loss changes as optimisation proceeds. Always plot training and validation measures together. Training loss falling while validation loss rises is a common overfitting pattern. Both losses remaining high can indicate underfitting, poor features, bad optimisation or an unsuitable architecture.

**Vanishing gradients** become very small as derivatives are multiplied through many layers. Earlier layers then receive weak learning signals. Saturating sigmoid or tanh activations can contribute. **Exploding gradients** grow very large and can create unstable updates or non-finite values. Gradient clipping limits gradient magnitude in some systems, but does not fix a flawed model or data pipeline.

A **dead ReLU** unit produces zero output and zero local derivative for all observed inputs, so it may stop updating. Check activation distributions and feature scaling. Other failures include incorrect label shape, an unstable loss implementation, learning rates that are too large, a data split that leaks labels, and incorrect train/evaluation mode.

### Diagnosis sequence
1. Verify input and label shapes and check finite values.
2. Confirm a tiny model can overfit a tiny training subset.
3. Inspect loss, accuracy and probability distributions.
4. Inspect gradient norms and activation statistics.
5. Lower the learning rate if loss oscillates or becomes non-finite.
6. Compare train and validation curves.
7. Revisit the split, metric and target definition before increasing model complexity.

### Guided activity
Make a deliberately high learning-rate run, capture the training curve and explain the numerical evidence of instability. Restore a stable setting and compare.

### Knowledge check
- What is a likely overfitting pattern?
- Which layer's gradients are described as vanishing?
- What does a non-finite loss suggest checking first?

**Answer guidance:** Training loss falls while validation performance deteriorates; gradients in earlier layers become small; learning rate, inputs, loss calculation and numerical scale.

---

## Lesson 09: Framework workflows and automatic differentiation

### Learning objectives
Map a NumPy MLP onto a framework model, explain automatic differentiation and outline a correct PyTorch training loop.

A deep-learning framework supplies tensor operations, automatic differentiation, optimised kernels and device management. The mathematical model remains a composition of functions. Automatic differentiation records the operations that produced a loss and applies the chain rule to calculate derivatives with respect to parameters.

In PyTorch, a model is commonly defined as a subclass of torch.nn.Module. Layers and parameters are registered on the model. A training loop obtains predictions, calculates a scalar loss, clears old gradients, calls backward propagation and takes an optimiser step.

~~~python
import torch
from torch import nn

class BinaryMLP(nn.Module):
    def __init__(self, n_features: int, hidden_units: int = 16):
        super().__init__()
        self.network = nn.Sequential(
            nn.Linear(n_features, hidden_units),
            nn.ReLU(),
            nn.Linear(hidden_units, 1),
        )

    def forward(self, x):
        return self.network(x)  # logits, not probabilities

model = BinaryMLP(n_features=2)
loss_fn = nn.BCEWithLogitsLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.01)

for features, labels in train_loader:
    optimizer.zero_grad()
    logits = model(features)
    loss = loss_fn(logits, labels.float().reshape(-1, 1))
    loss.backward()
    optimizer.step()
~~~

The model returns logits, so BCEWithLogitsLoss is used rather than applying sigmoid before the loss. The zero_grad call clears accumulated gradients. backward computes derivatives. step updates parameters. For evaluation, call model.eval() and use torch.no_grad() so dropout and batch-normalisation behave correctly and gradients are not recorded.

### Framework comparison
NumPy makes each derivative visible but requires manual implementation and testing. PyTorch provides automatic differentiation and hardware-aware operations, but learners still need to understand tensor shapes, loss semantics, data splits and optimiser behaviour.

### Guided activity
Annotate each line of the loop above with the computation it performs. Identify where gradients are computed and where parameters change.

### Knowledge check
- Does backward() update weights by itself?
- Why use logits with BCEWithLogitsLoss?
- Why call eval() before validation?

**Answer guidance:** No, the optimiser step updates parameters; the combined loss is numerically stable; evaluation mode changes the behaviour of modules such as dropout and batch normalisation.

---

## Lesson 10: Reproducibility, hardware and responsible reporting

### Learning objectives
Design a reproducible neural experiment, identify hardware constraints and report model performance with limitations.

A reproducible experiment records the dataset version, preprocessing, target definition, train/validation/test split, random seeds, architecture, parameter count, loss, optimiser, learning rate, batch size, epoch count, early-stopping rule, software versions and hardware. Record the complete configuration, not merely final accuracy.

GPU acceleration is useful when the model and data can use the device efficiently. For a tiny tabular network, data transfer and launch overhead can outweigh compute gains. Measure wall-clock time on the same hardware, warm up appropriately and avoid claiming a universal speed advantage.

A report should include a simple baseline, training and validation curves, suitable test metrics, error analysis, calibration where probabilities inform decisions, and practical constraints such as latency, memory and maintenance. State that synthetic demonstrations do not establish performance on real data.

### Responsible use
Neural networks can encode biased sampling, measurement and historical decisions. Assess subgroup errors where justified, minimise sensitive data, document dataset permissions, and avoid interpreting hidden-layer activations as explanations without a validated method. A probability output is not automatically calibrated or a safe decision threshold.

### Guided activity
Prepare a one-page experiment record for the XOR model and a second plan for a real-world task. List what would need to change before the latter could be used operationally.

### Knowledge check
1. Why should a report include the split, random seed, optimiser and software versions?
2. Does a high score on a synthetic task establish fitness for a real-world decision?
3. Why might GPU acceleration fail to improve the runtime of a small tabular model?

**Answer guidance:** These details make the experiment reproducible; no, synthetic results do not establish external validity or fairness; data-transfer and launch overhead can outweigh the compute saved.

### Completion check
Can you explain the forward pass, derive a gradient, inspect a training curve, distinguish train from evaluation behaviour, reproduce a run and state what the experiment cannot establish? If not, revisit the relevant lesson and notebook.
