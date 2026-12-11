# Stage 3: Deep learning and modern model families

> **Teaching status:** Modules 14–17 have published teaching packages. Modules 18–20 remain curriculum outlines. See the [development status](development-status.md).

This stage moves from neural network fundamentals to specialist architectures. Learners should focus on the relationship between data, architecture, objective, optimisation, evaluation and computational cost.

## Module 14: Neural Network Foundations

### Lessons
1. Perceptrons and multilayer networks
2. Forward propagation
3. Loss functions for regression and classification
4. Backpropagation and automatic differentiation
5. Activation functions and initialisation
6. Optimisation, batch size and learning-rate schedules
7. Regularisation, dropout and normalisation
8. Training diagnostics and gradient pathologies
9. Framework workflows with PyTorch
10. Reproducibility and hardware-aware training

**Lab:** Implement a small neural network using NumPy, then reproduce it with a deep learning framework.

**Published teaching package:** [Ten complete lessons, three notebooks, a tested NumPy MLP, gradient-check tests, worked examples, exercises, case study, assessment and capstone](../module-14/index.md).

**Exit evidence:** Explain a forward and backward pass and diagnose overfitting from learning curves.

## Module 15: Computer Vision

### Lessons
1. Image representation, colour spaces and preprocessing
2. Convolution and pooling
3. CNN architectures and receptive fields
4. Transfer learning and fine-tuning
5. Image classification
6. Object detection
7. Semantic and instance segmentation
8. Data augmentation and robustness
9. Vision transformers
10. Evaluation, dataset shift and responsible image use

**Lab:** Use the three CPU-runnable notebooks to inspect image arrays, calculate convolution and pooling operations, compare image metrics and probe a controlled robustness condition.

**Published teaching package:** [Ten complete lessons, three notebooks, NumPy image operations, worked examples, exercises and solutions, case study, assessment, capstone and lesson-to-source map](../module-15/index.md).

**Exit evidence:** Submit a documented image-model study with class-wise errors, a leakage-safe spatial or temporal split, provenance, a robustness test and clear limitations.

## Module 16: Sequence Models and Natural Language Processing

### Lessons
1. Text normalisation and tokenisation
2. Vocabulary construction, subwords and embeddings
3. Sequence representation and recurrent neural networks
4. Long short-term memory and gated recurrent units
5. Language modelling and next-token prediction
6. Attention mechanisms
7. Transformer architecture and positional information
8. Document classification and evaluation
9. Information retrieval and semantic search
10. Responsible language systems

**Lab:** Use the three CPU-runnable notebooks to inspect tokenisation and vectorisation, calculate recurrent and attention operations, and evaluate a traceable document-retrieval baseline.

**Published teaching package:** [Ten complete lessons, three notebooks, tested tokenisation and sequence utilities, TF-IDF retrieval, attention and masking operations, worked examples, exercises and solutions, case study, assessment, capstone and lesson-to-source map](../module-16/index.md).

**Exit evidence:** Submit a traceable retrieval system with held-out relevance judgements, ranking metrics, a failure review, source metadata and responsible-use safeguards.

## Module 17: Generative Modelling

### Lessons
1. Generative versus discriminative objectives
2. Autoregressive models
3. Variational autoencoders
4. Generative adversarial networks
5. Normalising flows
6. Diffusion model principles
7. Latent spaces and conditioning
8. Sampling, guidance and controllability
9. Evaluation of generated content
10. Data provenance, memorisation and misuse risks

**Lab:** Use three CPU-runnable notebooks to calculate autoregressive sequence probabilities, inspect VAE and GAN objective terms, verify an invertible flow, apply a diffusion noise schedule and compare synthetic sample distributions. Optional framework work may train a small neural generator, but large pretrained models are not required.

**Published teaching package:** [Ten complete lessons, three executable notebooks, tested autoregressive, VAE, GAN, flow, diffusion and evaluation utilities, worked examples, exercises and solutions, synthetic case study, assessment, capstone and lesson-to-source map](../module-17/index.md).

**Exit evidence:** Compare at least two generative modelling families by target distribution, objective, sampling process, evaluation evidence, strengths and limitations. Submit a reproducible experiment with source provenance and a responsible-use decision.

## Module 18: Reinforcement Learning

### Lessons
1. Agents, environments, states, actions and rewards
2. Markov decision processes
3. Returns, discounting and Bellman equations
4. Dynamic programming
5. Monte Carlo and temporal-difference learning
6. Q-learning and SARSA
7. Deep Q-networks
8. Policy gradients and actor-critic methods
9. Exploration, offline RL and evaluation
10. Safety, reward misspecification and deployment constraints

**Lab:** Train an agent in a simple simulated environment and compare learning curves across seeds.

**Exit evidence:** Explain the difference between value-based and policy-based methods and why reward design is consequential.

## Module 19: Graph Machine Learning

### Lessons
1. Graphs, nodes, edges and graph features
2. Graph representations and sampling
3. Message passing and graph convolution
4. Graph attention networks
5. Node, edge and graph prediction
6. Knowledge graphs and link prediction
7. Temporal and heterogeneous graphs
8. Graph embeddings
9. Scalability and evaluation leakage
10. Privacy and fairness in relational data

**Lab:** Build a graph learning baseline and compare it with a non-graph baseline.

**Exit evidence:** Explain when graph structure adds useful information and how graph splits can leak information.

## Module 20: Multimodal Machine Learning

### Lessons
1. Modalities, alignment and representation
2. Early, late and hybrid fusion
3. Contrastive learning
4. Joint embedding spaces
5. Vision-language models
6. Audio-text and speech systems
7. Multimodal transformers
8. Missing modalities and modality imbalance
9. Evaluation across modalities
10. Safety, consent and provenance

**Lab:** Build a small multimodal retrieval or classification demonstration using data with clear permissions.

**Exit evidence:** Explain alignment and fusion choices, and identify risks created by combining sensitive modalities.

## Stage 3 integrated project: Specialist model study

Choose one specialist domain. Define a baseline, justify the architecture, document data permissions, run controlled experiments, compare relevant metrics, analyse failure cases and publish a reproducible technical report.


## Published teaching packages

- **Module 15: Computer Vision:** ten lessons, three notebooks, tested NumPy image operations, detection and segmentation metrics, case study, assessment and satellite-imagery capstone.
- **Module 16: Sequence Models and NLP:** ten lessons, three notebooks, tested tokenisation, sequence utilities, TF-IDF retrieval, scaled attention, positional encoding and an inspectable RNN, with a document-retrieval capstone.
- **Module 17: Generative Modelling:** ten lessons, three CPU-runnable notebooks, tested autoregressive, VAE, GAN, flow, diffusion and sample-evaluation utilities, a synthetic case study, assessment and reproducible capstone.
