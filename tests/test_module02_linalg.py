import numpy as np
import pytest

from module02.linalg import (
    least_squares_regression,
    matrix_product,
    pca_svd,
    solve_linear_system,
    symmetric_eigendecomposition,
    vector_dot,
)


def test_vector_dot_matches_hand_calculation():
    assert vector_dot([2, 3], [4, 5]) == pytest.approx(23.0)


def test_vector_dot_rejects_unequal_shapes():
    with pytest.raises(ValueError, match="same shape"):
        vector_dot([1, 2], [1])


def test_vector_dot_rejects_non_vector_input():
    with pytest.raises(ValueError, match="one-dimensional"):
        vector_dot([[1, 2]], [[3, 4]])


def test_matrix_product_returns_expected_shape_and_values():
    result = matrix_product([[1, 2, 3], [4, 5, 6]], [[1, 0], [0, 1], [1, 1]])
    assert result.shape == (2, 2)
    assert np.array_equal(result, np.array([[4., 5.], [10., 11.]]))


def test_matrix_product_rejects_incompatible_shapes():
    with pytest.raises(ValueError, match="Incompatible"):
        matrix_product(np.ones((2, 3)), np.ones((4, 2)))


def test_solve_linear_system_solves_square_system():
    matrix = np.array([[2., 1.], [1., -1.]])
    rhs = np.array([5., 1.])
    solution = solve_linear_system(matrix, rhs)
    assert np.allclose(solution, [2., 1.])
    assert np.allclose(matrix @ solution, rhs)


def test_solve_linear_system_rejects_non_square_matrix():
    with pytest.raises(ValueError, match="square"):
        solve_linear_system(np.ones((2, 3)), np.ones(2))


def test_least_squares_regression_recovers_line():
    x = np.array([[0.], [1.], [2.], [3.]])
    y = 2.0 + 3.0 * x[:, 0]
    result = least_squares_regression(x, y)
    assert result["intercept"] == pytest.approx(2.0)
    assert result["coefficients"][0] == pytest.approx(3.0)
    assert np.allclose(result["predictions"], y)
    assert result["residual_sum_squares"] == pytest.approx(0.0, abs=1e-20)


def test_least_squares_regression_rejects_mismatched_rows():
    with pytest.raises(ValueError, match="same number of rows"):
        least_squares_regression(np.ones((3, 2)), np.ones(2))


def test_symmetric_eigendecomposition_returns_descending_eigenvalues():
    result = symmetric_eigendecomposition([[3., 0.], [0., 2.]])
    assert np.allclose(result["eigenvalues"], [3., 2.])


def test_symmetric_eigendecomposition_rejects_non_symmetric_matrix():
    with pytest.raises(ValueError, match="symmetric"):
        symmetric_eigendecomposition([[1., 2.], [0., 1.]])


def test_pca_svd_components_are_orthonormal_and_reduce_dimensions():
    data = np.array([[1., 2.], [2., 3.], [3., 5.], [4., 6.]])
    result = pca_svd(data, n_components=1)
    assert result["scores"].shape == (4, 1)
    assert result["components"].shape == (1, 2)
    assert np.allclose(result["components"] @ result["components"].T, [[1.]])


def test_pca_svd_explained_variance_ratios_sum_to_one():
    data = np.array([[1., 2., 3.], [2., 4., 1.], [3., 5., 2.], [4., 7., 5.]])
    result = pca_svd(data, n_components=3)
    assert result["explained_variance_ratio"].sum() == pytest.approx(1.0)


def test_pca_svd_rejects_constant_dataset():
    with pytest.raises(ValueError, match="constant"):
        pca_svd(np.ones((4, 2)), n_components=1)


def test_pca_svd_rejects_invalid_component_count():
    with pytest.raises(ValueError, match="between"):
        pca_svd(np.ones((4, 2)), n_components=3)


def test_pca_svd_standardization_handles_constant_column():
    data = np.array([[1., 10.], [2., 10.], [3., 10.]])
    result = pca_svd(data, n_components=1, standardize=True)
    assert np.all(np.isfinite(result["scores"]))
    assert result["scale"][1] == pytest.approx(1.0)
