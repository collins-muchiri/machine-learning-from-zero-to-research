"""Small NumPy implementations of attention and positional encodings."""
from __future__ import annotations

import numpy as np
from numpy.typing import NDArray

FloatArray = NDArray[np.float64]


def scaled_dot_product_attention(
    query: object, key: object, value: object, *, mask: object | None = None
) -> tuple[FloatArray, FloatArray]:
    """Compute attention for 2D (sequence, feature) arrays.

    A boolean mask uses True for allowed query-key pairs and False for blocked
    pairs. Rows with every key blocked return zero attention weights and outputs.
    """
    q, k, v = (np.asarray(item, dtype=float) for item in (query, key, value))
    if q.ndim != 2 or k.ndim != 2 or v.ndim != 2 or q.shape[1] != k.shape[1] or k.shape[0] != v.shape[0]:
        raise ValueError("query/key/value must be 2D with compatible sequence and feature dimensions")
    if min(q.shape[0], k.shape[0], q.shape[1], v.shape[1]) < 1:
        raise ValueError("attention inputs must be non-empty")
    if not all(np.isfinite(item).all() for item in (q, k, v)):
        raise ValueError("attention inputs must be finite")
    scores = (q @ k.T) / np.sqrt(q.shape[1])
    allowed = np.ones(scores.shape, dtype=bool) if mask is None else np.asarray(mask, dtype=bool)
    if allowed.shape != scores.shape:
        raise ValueError("mask must have shape (query_length, key_length)")
    weights = np.zeros_like(scores)
    for row in range(scores.shape[0]):
        valid = allowed[row]
        if valid.any():
            row_scores = scores[row, valid]
            exponentials = np.exp(row_scores - np.max(row_scores))
            weights[row, valid] = exponentials / exponentials.sum()
    return weights @ v, weights


def sinusoidal_position_encoding(sequence_length: int, embedding_dim: int) -> FloatArray:
    """Return the original fixed sinusoidal position encoding matrix."""
    for value, name in ((sequence_length, "sequence_length"), (embedding_dim, "embedding_dim")):
        if isinstance(value, bool) or not isinstance(value, int) or value < 1:
            raise ValueError(f"{name} must be a positive integer")
    positions = np.arange(sequence_length, dtype=float)[:, None]
    dimensions = np.arange(embedding_dim, dtype=float)[None, :]
    rates = np.power(10000.0, -(2.0 * np.floor(dimensions / 2.0)) / embedding_dim)
    angles = positions * rates
    encoding = np.empty((sequence_length, embedding_dim), dtype=float)
    encoding[:, 0::2] = np.sin(angles[:, 0::2])
    encoding[:, 1::2] = np.cos(angles[:, 1::2])
    return encoding


def causal_attention_mask(sequence_length: int) -> NDArray[np.bool_]:
    """Return a lower-triangular mask: position t may attend to positions <= t."""
    if isinstance(sequence_length, bool) or not isinstance(sequence_length, int) or sequence_length < 1:
        raise ValueError("sequence_length must be a positive integer")
    return np.tril(np.ones((sequence_length, sequence_length), dtype=bool))