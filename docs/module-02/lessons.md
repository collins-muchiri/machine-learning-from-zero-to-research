# Module 02 lessons: Linear Algebra for Machine Learning

> **New to this material?** Start with the [Beginner learning guide](../beginner-learning-guide.md) for help with mathematical notation, formulas, technical vocabulary and code examples.

Linear algebra provides a compact way to represent data and computations. Each lesson links mathematical notation, geometric meaning and NumPy implementation.

---


## Visual roadmap

Use this map to see how the module's ideas connect. Read the explanation, trace the example, run the linked practical, attempt the questions, and record one limitation before moving on.

~~~mermaid
flowchart TD
 A[Represent observations as matrix X] --> B[Inspect shape and units]
 B --> C[Center or scale when justified]
 C --> D[Study directions and covariance]
 D --> E[Use eigenvectors or SVD]
 E --> F[Project into lower dimensions]
~~~

![Synthetic elongated point cloud with the first principal component aligned to its direction of greatest variance.](../assets/learning/module-02-pca-directions.svg)

*PCA rotates the coordinate system toward directions that explain variance. A component is a mathematical direction, not automatically a causal factor.*

**Follow-up materials:** [Worked examples](worked-examples.md) | [Exercises and solutions](exercises-solutions.md) | [Case study](case-study.md) | [Assessment](assessment.md) | [Project brief](project.md)  
**Practical notebooks:** [Notebook 1](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/04_linear_algebra_basics.ipynb) | [Notebook 2](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/05_linear_systems_eigen_svd.ipynb) | [Notebook 3](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/06_regression_and_pca_project.ipynb)


## Lesson 1. Scalars, vectors and matrices

