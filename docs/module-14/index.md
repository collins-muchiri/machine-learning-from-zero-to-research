# Module 14: Neural Network Foundations

> **Teaching status:** In review. This branch contains the complete teaching package. It is not part of the published course until review, CI, notebook execution, strict site build, responsive checks and deployment have passed.

## Module at a glance

| Item | Description |
|---|---|
| Curriculum stage | Stage 3: Deep learning and modern model families |
| Prerequisites | Modules 02–04, 06, 07 and 11; Python, arrays, derivatives, probability and evaluation |
| Duration | Four weeks, approximately 40–48 hours |
| Lessons | 10 |
| Practical notebooks | 3, numbered 40–42 |
| Main tools | Python, NumPy, Matplotlib, scikit-learn; optional PyTorch |
| Capstone | Build, diagnose and communicate a small neural classification system |

## Why this module matters

A neural network is a parameterised function built by composing simple transformations. Training adjusts its weights and biases so that predictions reduce a chosen loss on training examples. Understanding the process requires more than calling a fit method: learners need to understand matrix shapes, the forward pass, the chain rule, numerical stability, initialisation, optimisation and generalisation.

This module makes those ideas visible. Learners calculate a neuron by hand, implement a one-hidden-layer network in NumPy, inspect gradients numerically, and compare the result with a maintained machine-learning framework. The XOR problem is used because a linear classifier cannot separate its classes with one straight boundary, whereas a network with a nonlinear hidden layer can represent the pattern.

All datasets used in the core course examples and notebooks are **synthetic**. They demonstrate mathematical and software behaviour; they do not establish performance, fairness or operational validity for any real population.

## Learning outcomes

By the end of this module, learners should be able to:

1. Explain neurons, weights, biases, layers, activations and network architecture.
2. Calculate a perceptron output and explain the limits of a single linear decision boundary.
3. Trace tensor shapes through a multilayer perceptron (MLP) forward pass.
4. Select and calculate suitable regression and classification loss functions.
5. Derive output-layer and hidden-layer gradients using the chain rule.
6. Explain backpropagation as efficient application of the chain rule over a computational graph.
7. Compare sigmoid, tanh, ReLU and softmax, including saturation and gradient behaviour.
8. Explain Xavier/Glorot and He initialisation and why parameter scale matters.
9. Train mini-batch networks, distinguish epochs from updates and compare SGD with Adam.
10. Diagnose overfitting, underfitting, vanishing or exploding gradients and unstable optimisation.
11. Explain L2 regularisation, dropout and batch normalisation, including training/inference differences.
12. Implement a reproducible experiment and communicate its limitations.

## Prerequisite readiness

You should be comfortable with Python functions, NumPy indexing and matrix multiplication, vector and matrix shapes, derivatives and the chain rule, probability, and train/validation/test separation. Review Modules 02 and 03 for linear algebra and calculus, Module 04 for probability, Module 07 for evaluation and Module 11 for optimisation.

## Learning pathway

1. Perceptrons, neurons and multilayer networks.
2. Forward propagation and tensor shapes.
3. Regression and classification loss functions.
4. Computational graphs, derivatives and backpropagation.
5. Activation functions and parameter initialisation.
6. Mini-batch training and optimiser behaviour.
7. Regularisation, dropout and batch normalisation.
8. Training curves, diagnostics and gradient pathologies.
9. Framework workflows and automatic differentiation.
10. Reproducibility, hardware and experiment reporting.

## Practical notebooks

| Notebook | Focus | Lessons |
|---|---|---|
| [40: Neurons, forward pass and backpropagation](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/40_neurons_forward_pass_and_backpropagation.ipynb) | Hand calculations, vectorised forward pass and finite-difference gradient check | 1–4 |
| [41: NumPy MLP and nonlinear classification](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/41_numpy_mlp_and_xor_classification.ipynb) | Train a transparent network on XOR and interpret its decision surface | 4–6, 8 |
| [42: Optimisation, regularisation and framework comparison](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/42_training_diagnostics_and_framework_comparison.ipynb) | Compare activations and optimisers, inspect validation curves and use an optional framework example | 6–10 |

## Reusable Python package

The tested src/module14 package provides a reproducible XOR data generator and a NumPy MLP with one hidden layer, ReLU or tanh activation, sigmoid binary output, stable binary cross-entropy, mini-batch SGD or Adam, L2 penalty, training history with optional validation loss and accuracy, single-row inference, probability predictions and a gradient-inspection method.

The implementation is deliberately small and educational. It is not a replacement for a production framework, GPU kernels, automatic differentiation or comprehensive experiment management.

## Framework choice

The core package and all three notebooks run with the repository's existing NumPy and scikit-learn environment. PyTorch is an optional framework pathway. Install the deep-learning extra described in [the setup notes](references.md#framework-documentation) only when you intend to run the optional PyTorch cells. CI does not download or install PyTorch, so the optional section is skipped when the package is absent.

## Assessment overview

| Component | Weight |
|---|---:|
| Neuron, architecture and forward-pass reasoning | 15% |
| Loss functions and numerical calculations | 10% |
| Backpropagation and gradient verification | 20% |
| Activation and initialisation experiments | 10% |
| Training and regularisation laboratory | 15% |
| Reproducible capstone | 25% |
| Communication and reflection | 5% |
| **Total** | **100%** |

Proposed pass mark: 70%. See [Assessment](assessment.md).

## Module resources

- [Ten lesson guides](lessons.md)
- [Worked examples](worked-examples.md)
- [Exercises and worked solutions](exercises-solutions.md)
- [Applied case study](case-study.md)
- [Assessment and marking rubric](assessment.md)
- [Neural-network capstone](project.md)
- [References and source map](references.md)

## Completion criteria

Complete all ten lessons, attempt the exercises, execute all three notebooks from clean kernels, verify at least one analytical gradient against a finite-difference approximation, compare a baseline with a trained nonlinear network, interpret training and validation behaviour, and submit the capstone with reproducible setup, tests, limitations and an experiment report.

## Continue through the course

[Previous: Module 13, Causal Machine Learning](../module-13/index.md)

[Next: Module 15, Computer Vision](../curriculum/deep-learning.md#module-15-computer-vision)
