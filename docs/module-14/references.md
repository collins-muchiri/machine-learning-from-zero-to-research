# Module 14 references and source map

These sources support the mathematical and framework material. Consult current framework documentation for version-specific APIs.

## Neural-network foundations

1. Goodfellow, I., Bengio, Y. and Courville, A. (2016). *Deep Learning*. MIT Press. [Online book](https://www.deeplearningbook.org/). See the chapters on feedforward networks, numerical computation and optimisation.
2. Nielsen, M. A. (2015). *Neural Networks and Deep Learning*. [Free online book](https://neuralnetworksanddeeplearning.com/). A beginner-friendly treatment of perceptrons, sigmoid networks and backpropagation.
3. Glorot, X. and Bengio, Y. (2010). Understanding the difficulty of training deep feedforward neural networks. In *Proceedings of AISTATS*. [PMLR paper](https://proceedings.mlr.press/v9/glorot10a.html).
4. He, K., Zhang, X., Ren, S. and Sun, J. (2015). Delving deep into rectifiers: Surpassing human-level performance on ImageNet classification. [arXiv:1502.01852](https://arxiv.org/abs/1502.01852).
5. Srivastava, N. et al. (2014). Dropout: A simple way to prevent neural networks from overfitting. *Journal of Machine Learning Research*, 15, 1929–1958. [JMLR article](https://jmlr.org/papers/v15/srivastava14a.html).

## Official framework documentation

6. scikit-learn: [Supervised neural network models](https://scikit-learn.org/stable/modules/neural_networks_supervised.html), including MLPClassifier and MLPRegressor behaviour and limitations.
7. PyTorch: [Introduction to autograd](https://docs.pytorch.org/tutorials/beginner/basics/autogradqs_tutorial), [neural network tutorial](https://docs.pytorch.org/tutorials/beginner/blitz/neural_networks_tutorial), and [BCEWithLogitsLoss](https://docs.pytorch.org/docs/stable/generated/torch.nn.BCEWithLogitsLoss.html).
8. NumPy: [Array basics](https://numpy.org/doc/stable/user/absolute_beginners.html), [broadcasting](https://numpy.org/doc/stable/user/basics.broadcasting.html), and [random Generator](https://numpy.org/doc/stable/reference/random/generator.html).

## Framework documentation and optional setup

The course's core environment does not install PyTorch because a deep-learning runtime is not needed to execute the NumPy foundations. To install the optional dependency group in a local environment, use:

~~~bash
python -m pip install -e ".[deep-learning]"
~~~

The optional extra is intended for a compatible Python and operating-system environment. Follow the [official PyTorch installation selector](https://pytorch.org/get-started/locally/) for hardware-specific instructions if the generic package installation is unsuitable.

## Lesson-to-source map

| Lessons | Main sources |
|---|---|
| 1–2: perceptrons, layers and forward propagation | Goodfellow et al.; Nielsen |
| 3–4: losses, computational graphs and backpropagation | Goodfellow et al.; Nielsen; PyTorch autograd |
| 5: activation functions and initialisation | Glorot & Bengio; He et al. |
| 6: mini-batch training and optimisation | Goodfellow et al. |
| 7: regularisation, dropout and normalisation | Goodfellow et al.; Srivastava et al. |
| 8: training diagnostics | Goodfellow et al.; scikit-learn model evaluation |
| 9: automatic differentiation and framework workflows | PyTorch autograd and neural-network tutorials |
| 10: reproducibility and reporting | Course module development and research verification standards |

## Interpretation notes

The NumPy network is a compact teaching implementation; production frameworks add tested kernels, automatic differentiation, device support and mature tooling. The XOR dataset is synthetic and demonstrates representational capacity only. It does not establish generalisation to real-world data. MLPClassifier is a useful reference implementation but does not expose every low-level training diagnostic. Framework APIs may change; use documentation matching the installed release.