**Source basis:** [Strang (2016)](references.md#strang-linear-algebra); [NumPy linear algebra reference](references.md#numpy-linalg).


**Learning objectives:** Define scalars, vectors and matrices; identify dimensions and shapes; represent a small dataset with NumPy.

### Scalars

A scalar is a single number. It has magnitude but no array axis. In machine learning, a scalar can represent a learning rate, bias, loss value, feature measurement or model parameter.

\[
\alpha = 0.01
\]

### Vectors

A vector is an ordered collection of numbers. A vector can represent one observation, a direction, model weights or an embedding. In NumPy, a one-dimensional array has shape (n,).

\[
\mathbf{x}=\begin{bmatrix}2\\5\\3\end{bmatrix}
\]

Mathematically, vectors are often written as columns. NumPy's one-dimensional arrays are not explicitly row or column vectors. Use reshape(-1, 1) for a column-shaped array and reshape(1, -1) for a row-shaped array when matrix operations require an explicit orientation.

### Matrices

A matrix is a rectangular arrangement of numbers with rows and columns. A dataset commonly uses rows for observations and columns for features.

\[
X=\begin{bmatrix}
2&5\\
4&1\\
3&7
\end{bmatrix}
\]

This matrix has 3 rows and 2 columns, so its NumPy shape is (3, 2). It could represent three service points measured on two variables.

### NumPy implementation

~~~python
import numpy as np

learning_rate = 0.01
observation = np.array([2.0, 5.0, 3.0])
dataset = np.array([[2.0, 5.0], [4.0, 1.0], [3.0, 7.0]])

print(type(learning_rate))
print(observation.shape)  # (3,)
print(dataset.shape)      # (3, 2)
~~~

Use ndim, shape, size and dtype to inspect an array. The shape is not merely cosmetic: it determines whether an operation is mathematically defined.

### Machine learning connection

A feature matrix is often denoted by X, a target vector by y, and model weights by w. A linear prediction can be written as Xw, with dimensions chosen so each observation receives one prediction.

### Worked example

A dataset with 3 observations and 2 measurements can be written as this table:

| Observation (row) | Feature 1 | Feature 2 |
|---:|---:|---:|
| 1 | 10 | 2 |
| 2 | 12 | 3 |
| 3 | 15 | 4 |

The same information can be stored as a matrix X with shape (3, 2). The first number in the shape is the number of rows (3 observations); the second is the number of columns (2 features). A single measurement such as 12 is a scalar; the first column [10, 12, 15] is a vector; the full table is a matrix.

Shape tells you what an operation can accept. It is not the same thing as the number of values in the array.

**Activity:** Create a matrix with four observations and three features. State what each row represents and verify the shape.

**Common pitfall:** Do not confuse the number of elements with the number of axes. A 3-by-2 matrix has six elements but two dimensions.

**Knowledge check:** What is the shape of a matrix with 120 observations and 8 features? What shape represents a single target per observation?

---

## Lesson 2. Vector operations, norms and geometry

**Source basis:** [Strang (2016)](references.md#strang-linear-algebra); [NumPy linear algebra reference](references.md#numpy-linalg).


**Learning objectives:** Add vectors, multiply by scalars, calculate norms and distances, and interpret a projection.

### Addition and scalar multiplication

Vectors of the same shape can be added component by component:

\[
\begin{bmatrix}1\\2\end{bmatrix}+
\begin{bmatrix}3\\4\end{bmatrix}
=
\begin{bmatrix}4\\6\end{bmatrix}
\]

Multiplication by a scalar changes the magnitude and may reverse direction if the scalar is negative:

\[
2\begin{bmatrix}1\\2\end{bmatrix}
=\begin{bmatrix}2\\4\end{bmatrix}
\]

~~~python
a = np.array([1.0, 2.0])
b = np.array([3.0, 4.0])
print(a + b)
print(2 * a)
~~~

### Norms

A norm measures vector magnitude. The Euclidean or L2 norm is:

\[
\|\mathbf{x}\|_2=\sqrt{\sum_i x_i^2}
\]

For x=[3,4], the L2 norm is 5. The L1 norm is the sum of absolute values, which is 7.

~~~python
x = np.array([3.0, 4.0])
print(np.linalg.norm(x))        # 5.0
print(np.linalg.norm(x, ord=1)) # 7.0
~~~

Norms appear in distance calculations, regularisation and optimisation objectives. L1 and L2 regularisation encourage different parameter structures.

### Distance

The Euclidean distance between points a and b is the norm of a-b. It is used in nearest-neighbour methods and clustering, although feature scaling matters because large-unit features can dominate distance.

### Projection

The projection of vector a onto a non-zero vector b is:

\[
\operatorname{proj}_b(a)=\frac{a^Tb}{b^Tb}b
\]

It gives the component of a in the direction of b. Projections are central to least squares and PCA geometry.

~~~python
a = np.array([3.0, 2.0])
b = np.array([1.0, 0.0])
projection = (a @ b) / (b @ b) * b
print(projection)  # [3. 0.]
~~~

### Worked example

Take vectors (a=[3,4]) and (b=[0,0]). Their sum is [3,4]. The Euclidean length of (a) is (sqrt{3^2+4^2}=5). The distance from (a) to (b) is also 5 because the difference vector is [3,4].

A norm measures the size of one vector. A distance measures the separation between two vectors. They use related calculations, but answer different questions.

**Activity:** Calculate the distance between two points, then repeat after scaling one feature by 100. Explain why preprocessing may matter.

**Common pitfall:** A zero vector has no direction, so projection onto it is undefined. Check the denominator before implementing the formula.

**Knowledge check:** How do L1 and L2 norms differ? Why can a feature measured in thousands dominate one measured in fractions?

---

## Lesson 3. Dot products and weighted sums

**Source basis:** [Strang (2016)](references.md#strang-linear-algebra); [NumPy linear algebra reference](references.md#numpy-linalg).


**Learning objectives:** Calculate a dot product, interpret it geometrically and connect it to a linear model.

For equal-length vectors:

\[
a^Tb=\sum_{i=1}^{n}a_i b_i
\]

For a=[2,3] and b=[4,5]:

\[
a^Tb=2(4)+3(5)=23
\]

The dot product is related to the angle between two non-zero vectors:

\[
a^Tb=\|a\|_2\|b\|_2\cos(\theta)
\]

When vectors point in similar directions, the dot product is positive; when perpendicular, it is zero; when directions oppose, it is negative.

~~~python
a = np.array([2.0, 3.0])
b = np.array([4.0, 5.0])
dot = np.dot(a, b)
same = a @ b
cosine = dot / (np.linalg.norm(a) * np.linalg.norm(b))
print(dot, same, cosine)
~~~

### Linear prediction

A simple model computes a weighted sum of features:

\[
\hat y=w^Tx+b
\]

For weights w=[2,0.5], features x=[10,4], and intercept b=3:

\[
\hat y=2(10)+0.5(4)+3=25
\]

For many observations stored in rows, X @ w + b calculates all predictions in one operation.

**Machine learning connection:** dot products are used in linear regression, logistic regression, neural network layers, attention scores and similarity calculations.

### Worked example

Suppose a model uses two features: number of training days and distance in kilometres. The values are (x=[5,4]), with weights (w=[2,3]). The weighted sum is (x^Tw=5(2)+4(3)=22). If the model has an intercept of 1, its prediction is 23.

The dot product multiplies matching entries and adds the products. It is the basic operation behind a linear prediction.

**Activity:** Create three features and three weights. Calculate the prediction manually and verify it with the at operator.

**Common pitfall:** Dot products require compatible vector lengths. NumPy raises a shape error when dimensions do not align.

**Knowledge check:** What does a zero dot product imply for two non-zero vectors in Euclidean geometry? What does a model bias term do?

---

## Lesson 4. Matrices, multiplication and linear transformations

**Source basis:** [Strang (2016)](references.md#strang-linear-algebra); [NumPy linear algebra reference](references.md#numpy-linalg).


**Learning objectives:** Perform matrix addition, transpose and multiplication; track shapes; interpret matrix multiplication as a transformation.

A matrix can represent a linear transformation that maps an input vector to an output vector.

\[
y=Ax
\]

For a matrix A with shape (m,n) and a vector x of length n, the result has length m.

### Matrix multiplication

If A has shape m-by-n and B has shape n-by-p, then AB is defined and has shape m-by-p. The inner dimensions must match.

\[
(2\times3)(3\times2)=(2\times2)
\]

Each output entry is a dot product between a row of the first matrix and a column of the second.

~~~python
A = np.array([[1, 2, 3], [4, 5, 6]])
B = np.array([[1, 0], [0, 1], [1, 1]])
C = A @ B
print(C)
print(C.shape)  # (2, 2)
~~~

Matrix multiplication is not generally commutative: AB is not necessarily BA. In NumPy, A * B is element-wise multiplication, while A @ B is matrix multiplication.

### Transpose

The transpose swaps rows and columns:

\[
A^T_{ij}=A_{ji}
\]

~~~python
print(A.T)
~~~

Transposes appear in covariance calculations, least squares and gradients.

### Composition of transformations

Applying B and then A gives A(Bx)=(AB)x. The order matters because transformations generally do not commute.

**Machine learning connection:** A dense neural network layer uses an affine transformation such as XW+b. Linear regression uses matrix multiplication to calculate predictions for many rows at once.

### Worked example

Consider the matrix and vector:

$$
A=\begin{bmatrix}1&0\\0&2\end{bmatrix},
\qquad
x=\begin{bmatrix}3\\4\end{bmatrix}.
$$

Multiplying gives:

$$
Ax=\begin{bmatrix}3\\8\end{bmatrix}.
$$

The first coordinate remains 3; the second doubles from 4 to 8. The matrix represents a transformation that maps one vector to another. The shape check is a 2-by-2 matrix times a 2-by-1 column vector, giving a 2-by-1 output.

**Activity:** Multiply a 2-by-3 matrix by a 3-by-2 matrix by hand. Verify with NumPy and explain why the reverse product may have a different shape.

**Common pitfall:** Always inspect shapes before multiplying. Do not use the element-wise multiplication operator when you intend matrix multiplication.

**Knowledge check:** What shape results from multiplying a (50, 4) matrix by a (4, 3) matrix?

---

## Lesson 5. Tensors and multidimensional operations

**Source basis:** [NumPy linear algebra reference](references.md#numpy-linalg).


**Learning objectives:** Explain tensors as multidimensional arrays, distinguish tensor order from matrix rank, and perform basic tensor operations in NumPy.

A tensor is a generalised array with one or more axes. In this course, tensor order means the number of axes: a scalar has order 0, a vector order 1, a matrix order 2, and a three-dimensional array order 3. This should not be confused with matrix rank, which is the dimension of a matrix's column space.

Examples include:

- A batch of grayscale images: (batch, height, width).
- A batch of RGB images: (batch, height, width, channels).
- A sequence batch: (batch, time_steps, features).

~~~python
images = np.zeros((32, 28, 28, 3))
print(images.ndim)   # 4 axes
print(images.shape)
~~~

### Reshape and transpose

Reshape changes the shape without changing the sequence of elements, where compatible. Transpose permutes axes.

~~~python
values = np.arange(24)
cube = values.reshape(2, 3, 4)
reordered = cube.transpose(0, 2, 1)
print(cube.shape)       # (2, 3, 4)
print(reordered.shape)  # (2, 4, 3)
~~~

### Reductions and broadcasting

sum, mean, max and similar operations reduce selected axes. Broadcasting allows arrays with compatible shapes to be combined without explicitly copying values.

~~~python
batch = np.ones((5, 3, 2))
feature_mean = batch.mean(axis=0)
centred = batch - feature_mean
~~~

### Tensor contraction

np.tensordot and np.einsum express sums over selected axes. For example, the dot product of two vectors can be written with np.einsum("i,i->", a, b). Einstein notation is concise but requires careful axis reasoning.

**Machine learning connection:** image batches, sequence models, embeddings and neural network activations are represented as tensors. Understanding axis order prevents silent mistakes in preprocessing and model inputs.

### Worked example

A batch of 10 grayscale images, each 28 pixels high and 28 pixels wide, can be stored with shape (10, 28, 28). The first axis selects the image; the second selects a row of pixels; the third selects a column of pixels.

A single image has shape (28, 28), while the batch has three axes. In this module, tensor order means the number of axes. Matrix rank is a different idea: it measures the number of linearly independent rows or columns.

**Activity:** Create a batch of 10 RGB images of size 16-by-16. Calculate the mean across the batch axis and explain the output shape.

**Common pitfall:** Reshaping does not reorder semantic axes. Keep a written convention for batch, time, height, width and channel positions.

**Knowledge check:** What is the difference between tensor order and matrix rank? What does mean(axis=0) remove?

---

## Lesson 6. Linear systems, rank and least squares

**Source basis:** [Strang (2016)](references.md#strang-linear-algebra); [NumPy linear algebra reference](references.md#numpy-linalg).


**Learning objectives:** Represent equations as a matrix system, identify solution cases, understand rank and compute least-squares solutions.

A system of linear equations can be written:

\[
Ax=b
\]

For example:

\[
\begin{aligned}
2x+y&=5\\
x-y&=1
\end{aligned}
\]

The coefficient matrix, unknown vector and right-hand side are:

\[
A=\begin{bmatrix}2&1\\1&-1\end{bmatrix},
\quad x=\begin{bmatrix}x\\y\end{bmatrix},
\quad b=\begin{bmatrix}5\\1\end{bmatrix}
\]

~~~python
A = np.array([[2.0, 1.0], [1.0, -1.0]])
b = np.array([5.0, 1.0])
solution = np.linalg.solve(A, b)
print(solution)  # [2. 1.]
print(A @ solution)
~~~

### Rank and solution structure

The rank is the number of linearly independent rows or columns. It reveals how much independent information a matrix contains. For a square system, a full-rank coefficient matrix has a unique solution. A singular matrix may have no solution or infinitely many solutions depending on consistency.

Rank also matters when features are linearly dependent. Redundant columns can make regression coefficients non-identifiable.

### Overdetermined systems and least squares

When there are more equations than unknowns, an exact solution may not exist. Least squares chooses x to minimise the squared residual:

\[
\hat{x}=\arg\min_x\|Ax-b\|_2^2
\]

The normal equations are:

\[
A^TA\hat{x}=A^Tb
\]

They provide a useful derivation, but explicitly forming and solving normal equations is often less numerically stable than using a least-squares solver.

~~~python
A = np.array([[1., 0.], [1., 1.], [1., 2.]])
b = np.array([1., 2.2, 2.9])
solution, residuals, rank, singular_values = np.linalg.lstsq(A, b, rcond=None)
print(solution, residuals, rank)
~~~

np.linalg.solve is for square systems with a unique solution. np.linalg.lstsq supports overdetermined or rank-deficient least-squares problems.

### Machine learning connection

Linear regression estimates weights by minimising residual error. Feature collinearity, rank deficiency and poor conditioning affect the stability and interpretation of coefficients.

### Worked example

Solve the pair (2x+y=5) and (x-y=1). Add the equations: (3x=6), so (x=2). Substitute into (x-y=1): (2-y=1), so (y=1). Check the first equation: (2(2)+1=5).

The solution is the point where both equations are true. Writing the same system as (Ax=b) organises the coefficients and unknowns so that linear algebra methods can solve larger systems.

**Activity:** Solve the two-equation system by hand and with np.linalg.solve. Then add a third inconsistent equation and calculate a least-squares solution.

**Common pitfall:** Do not use matrix inversion as the default way to solve a system. Prefer solve or lstsq according to the mathematical problem.

**Knowledge check:** What does full column rank tell you about a least-squares design matrix? Why can a least-squares solution exist when no exact solution exists?

---

## Lesson 7. Eigenvalues and eigenvectors

**Source basis:** [Strang (2016)](references.md#strang-linear-algebra); [NumPy linear algebra reference](references.md#numpy-linalg).


**Learning objectives:** Define eigenpairs, calculate them for simple matrices and connect symmetric covariance matrices to principal directions.

For a square matrix A, an eigenvector v not equal to zero and eigenvalue lambda satisfy:

\[
Av=\lambda v
\]

The transformation changes the vector's magnitude (and possibly direction sign) but does not change its span. Eigenvectors reveal special directions of a linear transformation.

### A simple example

Let:

\[
A=\begin{bmatrix}3&0\\0&2\end{bmatrix}
\]

The coordinate directions are eigenvectors. The first direction is scaled by 3 and the second by 2.

~~~python
A = np.array([[3.0, 0.0], [0.0, 2.0]])
eigenvalues, eigenvectors = np.linalg.eig(A)
print(eigenvalues)
print(eigenvectors)
~~~

Each eigenvector is stored as a column. Verify the result by checking A @ v against lambda * v.

### Symmetric matrices

Covariance matrices are symmetric and positive semidefinite. For real symmetric matrices, use np.linalg.eigh, which is designed for Hermitian or symmetric matrices and returns real eigenvalues and orthonormal eigenvectors.

~~~python
cov = np.array([[4.0, 1.5], [1.5, 2.0]])
values, vectors = np.linalg.eigh(cov)
order = np.argsort(values)[::-1]
values = values[order]
vectors = vectors[:, order]
~~~

The largest eigenvalue corresponds to the direction of greatest variance for a covariance matrix. Its eigenvector gives the corresponding principal direction.

Eigenvectors are not unique in sign: v and -v represent the same direction. If eigenvalues are repeated, an eigenspace may have many valid orthonormal bases.

**Machine learning connection:** eigen-decomposition helps explain PCA, covariance structure, spectral methods and stability analysis.

### Worked example

Let:

$$
A=\begin{bmatrix}2&0\\0&3\end{bmatrix},
\qquad
v=\begin{bmatrix}1\\0\end{bmatrix}.
$$

Multiplication gives:

$$
Av=\begin{bmatrix}2\\0\end{bmatrix}=2v.
$$

The direction of v has not changed; its length has doubled. Therefore, v is an eigenvector and 2 is its eigenvalue.

An eigenvector is a non-zero direction that a square matrix transforms by stretching, shrinking or reversing, without turning it into a different direction.

**Activity:** Calculate eigenpairs for a diagonal matrix and a symmetric 2-by-2 matrix. Verify the defining equation numerically.

**Common pitfall:** Eigenvectors are defined for square matrices. General non-symmetric matrices can have complex eigenvalues and non-orthogonal eigenvectors.

**Knowledge check:** Why is eigh appropriate for a covariance matrix? Why should an eigenvector be compared up to sign?

---

## Lesson 8. Singular value decomposition

**Source basis:** [Strang (2016)](references.md#strang-linear-algebra); [NumPy linear algebra reference](references.md#numpy-linalg).


**Learning objectives:** State the SVD, interpret its factors and create a low-rank approximation.

Every real matrix X can be decomposed as:

\[
X=U\Sigma V^T
\]

For a matrix of shape m-by-n, the reduced SVD uses k=min(m,n): U has shape m-by-k, Sigma contains k non-negative singular values, and V-transpose has shape k-by-n.

The columns of U describe orthogonal directions in the observation space, the rows of V-transpose describe orthogonal directions in feature space, and singular values indicate the strength of each component.

~~~python
X = np.array([[3.0, 0.0], [0.0, 2.0], [0.0, 0.0]])
U, singular_values, Vt = np.linalg.svd(X, full_matrices=False)
reconstructed = U @ np.diag(singular_values) @ Vt
print(np.allclose(X, reconstructed))
~~~

### Low-rank approximation

Keep only the largest r singular values and corresponding singular vectors:

\[
X_r=U_r\Sigma_rV_r^T
\]

This produces the best rank-r approximation under the Frobenius norm among rank-r matrices. The discarded singular values quantify lost structure.

~~~python
rank_k = 1
approximation = U[:, :rank_k] @ np.diag(singular_values[:rank_k]) @ Vt[:rank_k, :]
error = np.linalg.norm(X - approximation, ord="fro")
~~~

SVD is widely used in compression, denoising, latent semantic analysis and low-rank structure discovery.

### Relationship to PCA

For a centred data matrix X-centred, SVD produces principal directions in the rows of V-transpose. The eigenvectors of X-centred-transpose multiplied by X-centred are the right singular vectors; the eigenvalues are singular values squared. If sample covariance uses division by n-1, its eigenvalues are sigma_i squared divided by n-1.

### Worked example

Consider:

$$
X=\begin{bmatrix}3&0\\0&1\end{bmatrix}.
$$

Its two singular values are 3 and 1. A rank-one approximation keeps the component associated with the largest singular value and removes the smaller one:

$$
X_1=\begin{bmatrix}3&0\\0&0\end{bmatrix}.
$$

This retains the dominant structure but loses the second direction. SVD tells us which directions carry more magnitude, making it useful for compression and low-rank approximation.

**Activity:** Reconstruct a matrix using all singular values, then retain only the largest two. Calculate the Frobenius reconstruction error.

**Common pitfall:** SVD singular values are sorted from largest to smallest by standard NumPy routines. Always check shapes when slicing factors.

**Knowledge check:** Which factor contains feature-space directions? How does truncating the SVD reduce storage or noise?

---

## Lesson 9. PCA and dimensionality reduction

**Source basis:** [Strang (2016)](references.md#strang-linear-algebra); [Jolliffe and Cadima (2016)](references.md#jolliffe-cadima-2016); [NumPy linear algebra reference](references.md#numpy-linalg).


**Learning objectives:** Explain PCA as a variance-maximising linear projection; calculate principal components with SVD; interpret explained variance and reconstruction error.

PCA creates new orthogonal coordinates called principal components. The first component captures the greatest possible variance among unit directions. Each subsequent component captures the greatest remaining variance subject to orthogonality to earlier components.

### Procedure

1. Arrange the data as rows = observations and columns = features.
2. Centre each feature by subtracting its mean.
3. Decide whether to standardise features. Standardisation is important when units or scales differ and the goal is to give features comparable influence.
4. Compute SVD of the centred or standardised matrix.
5. Select the leading right singular vectors as principal directions.
6. Project observations into the reduced coordinate system.
7. Assess explained variance and reconstruction error.

For centred data X-centred=U Sigma V-transpose, the principal directions are columns of V, and the scores are X-centred V=U Sigma.

\[
\text{Explained variance ratio}_i
=\frac{\sigma_i^2}{\sum_j\sigma_j^2}
\]

~~~python
X = np.array([[2., 1.], [3., 2.], [4., 3.], [5., 4.]])
mean = X.mean(axis=0)
Xc = X - mean
U, s, Vt = np.linalg.svd(Xc, full_matrices=False)
scores = Xc @ Vt[:1].T
~~~

The cumulative explained variance helps choose a dimension, but no universal threshold guarantees that the retained components preserve task-relevant information. PCA is unsupervised: it does not use target labels and may discard low-variance information useful for prediction.

**Machine learning connection:** PCA supports feature compression, visualisation, denoising and preprocessing. It is not a substitute for feature selection informed by the prediction task.

### Worked example

Imagine points measured by height and arm span. People with larger height may also tend to have larger arm span, so the two columns vary together. PCA first centres the measurements, then finds new perpendicular directions that capture as much variation as possible. The first component follows the strongest shared pattern.

PCA changes the coordinate system; it does not establish that height causes arm span. The component is a statistical direction, not a causal explanation.

**Activity:** Apply PCA to correlated features. Plot cumulative explained variance and compare reconstruction error for one, two and three components.

**Common pitfall:** Centre data before ordinary PCA. Decide deliberately whether to standardise; the decision changes which features dominate the components.

**Knowledge check:** Why does PCA centre data? What information might PCA discard even when explained variance is high?

---

## Lesson 10. Numerical stability and machine learning applications

**Source basis:** [Strang (2016)](references.md#strang-linear-algebra); [NumPy linear algebra reference](references.md#numpy-linalg).


**Learning objectives:** Explain conditioning, floating-point limitations and residual checks; choose suitable NumPy linear algebra routines.

Mathematical formulas are exact in ideal arithmetic. Computers use finite-precision floating-point representations. As a result, operations may accumulate rounding error, and some problems are highly sensitive to small input perturbations.

### Conditioning

A matrix's condition number describes sensitivity of the solution to perturbations. A large condition number signals an ill-conditioned problem. Nearly collinear features can make regression coefficients unstable even when predictions appear reasonable.

~~~python
A = np.array([[1.0, 1.0], [1.0, 1.000001]])
print(np.linalg.cond(A))
~~~

### Practical guidance

- Use np.linalg.solve for a suitable square full-rank system.
- Use np.linalg.lstsq for least-squares fitting.
- Use np.linalg.eigh for real symmetric matrices.
- Use np.linalg.svd for general-purpose matrix decomposition.
- Avoid explicitly calculating a matrix inverse when solving a system.
- Inspect residuals, matrix rank, singular values and condition numbers.
- Scale features when units differ substantially, while documenting the transformation.
- Use tolerances with floating-point comparisons rather than exact equality.

### ML connections in one view

| Linear algebra concept | Machine learning use |
|---|---|
| Vector | Observation, embedding or parameter set |
| Dot product | Weighted prediction and similarity |
| Matrix multiplication | Batch predictions and neural network layers |
| Tensor operations | Images, sequences and batched activations |
| Linear system | Solving model equations |
| Least squares | Linear regression |
| Eigenvectors | Principal directions and spectral methods |
| SVD | PCA, compression and low-rank approximations |

### Worked example

Suppose two columns of a design matrix are almost duplicates. Small changes in the data can then cause large changes in the fitted coefficients, even if predictions change only slightly. This is poor conditioning.

A stable approach is to inspect the singular values and use a least-squares solver such as `numpy.linalg.lstsq`, rather than explicitly calculating a matrix inverse. Scaling features can also help when units differ greatly.

**Activity:** Create a design matrix with two nearly identical feature columns. Compare its condition number with a version where one redundant column is removed. Discuss coefficient stability.

**Common pitfall:** A low residual does not guarantee a well-conditioned or interpretable model. Consider rank, scaling, sampling and model assumptions as well.

**Knowledge check:** Why is lstsq generally preferable to explicitly computing the inverse of A-transpose-A and multiplying it by A-transpose-b? What does a very large condition number suggest?

**References:** See the [module bibliography and lesson-to-source map](references.md) for verified publication details and topic-specific source links.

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
