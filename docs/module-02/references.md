# Module 02 references and section-level source map

This module covers vectors and matrices, linear transformations, linear systems, rank, least squares, eigenvalues, singular value decomposition (SVD), principal component analysis (PCA) and numerical conditioning. The map below identifies the sections that support each lesson. It does not mean that every paragraph, derivation or example has already received a nearby citation.

## References

### 1. Strang (2016): *Introduction to Linear Algebra*, 5th edition {#strang-linear-algebra}

Strang, G. (2016). *Introduction to Linear Algebra* (5th ed.). Wellesley-Cambridge Press. ISBN 978-0-9802327-7-6. Author-maintained [5th-edition book site and table of contents](https://math.mit.edu/~gs/linearalgebra/ila5/indexila5.html).

**Relevant sections:** §§1.1–1.3 (vectors, dot products and matrices); §§2.1–2.7 (linear equations and matrix operations); §§3.1–3.5 (vector spaces, rank, independence and dimension); §§4.1–4.4 (orthogonality, projections and least squares); §§6.1, 6.4–6.5 (eigenvalues, symmetric and positive-definite matrices); §§7.2–7.4 (SVD, PCA and SVD geometry); §§8.1–8.2 (linear transformations); §§11.1–11.2 (numerical elimination, norms and condition numbers).

### 2. Jolliffe and Cadima (2016): “Principal Component Analysis: A Review and Recent Developments” {#jolliffe-cadima-2016}

Jolliffe, I. T., & Cadima, J. (2016). Principal component analysis: A review and recent developments. *Philosophical Transactions of the Royal Society A, 374*(2065), 20150202. https://doi.org/10.1098/rsta.2015.0202.

**Relevant material:** PCA, dimensionality reduction, variance, principal directions and multivariate interpretation. Use this source when discussing the statistical meaning and limitations of PCA, not as a general reference for every matrix identity.

### 3. Eckart and Young (1936): “The Approximation of One Matrix by Another of Lower Rank” {#eckart-young-1936}

Eckart, C., & Young, G. (1936). The approximation of one matrix by another of lower rank. *Psychometrika, 1*(3), 211–218. https://doi.org/10.1007/BF02288367.

**Relevant material:** the foundational lower-rank matrix approximation problem. Cite this original paper together with Strang §7.4 when explaining the best rank-r approximation result; state the norm under which the approximation error is minimised.

### 4. NumPy Developers: *Linear Algebra reference* {#numpy-linalg}

NumPy Developers. (2026). *Linear algebra (numpy.linalg)*. NumPy 2.5 reference documentation. https://numpy.org/doc/stable/reference/routines.linalg.html. The repository's CI lock pins NumPy 2.5.5.

**Relevant API pages:** [numpy.linalg.norm](https://numpy.org/doc/stable/reference/generated/numpy.linalg.norm.html), [numpy.linalg.matrix_rank](https://numpy.org/doc/stable/reference/generated/numpy.linalg.matrix_rank.html), [numpy.linalg.solve](https://numpy.org/doc/stable/reference/generated/numpy.linalg.solve.html), [numpy.linalg.lstsq](https://numpy.org/doc/stable/reference/generated/numpy.linalg.lstsq.html), [numpy.linalg.eigh](https://numpy.org/doc/stable/reference/generated/numpy.linalg.eigh.html), [numpy.linalg.svd](https://numpy.org/doc/stable/reference/generated/numpy.linalg.svd.html), and [numpy.linalg.cond](https://numpy.org/doc/stable/reference/generated/numpy.linalg.cond.html). For array axes, dimensionality and shape, see the [NumPy quickstart](https://numpy.org/doc/stable/user/quickstart.html). Check the installed version before relying on version-specific defaults or return conventions.

### 5. NumPy Developers: *Broadcasting* {#numpy-broadcasting}

NumPy Developers. (2026). *Broadcasting*. NumPy 2.5 User Guide. https://numpy.org/doc/2.5/user/basics.broadcasting.html.

**Relevant material:** compatible array shapes, elementwise operations and broadcasting rules used in the tensor and batch examples.

## Lesson-to-source map

| Lesson | Topic | Source sections and use |
|---|---|---|
| 1 | Scalars, vectors and matrices | Strang §§1.1, 1.3; NumPy array shape and dimensionality |
| 2 | Vector operations, norms and geometry | Strang §§1.2, 4.1–4.2; NumPy norms; projection requires a non-zero direction |
| 3 | Dot products and weighted sums | Strang §1.2; linear-model weighted sums are course applications |
| 4 | Matrices, multiplication and linear transformations | Strang §§1.3, 2.3–2.4, 8.1–8.2 |
| 5 | Tensors and multidimensional operations | NumPy array fundamentals and broadcasting; “tensor order” is explicitly the course convention for number of axes |
| 6 | Linear systems, rank and least squares | Strang §§2.1–2.7, 3.1–3.5, 4.2–4.3; NumPy solve and lstsq |
| 7 | Eigenvalues and eigenvectors | Strang §§6.1, 6.4–6.5; NumPy eigh for real symmetric matrices |
| 8 | Singular value decomposition | Strang §§7.2, 7.4; Eckart and Young (1936) for lower-rank approximation; NumPy svd |
| 9 | PCA and dimensionality reduction | Strang §7.3; Jolliffe and Cadima (2016); NumPy svd |
| 10 | Numerical stability and machine learning applications | Strang §§11.1–11.2; NumPy lstsq, svd and cond |

## Audit notes and limitations

- The Strang section map is checked against the author's 5th-edition table of contents. It is a chapter/section locator; add page numbers when a particular proof, theorem or derivation is used.
- NumPy's reference URLs above use its stable route, which currently identifies the 2.5 documentation family. The CI lock fixes the installed release at 2.5.5; revisit the URLs when the lock or documentation version changes.
- The SVD best-rank approximation statement should be attributed to Strang §7.4 and the original Eckart–Young paper; the norm being minimised must be named. The PCA variance-maximisation statement should be supported by Strang §7.3 and Jolliffe and Cadima (2016).
- A source map is not a substitute for an in-paragraph citation when a lesson states a theorem, numerical guarantee, non-obvious identity or historical claim.
