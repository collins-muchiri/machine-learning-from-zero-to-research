"""Small helpers for summarising scikit-learn hyperparameter search results."""

from collections.abc import Mapping

import numpy as np


def best_cv_configuration(
    cv_results: Mapping[str, object], maximize: bool = True
) -> dict[str, object]:
    """Return the best configuration from a scikit-learn cv_results_ mapping.

    This helper does not run a search. The supplied results must come from a
    search fitted using training data and an appropriate validation strategy.
    """
    if "params" not in cv_results or "mean_test_score" not in cv_results:
        raise ValueError("cv_results must include params and mean_test_score")
    raw_parameters = cv_results["params"]
    if not isinstance(raw_parameters, (list, tuple)):
        raise ValueError("params must be a list or tuple of configurations")
    parameters = list(raw_parameters)
    scores = np.asarray(cv_results["mean_test_score"], dtype=float)
    if len(parameters) == 0 or scores.ndim != 1 or scores.size != len(parameters):
        raise ValueError("params and mean_test_score must be non-empty and have matching lengths")
    if not np.isfinite(scores).all():
        raise ValueError("mean_test_score must contain only finite values")
    index = int(np.argmax(scores) if maximize else np.argmin(scores))
    standard_deviations = cv_results.get("std_test_score")
    if standard_deviations is None:
        standard_deviation = float("nan")
    else:
        std = np.asarray(standard_deviations, dtype=float)
        if std.shape != scores.shape or not np.isfinite(std).all():
            raise ValueError("std_test_score must be finite and match mean_test_score")
        standard_deviation = float(std[index])
    return {
        "best_index": index,
        "best_params": parameters[index],
        "mean_test_score": float(scores[index]),
        "std_test_score": standard_deviation,
        "maximize": bool(maximize),
    }
