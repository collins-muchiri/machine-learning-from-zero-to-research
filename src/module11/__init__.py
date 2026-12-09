"""Reusable teaching utilities for Module 11: Advanced Optimisation."""

from module11.constraints import (
    feasibility_report,
    max_inequality_violation,
    project_box,
    projected_gradient_descent,
)
from module11.diagnostics import finite_difference_gradient, gradient_check
from module11.first_order import (
    adam_descent,
    gradient_descent,
    mini_batch_gradient_descent,
    momentum_descent,
)
from module11.multiobjective import dominates, pareto_mask
from module11.objectives import (
    quadratic_gradient,
    quadratic_objective,
    rosenbrock_gradient,
    rosenbrock_objective,
)
from module11.proximal import proximal_gradient_descent, soft_threshold
from module11.results import OptimizationResult
from module11.schedules import (
    cosine_decay,
    exponential_decay,
    linear_warmup_cosine,
    step_decay,
)
from module11.second_order import newton_direction, newton_step

__all__ = [
    "OptimizationResult",
    "adam_descent",
    "cosine_decay",
    "dominates",
    "exponential_decay",
    "feasibility_report",
    "finite_difference_gradient",
    "gradient_check",
    "gradient_descent",
    "linear_warmup_cosine",
    "max_inequality_violation",
    "mini_batch_gradient_descent",
    "momentum_descent",
    "newton_direction",
    "newton_step",
    "pareto_mask",
    "project_box",
    "projected_gradient_descent",
    "proximal_gradient_descent",
    "quadratic_gradient",
    "quadratic_objective",
    "rosenbrock_gradient",
    "rosenbrock_objective",
    "soft_threshold",
    "step_decay",
]
