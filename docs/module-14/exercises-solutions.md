# Module 14 exercises and solutions

Try each calculation before reading the worked answer.

## Foundation exercises

### 1. Neuron arithmetic
For x=(1,2,−1), w=(0.2,0.5,−0.4) and b=0.1, calculate z.

**Solution:** z=0.2+1.0+0.4+0.1=1.7.

### 2. Tensor shapes
A batch contains 64 examples with 10 features. A hidden layer has 20 units. Give the shapes of X, W₁, b₁ and H.

**Solution:** X is (64,10), W₁ is (10,20), b₁ can be (1,20) or (20,) with broadcasting, and H is (64,20).

### 3. Loss calculation
For y=0 and p=0.25, calculate binary cross-entropy for one example.

**Solution:** L=−[(0)ln(0.25)+(1)ln(0.75)]=−ln(0.75)≈0.288.

### 4. Perceptron limitation
Explain why one affine neuron cannot represent XOR.

**Solution:** Its decision boundary is a single line in two-dimensional input space. XOR assigns opposite corners to the same class, so no single straight line can separate the two classes.

## Applied exercises

### 5. Backpropagation
For x=3, p=0.8 and y=1, calculate the one-neuron gradients for w and b under sigmoid plus BCE.

**Solution:** dL/dz=p−y=−0.2. Thus dL/dw=(−0.2)(3)=−0.6 and dL/db=−0.2.

### 6. Parameter update
If θ=−1, gradient=−0.4 and learning rate=0.05, calculate the next parameter.

**Solution:** θ_new=−1−0.05(−0.4)=−0.98.

### 7. Activation choice
Name one advantage and one limitation of ReLU, and one limitation of sigmoid in hidden layers.

**Solution:** ReLU is computationally cheap and avoids positive-side saturation, but units can become inactive for negative inputs. Sigmoid can saturate at large absolute inputs, shrinking gradients.

### 8. Initialisation
Why is one constant value for every weight usually a poor initialisation?

**Solution:** Units in the same layer start with identical parameters and receive identical gradients, so they remain symmetric and learn the same features. Randomised, scale-aware initialisation breaks this symmetry.

## Critical reasoning exercises

### 9. Training and validation curves
Training loss continues to fall, but validation loss increases for several epochs. What should you investigate?

**Solution:** Overfitting is plausible. Consider early stopping based on validation data, stronger regularisation, a smaller model or more representative training data. Do not tune repeatedly on the final test set.

### 10. Gradient pathology
A deep network's early layers receive almost-zero gradients. Name two possible causes and two diagnostics.

**Solution:** Saturating activations and poorly scaled initialisation are possible causes. Inspect activation distributions and layer-wise gradient norms, then check input scaling and learning configuration.

### 11. Framework semantics
A model returns logits. Why is BCEWithLogitsLoss preferable to applying sigmoid and then ordinary BCE separately?

**Solution:** The combined operation uses a numerically stable formulation that avoids unnecessary overflow or underflow in extreme probability calculations.

### 12. Reproducibility
List at least six items needed to reproduce a neural experiment.

**Solution:** Dataset version, preprocessing, split, seed, architecture, initialisation, optimiser, learning rate, batch size, epoch/early-stopping settings, software versions and hardware details are appropriate examples.

## Practical challenge

Train a two-hidden-layer network or a scikit-learn MLP on XOR. Compare hidden widths 4, 8 and 16 under one fixed split. Record parameter counts, train/validation scores, losses and time. Explain why the best training score need not be the best model.
