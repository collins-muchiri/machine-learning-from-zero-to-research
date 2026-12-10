"""A transparent vanilla recurrent neural network forward pass."""
from __future__ import annotations

import numpy as np
from numpy.typing import NDArray

FloatArray = NDArray[np.float64]


class NumpySimpleRNN:
    """A deterministic tanh RNN cell applied across a batch of sequences.

    Inputs have shape (batch, time, features). The implementation is intended
    for forward-pass inspection, not as a trained or production sequence model.
    """

    def __init__(self, input_size: int, hidden_size: int, *, random_state: int = 16) -> None:
        for value, name in ((input_size, "input_size"), (hidden_size, "hidden_size")):
            if isinstance(value, bool) or not isinstance(value, int) or value < 1:
                raise ValueError(f"{name} must be a positive integer")
        if isinstance(random_state, bool) or not isinstance(random_state, int):
            raise ValueError("random_state must be an integer")
        rng = np.random.default_rng(random_state)
        self.input_size = input_size
        self.hidden_size = hidden_size
        self.W_xh = rng.normal(0.0, 1.0 / np.sqrt(input_size), (input_size, hidden_size))
        self.W_hh = rng.normal(0.0, 1.0 / np.sqrt(hidden_size), (hidden_size, hidden_size))
        self.bias = np.zeros(hidden_size, dtype=float)

    def forward(self, inputs: object, initial_state: object | None = None) -> tuple[FloatArray, FloatArray]:
        """Return all hidden states (batch, time, hidden) and final state."""
        try:
            x = np.asarray(inputs, dtype=float)
        except (TypeError, ValueError) as exc:
            raise ValueError("inputs must be numeric") from exc
        if x.ndim != 3 or x.shape[0] < 1 or x.shape[1] < 1 or x.shape[2] != self.input_size:
            raise ValueError("inputs must have shape (non-empty batch, non-empty time, input_size)")
        if not np.isfinite(x).all():
            raise ValueError("inputs must be finite")
        if initial_state is None:
            state = np.zeros((x.shape[0], self.hidden_size), dtype=float)
        else:
            state = np.asarray(initial_state, dtype=float)
            if state.shape != (x.shape[0], self.hidden_size) or not np.isfinite(state).all():
                raise ValueError("initial_state must have shape (batch, hidden_size) and be finite")
            state = state.copy()
        outputs = np.empty((x.shape[0], x.shape[1], self.hidden_size), dtype=float)
        for step in range(x.shape[1]):
            state = np.tanh(x[:, step, :] @ self.W_xh + state @ self.W_hh + self.bias)
            outputs[:, step, :] = state
        return outputs, state
