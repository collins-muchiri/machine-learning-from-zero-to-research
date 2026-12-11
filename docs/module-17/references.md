# Module 17 references and lesson-to-source map

The references below support the mathematical foundations and major model families. Primary papers establish the original formulations; later reviews and standards support comparison and governance. Accessed 11 December 2026. Consult the current official software documentation for version-specific API behaviour.

## General generative modelling

1. Bond-Taylor, S., Leach, A., Long, Y. and Willcocks, C. G. (2022). Deep Generative Modelling: A Comparative Review of VAEs, GANs, Normalizing Flows, Energy-Based and Autoregressive Models. *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 44(11), 7327–7347. [DOI: 10.1109/TPAMI.2021.3116668](https://doi.org/10.1109/TPAMI.2021.3116668).
2. Murphy, K. P. (2022). *Probabilistic Machine Learning: An Introduction*. MIT Press. [Online book](https://probml.github.io/pml-book/book1.html).

## Autoregressive models and variational autoencoders

3. van den Oord, A., Dieleman, S., Zen, H. et al. (2016). WaveNet: A Generative Model for Raw Audio. [arXiv:1609.03499](https://arxiv.org/abs/1609.03499).
4. Kingma, D. P. and Welling, M. (2014). Auto-Encoding Variational Bayes. [arXiv:1312.6114](https://arxiv.org/abs/1312.6114).
5. Rezende, D. J., Mohamed, S. and Wierstra, D. (2014). Stochastic Backpropagation and Approximate Inference in Deep Generative Models. [arXiv:1401.4082](https://arxiv.org/abs/1401.4082).

## Generative adversarial networks

6. Goodfellow, I. et al. (2014). Generative Adversarial Nets. *Advances in Neural Information Processing Systems*. [Proceedings paper](https://papers.nips.cc/paper/5423-generative-adversarial-nets).
7. Salimans, T. et al. (2016). Improved Techniques for Training GANs. [arXiv:1606.03498](https://arxiv.org/abs/1606.03498).

## Normalising flows

8. Dinh, L., Sohl-Dickstein, J. and Bengio, S. (2017). Density estimation using Real NVP. [arXiv:1605.08803](https://arxiv.org/abs/1605.08803).
9. Papamakarios, G. et al. (2021). Normalizing Flows for Probabilistic Modeling and Inference. *Journal of Machine Learning Research*, 22(57), 1–64. [JMLR article](https://www.jmlr.org/papers/v22/19-1028.html).

## Diffusion models

10. Ho, J., Jain, A. and Abbeel, P. (2020). Denoising Diffusion Probabilistic Models. [arXiv:2006.11239](https://arxiv.org/abs/2006.11239).
11. Nichol, A. Q. and Dhariwal, P. (2021). Improved Denoising Diffusion Probabilistic Models. [arXiv:2102.09672](https://arxiv.org/abs/2102.09672).
12. Song, Y. et al. (2021). Score-Based Generative Modeling through Stochastic Differential Equations. [arXiv:2011.13456](https://arxiv.org/abs/2011.13456).
13. Karras, T. et al. (2022). Elucidating the Design Space of Diffusion-Based Generative Models. [arXiv:2206.00364](https://arxiv.org/abs/2206.00364).

## Evaluation, software and responsible use

14. Heusel, M. et al. (2017). GANs Trained by a Two Time-Scale Update Rule Converge to a Local Nash Equilibrium. [arXiv:1706.08500](https://arxiv.org/abs/1706.08500). Introduces the common FID evaluation convention.
15. Sajjadi, M. S. M. et al. (2018). Assessing Generative Models via Precision and Recall. [arXiv:1806.00035](https://arxiv.org/abs/1806.00035).
16. Autio, C. et al. (2024). Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile. NIST AI 600-1. [DOI: 10.6028/NIST.AI.600-1](https://doi.org/10.6028/NIST.AI.600-1).
17. NumPy, [random Generator documentation](https://numpy.org/doc/stable/reference/random/generator.html), for seeded random number generation and reproducible sampling.

## Lesson-to-source map

| Lessons | Main sources |
|---|---|
| 1: Generative versus discriminative objectives | Murphy; Bond-Taylor et al. |
| 2: Autoregressive models | Murphy; van den Oord et al. |
| 3: Variational autoencoders | Kingma and Welling; Rezende et al. |
| 4: Generative adversarial networks | Goodfellow et al.; Salimans et al. |
| 5: Normalising flows | Dinh et al.; Papamakarios et al. |
| 6: Diffusion principles | Ho et al.; Nichol and Dhariwal; Song et al. |
| 7: Latent spaces and conditioning | Kingma and Welling; Goodfellow et al.; Bond-Taylor et al. |
| 8: Sampling and guidance | Ho et al.; Nichol and Dhariwal; Karras et al. |
| 9: Evaluation of generated content | Heusel et al.; Sajjadi et al.; Bond-Taylor et al. |
| 10: Provenance, memorisation and responsible use | NIST AI 600-1; course research governance and data-provenance requirements |

## Interpretation notes

The course autoregressive implementation is a smoothed context-count model, not a neural language model. The VAE functions calculate Gaussian terms and reparameterised samples, not a trained encoder or decoder. The GAN utilities calculate objective values, not an adversarial training loop. The flow package contains a two-dimensional affine coupling layer, not a deep flow architecture. The diffusion package implements schedule and Gaussian transition arithmetic, not a learned denoiser. These boundaries are intentional and must be stated when reporting results.

MMD and sliced Wasserstein distance depend on sample size, metric settings and representation. They can reveal some distributional differences but cannot prove semantic quality, privacy, fairness or operational validity. FID requires a feature extractor and is not implemented in the CPU-only core path.
