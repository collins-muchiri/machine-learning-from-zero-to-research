"""Small NumPy implementations used in the Module 02 lessons and project."""

from __future__ import annotations

from typing import Any

import numpy as np
from numpy.typing import ArrayLike, NDArray


def _numeric_array(values: ArrayLike, name: str) -> NDArray[np.float64]:
    """Convert input to a finite float array with a clear validation error."""
    try:
        array = np.asarray(values, dtype=float)
    except (TypeError, ValueError) as error:
        raise ValueError(f"{name} must contain numeric values") from error
    if not np.isfinite(array).all():
        raise ValueError(f"{name} must contain only finite values")
    return array


def vector_dot(left: ArrayLike, right: ArrayLike) -> float:
    """Return the dot product of two one-dimensional vectors of equal length."""
    a = _numeric_array(left, "left")
    b = _numeric_array(right, "right")
    if a.ndim != 1 or b.ndim != 1:
        raise ValueError("Both inputs must be one-dimensional vectors")
    if a.shape != b.shape:
        raise ValueError("Vectors must have the same shape")
    return float(np.dot(a, b))


def matrix_product(left: ArrayLike, right: ArrayLike) -> NDArray[np.float64]:
    """Multiply two 2D matrices after validating compatible inner dimensions."""
    a = _numeric_array(left, "left")
    b = _numeric_array(right, "right")
    if a.ndim != 2 or b.ndim != 2:
        raise ValueError("Both inputs must be two-dimensional matrices")
    if a.shape[1] != b.shape[0]:
        raise ValueError(
            f"Incompatible matrix shapes {a.shape} and {b.shape}: "
            "left columns must equal right rows"
        )
    return a @ b


def solve_linear_system(matrix: ArrayLike, right_hand_side: ArrayLike) -> NDArray[np.float64]:
    """Solve a square full-rank system A x = b using numpy.linalg.solve.

    A singular matrix raises numpy.linalg.LinAlgError. For inconsistent or
    overdetermined systems, use least_squares_regression or numpy.linalg.lstsq.
    """
    a = _numeric_array(matrix, "matrix")
    b = _numeric_array(right_hand_side, "right_hand_side")
    if a.ndim != 2 or a.shape[0] != a.shape[1]:
        raise ValueError("matrix must be a square two-dimensional array")
    if b.ndim not in (1, 2):
        raise ValueError("right_hand_side must be a vector or a 2D matrix")
    if b.shape[0] != a.shape[0]:
        raise ValueError("right_hand_side row count must match matrix size")
    return np.linalg.solve(a, b)


def least_squares_regression(
    features: ArrayLike,
    target: ArrayLike,
    fit_intercept: bool = True,
) -> dict[str, Any]:
    """Fit a linear least-squares model using numpy.linalg.lstsq.

    Returns coefficients, intercept, predictions, residuals, rank and
    singular values. The target must be one-dimensional.
    """
    x = _numeric_array(features, "features")
    y = _numeric_array(target, "target")
    if x.ndim != 2:
        raise ValueError("features must be a two-dimensional matrix")
    if y.ndim != 1:
        raise ValueError("target must be a one-dimensional vector")
    if x.shape[0] == 0 or x.shape[1] == 0:
        raise ValueError("features must contain at least one row and one column")
    if x.shape[0] != y.shape[0]:
        raise ValueError("features and target must contain the same number of rows")

    if fit_intercept:
        design = np.column_stack([np.ones(x.shape[0]), x])
    else:
        design = x

    parameters, _, rank, singular_values = np.linalg.lstsq(design, y, rcond=None)
    if fit_intercept:
        intercept = float(parameters[0])
        coefficients = parameters[1:]
    else:
        intercept = 0.0
        coefficients = parameters

    predictions = design @ parameters
    residuals = y - predictions
    return {
        "coefficients": coefficients,
        "intercept": intercept,
        "predictions": predictions,
        "residuals": residuals,
        "residual_sum_squares": float(residuals @ residuals),
        "rank": int(rank),
        "singular_values": singular_values,
    }


def symmetric_eigendecomposition(matrix: ArrayLike) -> dict[str, NDArray[np.float64]]:
    """Return descending eigenpairs for a real symmetric matrix."""
    a = _numeric_array(matrix, "matrix")
    if a.ndim != 2 or a.shape[0] != a.shape[1]:
        raise ValueError("matrix must be square")
    if not np.allclose(a, a.T, rtol=1e-9, atol=1e-12):
        raise ValueError("matrix must be symmetric")
    values, vectors = np.linalg.eigh(a)
    order = np.argsort(values)[::-1]
    return {
        "eigenvalues": values[order],
        "eigenvectors": vectors[:, order],
    }


def pca_svd(
    data: ArrayLike,
    n_components: int,
    standardize: bool = False,
) -> dict[str, Any]:
    """Fit PCA through reduced SVD and return scores and reconstruction.

    Rows are observations and columns are features. Data are always centred.
    If standardize=True, each feature is also divided by its population
    standard deviation; constant columns use scale 1 and remain centred at 0.
    """
    x = _numeric_array(data, "data")
    if x.ndim != 2:
        raise ValueError("data must be a two-dimensional matrix")
    n_samples, n_features = x.shape
    if n_samples < 2 or n_features < 1:
        raise ValueError("data must contain at least two rows and one feature")
    maximum = min(n_samples, n_features)
    if not isinstance(n_components, (int, np.integer)) or isinstance(n_components, bool):
        raise ValueError("n_components must be an integer")
    if not 1 <= n_components <= maximum:
        raise ValueError(f"n_components must be between 1 and {maximum}")

    mean = x.mean(axis=0)
    centred = x - mean
    if standardize:
        scale = centred.std(axis=0, ddof=0)
        scale = np.where(scale == 0, 1.0, scale)
    else:
        scale = np.ones(n_features, dtype=float)

    transformed = centred / scale
    u, singular_values, vt = np.linalg.svd(transformed, full_matrices=False)
    total_energy = float(np.sum(singular_values**2))
    if total_energy == 0:
        raise ValueError("PCA is undefined when all input features are constant")

    components = vt[:n_components].copy()
    scores = u[:, :n_components] * singular_values[:n_components]
    explained_variance = singular_values**2 / (n_samples - 1)
    explained_ratio = singular_values**2 / total_energy
    transformed_reconstruction = scores @ components
    reconstruction = transformed_reconstruction * scale + mean
    reconstruction_error = float(np.linalg.norm(x - reconstruction, ord="fro"))

    return {
        "mean": mean,
        "scale": scale,
        "components": components,
        "scores": scores,
        "singular_values": singular_values,
        "explained_variance": explained_variance,
        "explained_variance_ratio": explained_ratio,
        "cumulative_explained_variance_ratio": np.cumsum(explained_ratio),
        "reconstruction": reconstruction,
        "reconstruction_error_fro": reconstruction_error,
    }
