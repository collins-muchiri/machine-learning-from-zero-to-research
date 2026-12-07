# Module 02 exercises and worked solutions

Try the exercises before opening the solution sections. Verify calculations with NumPy, but show the mathematical reasoning in written answers.

## Exercise set A: Shapes and vectors

**1.** A dataset has 250 observations and 6 features. Give the shape of its feature matrix and the shape of a target vector with one value per observation.

**2.** Let a=[2,-1,2]. Calculate its L1 and L2 norms.

**3.** Let a=[1,2], b=[2,1]. Calculate their dot product and cosine similarity.

**4.** Explain why Euclidean distances can be misleading when one feature is measured in kilometres and another in millimetres.

### Solutions A

1. Feature matrix (250, 6); target vector (250,) or explicit column (250, 1).
2. L1 = |2|+|-1|+|2|=5. L2 = sqrt(4+1+4)=3.
3. Dot product = 1(2)+2(1)=4. Norms are both sqrt(5), so cosine similarity = 4/5 = 0.8.
4. The larger numeric scale can dominate the distance. Transform or standardise features where justified and document the scaling.

## Exercise set B: Products and systems

**5.** Multiply:

\[
\begin{bmatrix}1&2\\0&3\end{bmatrix}
\begin{bmatrix}2&1\\4&0\end{bmatrix}
\]

**6.** Determine whether a (12, 5) matrix can be multiplied by a (5, 3) matrix. State the result shape.

**7.** Solve 3x+2y=12, x-y=1.

**8.** Explain why NumPy least-squares is appropriate for an overdetermined regression design matrix.

### Solutions B

5. Result is [[10,1],[12,0]].
6. Yes. Inner dimensions both equal 5; result shape (12, 3).
7. From x=y+1: 3(y+1)+2y=12, so 5y=9, y=1.8, x=2.8.
8. It finds the vector that minimises the squared residual norm even when no exact solution exists. It also provides rank and singular-value information.

## Exercise set C: Decompositions

**9.** For A=diag(4,2), state its eigenvalues and one corresponding eigenvector for each.

**10.** If a centred data matrix has singular values [10, 5, 1], calculate the explained variance ratios using squared singular values.

**11.** State the dimensions of reduced SVD factors for a matrix with shape (8, 3).

**12.** Why can two PCA implementations return components with opposite signs but represent the same solution?

### Solutions C

9. Eigenvalues are 4 and 2. Corresponding eigenvectors can be [1,0] and [0,1].
10. Squared values are [100,25,1], total 126. Ratios are approximately [79.37%, 19.84%, 0.79%].
11. With k=min(8,3)=3: U (8,3), s (3,), Vt (3,3).
12. A singular vector and its negative describe the same one-dimensional subspace. Sign is not uniquely determined.

## Exercise set D: Applied reasoning

**13.** A regression design matrix has two identical feature columns. What problem can this create?

**14.** Explain the difference between data centring and standardisation.

**15.** A rank-2 approximation reconstructs a dataset well under Frobenius error. Does that prove the two components preserve all information useful for predicting a target?

### Solutions D

13. The columns are linearly dependent. The design matrix is rank-deficient, so multiple coefficient combinations can yield the same fitted values. Coefficients may not be uniquely identifiable.
14. Centring subtracts each feature mean. Standardisation usually also divides by a scale estimate such as standard deviation. PCA is commonly performed on centred data; whether to standardise depends on units and analytical goals.
15. No. PCA is unsupervised and preserves directions of high variance, not necessarily directions most predictive of a target. Evaluate downstream performance if prediction is the goal.

## Challenge: manual PCA reasoning

A two-feature dataset has covariance matrix:

\[
C=\begin{bmatrix}4&0\\0&1\end{bmatrix}
\]

1. Identify the eigenvalues.
2. Identify the principal directions.
3. Calculate the fraction of total variance explained by the first component.
4. Explain what a one-component projection would discard.

**Solution:** Eigenvalues are 4 and 1; principal directions are the coordinate axes; the first component explains 4/(4+1)=80% of variance; the one-component projection discards the second-axis variance, which accounts for 20%.
