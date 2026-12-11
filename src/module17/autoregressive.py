"""Smoothed categorical autoregressive baseline with explicit context counts."""

from __future__ import annotations

from collections.abc import Iterable, Sequence

import numpy as np
from numpy.typing import NDArray


class CategoricalAutoregressiveModel:
    """A transparent finite-context categorical model.

    Contexts are suffixes of the observed prefix. Counts are accumulated for
    every suffix up to the configured context size so an unseen longer context
    can back off to a shorter context. Additive smoothing keeps every vocabulary
    item possible and makes probabilities sum to one.
    """

    def __init__(self, vocab_size: int, context_size: int = 2, alpha: float = 1.0) -> None:
        if vocab_size < 2:
            raise ValueError("vocab_size must be at least 2")
        if context_size < 0:
            raise ValueError("context_size must be non-negative")
        if alpha <= 0 or not np.isfinite(alpha):
            raise ValueError("alpha must be a finite positive value")
        self.vocab_size = int(vocab_size)
        self.context_size = int(context_size)
        self.alpha = float(alpha)
        self._counts: dict[tuple[int, ...], NDArray[np.float64]] = {}
        self._fitted = False

    def fit(self, sequences: Iterable[Sequence[int]]) -> CategoricalAutoregressiveModel:
        """Count next-token events in each observed context suffix."""
        counts: dict[tuple[int, ...], NDArray[np.float64]] = {}
        observed = 0
        for sequence in sequences:
            tokens = [int(token) for token in sequence]
            if any(token < 0 or token >= self.vocab_size for token in tokens):
                raise ValueError("sequence contains a token outside the vocabulary")
            for position, token in enumerate(tokens):
                max_context = min(self.context_size, position)
                for length in range(max_context + 1):
                    context = tuple(tokens[position - length : position]) if length else ()
                    row = counts.setdefault(context, np.zeros(self.vocab_size, dtype=float))
                    row[token] += 1.0
                observed += 1
        if observed == 0:
            raise ValueError("at least one non-empty sequence is required")
        self._counts = counts
        self._fitted = True
        return self

    def predict_proba(self, prefix: Sequence[int]) -> NDArray[np.float64]:
        """Return a smoothed next-token distribution with suffix back-off."""
        if not self._fitted:
            raise RuntimeError("fit must be called before predict_proba")
        tokens = [int(token) for token in prefix]
        if any(token < 0 or token >= self.vocab_size for token in tokens):
            raise ValueError("prefix contains a token outside the vocabulary")
        maximum = min(self.context_size, len(tokens))
        for length in range(maximum, -1, -1):
            context = tuple(tokens[-length:]) if length else ()
            if context in self._counts:
                counts = self._counts[context]
                probabilities = counts + self.alpha
                return probabilities / probabilities.sum()
        raise RuntimeError("global context counts are unavailable")

    def generate(
        self,
        prefix: Sequence[int],
        max_new_tokens: int,
        random_state: int | np.random.Generator | None = 0,
        temperature: float = 1.0,
    ) -> NDArray[np.int64]:
        """Sample tokens autoregressively and return prefix plus generated IDs."""
        if max_new_tokens < 0:
            raise ValueError("max_new_tokens must be non-negative")
        if temperature <= 0 or not np.isfinite(temperature):
            raise ValueError("temperature must be finite and greater than zero")
        tokens = [int(token) for token in prefix]
        if any(token < 0 or token >= self.vocab_size for token in tokens):
            raise ValueError("prefix contains a token outside the vocabulary")
        rng = (
            random_state if isinstance(random_state, np.random.Generator)
            else np.random.default_rng(random_state)
        )
        for _ in range(max_new_tokens):
            probabilities = self.predict_proba(tokens)
            adjusted = np.power(probabilities, 1.0 / temperature)
            adjusted /= adjusted.sum()
            tokens.append(int(rng.choice(self.vocab_size, p=adjusted)))
        return np.asarray(tokens, dtype=np.int64)
