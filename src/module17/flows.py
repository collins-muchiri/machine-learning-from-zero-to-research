"""A two-dimensional affine coupling transformation with exact density."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike, NDArray


class AffineCoupling2D:
    """Simple Real-NVP-style affine coupling layer for two-dimensional points.

    The first coordinate is unchanged. A bounded log scale and a shift for the
    second coordinate are functions of the first coordinate. The triangular
    Jacobian makes the log absolute determinant equal to the log scale.
    """

    def __init__(
        self,
        scale_weight: float = 0.7,
        shift_weight: float = 0.4,
        shift_bias: float = 0.1,
        max_log_scale: float = 2.0,
    ) -> None:
        parameters = np.asarray(
            [scale_weight, shift_weight, shift_bias, max_log_scale], dtype=float
        )
        if np.any(~np.isfinite(parameters)) or max_log_scale <= 0:
            raise ValueError("coupling parameters must be finite and max_log_scale positive")
        self.scale_weight = float(scale_weight)
        self.shift_weight = float(shift_weight)
        self.shift_bias = float(shift_bias)
        self.max_log_scale = float(max_log_scale)

    def _points(self, values: ArrayLike) -> NDArray[np.float64]:
        points = np.asarray(values, dtype=float)
        if points.ndim != 2 or points.shape[1] != 2 or points.shape[0] == 0:
            raise ValueError("points must have shape (n_samples, 2) with n_samples > 0")
        if np.any(~np.isfinite(points)):
            raise ValueError("points must contain only finite values")
        return points

    def _parameters(
        self, first: NDArray[np.float64]
    ) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
        log_scale = self.max_log_scale * np.tanh(self.scale_weight * first)
        shift = self.shift_weight * first + self.shift_bias
        return log_scale, shift

    def forward(self, values: ArrayLike) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
        """Transform base coordinates to data coordinates and return log|det J|."""
        points = self._points(values)
        log_scale, shift = self._parameters(points[:, 0])
        transformed = points.copy()
        transformed[:, 1] = points[:, 1] * np.exp(log_scale) + shift
        return transformed, log_scale

    def inverse(self, values: ArrayLike) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
        """Invert the transformation and return the inverse log determinant."""
        points = self._points(values)
        log_scale, shift = self._parameters(points[:, 0])
        recovered = points.copy()
        recovered[:, 1] = (points[:, 1] - shift) * np.exp(-log_scale)
        return recovered, -log_scale

    def log_prob(self, values: ArrayLike) -> NDArray[np.float64]:
        """Evaluate log density under a standard-normal base distribution."""
        latent, inverse_log_det = self.inverse(values)
        base_log_prob = -0.5 * np.sum(
            np.log(2.0 * np.pi) + np.square(latent), axis=1
        )
        return base_log_prob + inverse_log_det
