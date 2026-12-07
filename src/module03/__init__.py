"""Calculus and optimisation utilities for Module 03."""

from .calculus import derivative, hessian, jacobian, partial_derivative, taylor_approximation
from .constraints import project_nonnegative, projected_gradient_descent
from .evaluation import mean_absolute_error, mean_squared_error, r2_score
from .gradients import gradient_check, linear_regression_gradients, linear_regression_loss, numerical_gradient
from .optimisation import gradient_descent, linear_regression_gradient_descent

__all__ = [
    "derivative", "partial_derivative", "jacobian", "hessian",
    "taylor_approximation", "numerical_gradient", "gradient_check",
    "linear_regression_loss", "linear_regression_gradients",
    "gradient_descent", "linear_regression_gradient_descent",
    "project_nonnegative", "projected_gradient_descent",
    "mean_absolute_error", "mean_squared_error", "r2_score",
]
