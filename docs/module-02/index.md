# Module 02: Linear Algebra for Machine Learning

> **New to this material?** Start with the [Beginner learning guide](../beginner-learning-guide.md) for help with mathematical notation, formulas, technical vocabulary and code examples.

> **Visual revision:** [Open the course gallery](../visual-learning-gallery.md) for a labelled chart, concept prompt and revision questions linked to this module.


**Stage:** Mathematical foundations  
**Suggested duration:** 4 weeks | **Study effort:** 35–45 hours  
**Level:** Beginner to intermediate mathematics, with computational extensions  
**Prerequisites:** Modules 00 and 01; Python and NumPy fundamentals; algebra and basic functions

## Purpose

Linear algebra is the language used to represent data, model parameters, transformations and many machine learning computations. A dataset can be represented as a matrix, a neural network layer as a matrix transformation, a linear model as a weighted sum, and a dimensionality-reduction method as a transformation into a lower-dimensional coordinate system.

This module develops both the mathematical reasoning and the NumPy implementation. You will move from scalars, vectors and matrices to systems of equations, least-squares regression, eigenvalues, eigenvectors and singular value decomposition (SVD). The integrated project uses one reproducible synthetic dataset to build a linear regression solution and investigate principal component analysis (PCA).

## Learning outcomes

By the end of the module, you should be able to:

1. Distinguish scalars, vectors, matrices and higher-dimensional tensors and describe their shapes.
2. Perform vector addition, scalar multiplication, norms, distances and projections.
3. Calculate dot products and interpret them geometrically and computationally.
4. Perform matrix multiplication and reason about compatible dimensions.
5. Express linear transformations and tensor operations using NumPy.
6. Represent a system of linear equations as Ax=b, assess its structure and solve suitable systems.
7. Explain rank, linear independence, span, basis and column space.
8. Derive and compute a least-squares solution for an overdetermined system.
9. Explain eigenvalues and eigenvectors and calculate them for suitable matrices.
10. Interpret covariance matrices and connect their eigenvectors to principal directions.
11. Explain SVD and use it to produce low-rank approximations.
12. Implement linear regression and an SVD-based PCA workflow with NumPy.
13. Evaluate reconstruction error, explained variance and numerical limitations.

## Stakeholder design review

| Stakeholder | Main concern | Agreed contribution |
|---|---|---|
| Student | Abstract notation and unfamiliar mathematical language | Begin with geometric intuition, small arrays and worked calculations |
| Instructor | Mathematical accuracy and conceptual depth | Include definitions, derivations, shape reasoning and progressive exercises |
| Curriculum reviewer | Alignment with Modules 00 and 01 | Keep the established lessons, notebooks, worked examples, assessment, case study and portfolio format |
| Project manager | Scope and measurable completion | Three notebooks, one integrated project, automated acceptance tests and staged deliverables |
| Data scientist | Practical relevance to machine learning | Connect products and decompositions to regression, covariance, PCA and compression |

**Design decisions:** do not teach NumPy as a substitute for mathematical understanding; introduce notation alongside computation. Separate the order of a tensor (number of axes) from matrix rank (dimension of the column space). Teach normal equations as a derivation, but use NumPy least-squares routines for the practical implementation because explicitly forming A-transpose-A can worsen numerical conditioning. Teach PCA through both covariance eigen-decomposition and SVD so learners understand their relationship.

## Lesson sequence

| Lesson | Topic | Practical evidence |
|---|---|---|
| 1 | Scalars, vectors and matrices | Create objects with correct shapes and identify their meanings |
| 2 | Vector operations, norms and geometry | Calculate distances, angles and projections |
| 3 | Dot products and weighted sums | Connect a dot product to a linear model |
| 4 | Matrices, multiplication and linear transformations | Compose transformations and verify dimensions |
| 5 | Tensors and multidimensional operations | Index, reshape, transpose, reduce and contract axes |
| 6 | Linear systems, rank and least squares | Solve Ax=b and fit an overdetermined model |
| 7 | Eigenvalues and eigenvectors | Analyse directions and symmetric covariance matrices |
| 8 | Singular value decomposition | Reconstruct and compress matrices |
| 9 | PCA and dimensionality reduction | Project data and interpret explained variance |
| 10 | Numerical stability and ML applications | Diagnose conditioning, scaling and decomposition limits |

## Concept map

~~~mermaid
flowchart TD
 A[Scalars, vectors, matrices] --> B[Vector geometry and dot products]
 B --> C[Matrix products and transformations]
 C --> D[Tensors and shape operations]
 C --> E[Linear systems and least squares]
 E --> F[Linear regression]
 C --> G[Eigenvalues and eigenvectors]
 G --> H[Covariance and principal directions]
 H --> I[PCA]
 C --> J[Singular value decomposition]
 J --> I
 J --> K[Low-rank approximation and compression]
 I --> L[Integrated NumPy project]
 F --> L
 K --> L
~~~

## Practical notebooks

1. [Notebook 01: Vectors, matrices and tensors](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/04_linear_algebra_basics.ipynb)
2. [Notebook 02: Linear systems, eigenvalues and SVD](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/05_linear_systems_eigen_svd.ipynb)
3. [Notebook 03: Regression and dimensionality reduction project](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/06_regression_and_pca_project.ipynb)

## Additional learning materials

- [Full lessons 1–10](lessons.md)
- [Mathematical and computational worked examples](worked-examples.md)
- [Exercises and worked solutions](exercises-solutions.md)
- [Case study: service-demand modelling and feature compression](case-study.md)
- [Assessment, answer key and marking rubric](assessment.md)
- [Portfolio project: NumPy linear algebra laboratory](project.md)

## Recommended study plan

| Week | Focus | Deliverable |
|---|---|---|
| 1 | Scalars, vectors, norms, dot products and matrix operations | Notebook 01 and vector worksheet |
| 2 | Tensor operations, linear systems, rank and least squares | Notebook 02 and derivation exercises |
| 3 | Eigenvalues, eigenvectors, SVD and PCA | Decomposition worksheet and PCA practical |
| 4 | Numerical stability and integrated project | Notebook 03, tests and portfolio report |

## Completion standard

You are ready for Module 03 when you can explain the dimensions of each operation; calculate dot products and matrix products by hand for small examples; solve a small linear system; distinguish an exact solution from a least-squares fit; interpret eigenvectors and singular values; implement regression and PCA with NumPy; and explain the assumptions and limitations of the results.

**Responsible computation:** all notebook datasets are synthetic. Record array shapes, units and preprocessing decisions. Do not interpret a principal component as a causal factor, and do not treat a numerically produced solution as reliable without checking residuals and conditioning.


## Next step

Continue to [Module 03: Calculus and Optimisation Foundations](../module-03/index.md). Review the completion standard above before progressing.

## Continue through the course

<div class="module-path-nav" markdown>

<div markdown>

<span class="path-label">PREVIOUS MODULE</span>

[Module 01: Python Programming for Machine Learning](../module-01/index.md)

</div>

<div markdown>

<span class="path-label">NEXT MODULE</span>

[Module 03: Calculus and Optimisation Foundations](../module-03/index.md)

</div>

</div>
