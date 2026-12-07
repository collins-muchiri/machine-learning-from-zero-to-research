# Stage 1: Orientation, programming and foundations

This stage builds the conceptual, computational and mathematical foundations used throughout the course.

## Module 00: Introduction to Machine Learning

**Purpose:** Understand what machine learning can and cannot do, how learning problems are formulated and how evidence is used to evaluate systems.

### Lessons
1. What machine learning is: tasks, models, data and objectives
2. AI, machine learning, deep learning and statistical learning
3. Supervised, unsupervised, self-supervised and reinforcement learning
4. Regression, classification, ranking, clustering and generation
5. The ML lifecycle: problem framing to monitoring
6. Data, labels, features, targets and leakage
7. Baselines, benchmarks and the no-free-lunch perspective
8. Responsible ML: privacy, fairness, safety, transparency and accountability

**Lab:** Frame a real problem as an ML task. Define the unit of analysis, target, intended user, baseline and evaluation metric.

**Assessment:** Explain when a rule-based system is preferable to ML and identify at least five risks in a proposed predictive system.

**Exit evidence:** A one-page problem framing document with a testable objective and limitations.

**Teaching materials:** [Complete Module 00 lessons, notebooks, assessment and portfolio materials](../module-00/index.md).

## Module 01: Python Programming for Machine Learning

**Prerequisites:** Module 00 recommended; no previous programming experience is required.  
**Purpose:** Develop reliable programming skills for data analysis, scientific computing and machine learning workflows.

### Lessons
1. Python installation, virtual environments, package management and notebooks
2. Syntax, variables, types, operators and control flow
3. Built-in data structures: lists, tuples, dictionaries, sets and comprehensions
4. Functions, arguments, scope, documentation, modules and packages
5. File handling with paths, text, CSV, JSON and exception handling
6. NumPy arrays, shapes, dtypes, indexing, broadcasting and vectorisation
7. pandas Series and DataFrames, data transformations, missingness and joins
8. Visualisation and exploratory diagnostics with Matplotlib
9. Debugging, tracebacks, assertions and logging
10. Unit testing with pytest and maintainable code organisation
11. Integrated data-quality validation and reporting workflow

**Capstone:** Build a reusable data-quality audit toolkit that checks schema, missingness, duplicates, numeric ranges and approved categories; produces charts and a machine-readable report; preserves raw source data; and includes automated tests.

**Teaching materials:** [Complete Module 01 lessons, notebooks, solutions and data-quality capstone](../module-01/index.md).

## Module 02: Linear Algebra for Machine Learning

**Prerequisites:** Modules 00 and 01; algebra and basic functions.  
**Purpose:** Understand the geometry and computation behind data representations, regression and dimensionality reduction.

### Lessons
1. Scalars, vectors, matrices and array shapes
2. Vector operations, norms, distances and projections
3. Dot products, angles and weighted sums
4. Matrix operations, multiplication and linear transformations
5. Tensors, reshaping, transposition, broadcasting and contractions
6. Linear systems, rank, linear independence and least squares
7. Eigenvalues, eigenvectors and symmetric covariance matrices
8. Singular value decomposition and low-rank approximation
9. Principal component analysis and dimensionality reduction
10. Numerical conditioning, stability and ML applications

**Practical notebooks:** Vector and matrix operations; linear systems and decompositions; an integrated regression and PCA project.

**Capstone:** Implement reusable NumPy linear algebra utilities, fit a least-squares regression model, perform SVD-based PCA, compare low-rank reconstructions and document numerical limitations.

**Assessment:** Solve small matrix problems by hand and verify computationally; implement regression and PCA; explain rank, residuals, singular values and explained variance.

**Exit evidence:** A reproducible notebook or package that demonstrates linear regression and dimensionality reduction with documented mathematics, tests and interpretation.

**Teaching materials:** [Complete Module 02 lessons, notebooks, worked examples and portfolio project](../module-02/index.md).

## Module 03: Calculus and Optimisation Foundations

**Prerequisites:** Modules 00, 01 and 02; algebra, functions, vectors, matrices and least-squares regression.  
**Purpose:** Understand how derivatives and gradients quantify changes in model error and how iterative optimisation uses this information to learn model parameters.

