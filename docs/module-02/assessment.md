# Module 02 assessment, answers and marking rubric

## Part A: Multiple-choice quiz

**1. A NumPy array with shape (100, 4) most naturally represents:**

A. 4 observations and 100 features  
B. 100 observations and 4 features  
C. 400 axes  
D. A vector of 100 values

**2. What is the L2 norm of [3, 4]?**

A. 7  
B. 12  
C. 5  
D. 25

**3. The dot product of two non-zero perpendicular vectors is:**

A. 1  
B. 0  
C. Their product of lengths  
D. Undefined

**4. Which operator performs matrix multiplication in NumPy?**

A. *  
B. @  
C. +  
D. //

**5. What is the shape of (12, 5) @ (5, 3)?**

A. (5, 5)  
B. (12, 3)  
C. (12, 5)  
D. (3, 12)

**6. Which function is suitable for solving a square full-rank linear system?**

A. np.linalg.solve  
B. np.linalg.norm  
C. np.mean  
D. np.reshape

**7. Least squares minimises:**

A. The largest coefficient  
B. The squared residual norm  
C. The determinant  
D. The number of observations

**8. For a real symmetric covariance matrix, which function is designed for eigen-decomposition?**

A. np.linalg.eigh  
B. np.linalg.inv  
C. np.linalg.det  
D. np.linalg.solve

**9. Which SVD factor contains feature-space directions as rows?**

A. U  
B. Singular values  
C. Vt  
D. Residual vector

**10. PCA is usually applied after:**

A. Sorting rows alphabetically  
B. Centring features, and optionally standardising them  
C. Replacing every value with zero  
D. Using the target column as the only feature

**11. What does a large condition number generally indicate?**

A. A well-conditioned system  
B. Sensitivity to small perturbations  
C. A guaranteed exact solution  
D. A matrix with no rows

**12. Do high-variance PCA components necessarily preserve the most target-predictive information?**

A. Yes, always  
B. No, PCA is unsupervised  
C. Only when the target is an integer  
D. Only for square matrices

## Part B: Short response

**13.** Explain the distinction between tensor order and matrix rank.

**14.** Derive the dot product of [2, -1, 3] and [4, 5, 2].

**15.** Explain why matrix multiplication is not generally commutative.

**16.** Compare an exact solution to Ax=b with a least-squares solution.

**17.** Explain why explicit matrix inversion is not recommended as the default regression solver.

**18.** Describe how singular values relate to PCA explained variance for centred data.

## Part C: Applied assessment

Using a synthetic feature matrix with at least 200 observations and four numeric features:

1. Implement a least-squares linear regression using NumPy.
2. Report coefficients, intercept, rank and residual metrics.
3. Compute an SVD-based PCA representation.
4. Report individual and cumulative explained variance.
5. Reconstruct data using at least two retained dimensions and report reconstruction error.
6. Explain centring and the decision to standardise.
7. Discuss conditioning, limitations and whether PCA improves the prediction task.

## Part A answer key

| Question | Answer | Explanation |
|---:|---|---|
| 1 | B | Rows are observations and columns are features |
| 2 | C | sqrt(3 squared + 4 squared)=5 |
| 3 | B | The angle is 90 degrees, so cosine is zero |
| 4 | B | @ performs matrix multiplication |
| 5 | B | Inner dimensions match and outer dimensions remain |
| 6 | A | solve solves a suitable square system |
| 7 | B | Least squares minimises squared residual error |
| 8 | A | eigh is designed for symmetric/Hermitian matrices |
| 9 | C | Rows of Vt are right singular directions |
| 10 | B | Ordinary PCA uses centred variables |
| 11 | B | A large condition number signals sensitivity |
| 12 | B | PCA preserves variance, not necessarily target relevance |

## Part B indicative answers

**13.** Tensor order is the number of array axes. Matrix rank is the dimension of the column space or the number of independent columns.

**14.** 2(4)+(-1)(5)+3(2)=8-5+6=9.

**15.** Matrix multiplication represents composition of transformations. Applying A then B can differ from applying B then A, and products may have different shapes or one order may be undefined.

**16.** An exact solution satisfies all equations. A least-squares solution minimises the total squared residual when the equations cannot all be satisfied exactly.

**17.** Inversion may amplify numerical error and adds unnecessary computation. Use solve or lstsq for the problem structure.

**18.** For centred X with singular values sigma_i, covariance eigenvalues are sigma_i squared divided by n-1. Explained variance ratios are proportional to sigma_i squared.

## Marking rubric: 100 points

| Criterion | Points | Strong evidence |
|---|---:|---|
| Mathematical concepts and notation | 15 | Correct definitions, derivations and geometric interpretations |
| Shape reasoning and NumPy operations | 15 | Correct dimensions and implementations |
| Linear systems and regression | 20 | Appropriate solver, coefficients, residuals and rank reasoning |
| Eigenvalues, SVD and PCA | 20 | Correct decomposition, projection and explained variance |
| Numerical reasoning | 10 | Discusses scaling, conditioning and floating-point limitations |
| Visualisation and interpretation | 10 | Clear charts and accurate conclusions |
| Reproducibility and communication | 10 | Notebook runs, assumptions and methods documented |

**Performance bands:** 85–100 excellent and defensible; 70–84 competent with minor gaps; 50–69 partial understanding requiring revision; below 50 requires targeted remediation.

## Teacher feedback prompts

- Does the learner explain why each operation is dimensionally valid?
- Are they using a solver appropriate to the structure of the problem?
- Can they distinguish eigenvalues from singular values?
- Have they explained how PCA directions are selected?
- Do they interpret explained variance without claiming causality or guaranteed predictive value?
