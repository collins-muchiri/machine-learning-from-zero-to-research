# Module 02 mathematical and computational worked examples

## 1. Vector addition and norm

Let a=[3,4], b=[1,2].

\[
a+b=[4,6]
\]

The Euclidean norm is:

\[
\|a\|_2=\sqrt{3^2+4^2}=5
\]

~~~python
import numpy as np
a = np.array([3., 4.])
b = np.array([1., 2.])
print(a + b)
print(np.linalg.norm(a))
~~~

## 2. Dot product and weighted prediction

Let x=[4,2,5] and w=[0.5,3,1].

\[
w^Tx=0.5(4)+3(2)+1(5)=13
\]

With bias b=-1, the prediction is 12.

~~~python
w = np.array([0.5, 3., 1.])
x = np.array([4., 2., 5.])
prediction = w @ x - 1
~~~

## 3. Matrix multiplication by hand

\[
A=\begin{bmatrix}1&2\\3&4\end{bmatrix},
\quad
B=\begin{bmatrix}2&0\\1&5\end{bmatrix}
\]

\[
AB=\begin{bmatrix}
1(2)+2(1)&1(0)+2(5)\\
3(2)+4(1)&3(0)+4(5)
\end{bmatrix}
=\begin{bmatrix}4&10\\10&20\end{bmatrix}
\]

~~~python
A = np.array([[1, 2], [3, 4]])
B = np.array([[2, 0], [1, 5]])
print(A @ B)
~~~

## 4. Solve a linear system

\[
2x+y=5,\quad x-y=1
\]

Adding the equations gives 3x=6, so x=2 and y=1.

~~~python
A = np.array([[2., 1.], [1., -1.]])
b = np.array([5., 1.])
x = np.linalg.solve(A, b)
print(x)
print("Residual:", A @ x - b)
~~~

## 5. Least squares

Given points (0,1), (1,2), (2,2.8), fit a line y=beta_0+beta_1*x. The design matrix includes a column of ones:

\[
A=\begin{bmatrix}1&0\\1&1\\1&2\end{bmatrix},
\quad y=\begin{bmatrix}1\\2\\2.8\end{bmatrix}
\]

~~~python
x = np.array([0., 1., 2.])
y = np.array([1., 2., 2.8])
A = np.column_stack([np.ones_like(x), x])
beta, residuals, rank, singular_values = np.linalg.lstsq(A, y, rcond=None)
print("Intercept, slope:", beta)
print("Predictions:", A @ beta)
print("Residual sum of squares:", np.sum((y - A @ beta) ** 2))
~~~

The solution minimises the sum of squared residuals, not the absolute residuals.

## 6. Eigenpair verification

For A=diag(3,2), the eigenvalues are 3 and 2, with eigenvectors along the coordinate axes.

~~~python
A = np.diag([3., 2.])
values, vectors = np.linalg.eig(A)
for i, value in enumerate(values):
    vector = vectors[:, i]
    print(np.allclose(A @ vector, value * vector))
~~~

Eigenvectors may appear in either sign and in any order. Compare the defining equation instead of expecting a fixed sign convention.

## 7. SVD reconstruction

For any matrix X, reduced SVD returns U, s and V-transpose. Reconstruct with:

\[
X=U\operatorname{diag}(s)V^T
\]

~~~python
X = np.array([[3., 0.], [0., 2.], [0., 0.]])
U, s, Vt = np.linalg.svd(X, full_matrices=False)
X_hat = U @ np.diag(s) @ Vt
print(np.allclose(X, X_hat))
~~~

## 8. Rank-one approximation

Keep only the largest singular value:

\[
X_1=u_1\sigma_1v_1^T
\]

~~~python
X1 = U[:, :1] @ np.diag(s[:1]) @ Vt[:1, :]
error = np.linalg.norm(X - X1, ord="fro")
print(error)
~~~

The Frobenius norm is the square root of the sum of squared entries. For a truncated SVD, the squared reconstruction error equals the sum of squares of discarded singular values, up to floating-point error.

## 9. PCA from SVD

For centred observations X-centred, compute X-centred=U Sigma V-transpose. The component directions are the columns of V, and the projected scores are X-centred V.

~~~python
X = np.array([[1., 2.], [2., 3.], [3., 4.], [4., 5.]])
mean = X.mean(axis=0)
Xc = X - mean
U, s, Vt = np.linalg.svd(Xc, full_matrices=False)
explained_variance = s**2 / (len(X) - 1)
ratio = explained_variance / explained_variance.sum()
scores = Xc @ Vt.T
print(ratio, ratio.cumsum())
~~~

If the data contain features in different units, standardise before PCA when that is appropriate for the analysis.

## Practice with answers

**1.** Find the dot product of [1,2,3] and [4,0,-1].  
Answer: 4+0-3=1.

**2.** What is the shape of a (7-by-4) matrix multiplied by a (4-by-2) matrix?  
Answer: 7-by-2.

**3.** Solve x+y=4, 2x-y=2.  
Answer: Add equations to obtain 3x=6, so x=2,y=2.

**4.** If singular values are [5,3,1], what fraction of squared singular-value energy is retained by rank 2?  
Answer: (25+9)/(25+9+1)=34/35, approximately 97.14%.

**5.** Why centre data before PCA?  
Answer: PCA should describe variation around the feature means, not let the absolute origin dominate the principal directions.

**6.** Why is a least-squares problem useful when there are more observations than parameters?  
Answer: Real observations may not lie exactly on one model surface; least squares finds parameters that minimise total squared residual error.



## Complete worked walkthroughs

### Walkthrough A: Calculate a dot product and interpret a prediction

Let x = [2, 3] be two feature values and beta = [4, 5] be two model weights.

1. Multiply matching entries: 2 × 4 = 8 and 3 × 5 = 15.
2. Add the products: x dot beta = 8 + 15 = 23.
3. Interpret 23 as the weighted part of a linear prediction. If the model has an intercept of 1, the prediction is 24.

The shapes matter. A vector with two features must be paired with two weights. A mismatch is not merely a coding inconvenience; it means the mathematical operation has not been defined.

**Check:** In NumPy, `np.array([2, 3]) @ np.array([4, 5])` returns the scalar 23.

### Walkthrough B: Fit an exact line with least squares

Consider three observations: (x, y) = (0, 1), (1, 3) and (2, 5). Assume y_hat = beta_0 + beta_1 x.

The line through the first two observations has slope (3 - 1) / (1 - 0) = 2 and intercept 1. It predicts 1, 3 and 5 for the three x values. All residuals are zero, so the residual sum of squares is 0. Least squares therefore returns beta_0 = 1 and beta_1 = 2 for this dataset.

Real datasets rarely lie exactly on a line. Least squares selects the coefficients that minimise the total squared residuals, not a line that must pass through every observation.

**Check:** If the third observed value were 6 instead of 5, its residual under this line would be 1. The optimal least-squares line would need to balance all three residuals.