### Lessons
1. Functions, limits and continuity
2. Derivatives and rates of change
3. Partial derivatives and gradients
4. Chain rule and computational graphs
5. Jacobians and Hessians
6. Taylor approximation
7. Gradient descent and learning rates
8. Convexity and local versus global minima
9. Constrained optimisation and Lagrange multipliers
10. Numerical differentiation and gradient checking

**Practical notebooks:** Functions and derivatives; gradients and computational graphs; gradient descent and a NumPy linear regression capstone.

**Capstone:** Derive and implement linear regression loss and gradients, train with gradient descent, compare learning rates, verify the gradients numerically and benchmark against Module 02 least squares.

**Assessment:** Mathematical derivations, optimisation diagnostics, convexity analysis, numerical gradient checking and a tested implementation.

**Teaching materials:** [Complete Module 03 lessons, worked examples, exercises, assessment and NumPy project](../module-03/index.md).

## Module 04: Probability and Statistics

**Prerequisites:** Algebra and Python; calculus is recommended.  
**Purpose:** Develop rigorous reasoning about uncertainty, distributions, sampling and statistical evidence.

### Lessons
1. Events, sample spaces and probability axioms
2. Conditional probability and Bayes' theorem
3. Independence and dependence
4. Random variables and common distributions
5. Expectation, variance and covariance
6. Joint, marginal and conditional distributions
7. Sampling, estimators and sampling distributions
8. Law of large numbers and central limit theorem
9. Confidence intervals and hypothesis testing
10. Likelihood, maximum likelihood and Bayesian inference
11. Correlation, confounding and uncertainty
12. Multiple comparisons and statistical power

**Practical notebooks:** Probability fundamentals; distributions, sampling and inference; Bayesian probabilistic modelling.

**Capstone:** Model synthetic weekly service requests with a Gamma-Poisson model and referral completion with a Beta-Binomial model. Compare frequentist and Bayesian estimates, conduct posterior predictive simulation and communicate limitations.

**Assessment:** Probability calculations, distribution selection, sampling and inference, Bayesian reasoning, reproducible analysis and communication.

**Teaching materials:** [Complete Module 04 lessons, worked examples, exercises, case study, assessment and capstone](../module-04/index.md).

## Module 05: Data Science and Scientific Computing

**Prerequisites:** Python, NumPy and pandas from Module 01; introductory statistics from Module 04.  
**Purpose:** Build complete, validated and reproducible workflows for acquiring, documenting, cleaning, exploring and communicating data.

### Lessons
1. The scientific data workflow and analytical problem framing
2. Data acquisition and formats: CSV, JSON, Excel, Parquet, SQLite and APIs
3. Data provenance, metadata, licensing and responsible data management
4. Schemas, data dictionaries, keys and relational structures
5. Data quality assessment: missingness, duplicates, validity and integrity
6. Cleaning, transformations, joins and aggregation
7. Exploratory data analysis and descriptive summaries
8. Scientific visualisation and chart interpretation
9. Efficient scientific computing: vectorisation, memory, chunking and benchmarking
10. Reproducible scientific research: environments, notebooks, scripts and version control
11. Data pipelines, automated validation and testing
12. Scientific reporting, communication and peer review

**Practical notebooks:** Data acquisition and provenance; data quality, cleaning and EDA; reproducible scientific data pipeline.

**Capstone:** Transform synthetic service request, site and stock records into reproducible evidence. Preserve raw data, document provenance, audit quality, clean and join records, produce visualisations, test a reusable pipeline and write an evidence brief.

**Assessment:** Concepts, provenance, data quality, transformations, EDA, scientific computing, automated tests and reporting.

**Teaching materials:** [Complete Module 05 lessons, worked examples, exercises, case study, assessment and capstone](../module-05/index.md).

## Stage 1 integrated project: Data investigation

Select a public dataset with clear provenance and licence. Formulate a question, create a data dictionary, assess missingness and quality, perform exploratory analysis, visualise relevant patterns and write a limitations section. Do not infer causality from observational association.
