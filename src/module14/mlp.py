"""One-hidden-layer NumPy MLP with explicit backpropagation."""
from __future__ import annotations
import numpy as np
from numpy.typing import NDArray
FloatArray = NDArray[np.float64]

def _features(values: object) -> FloatArray:
    """Validate a finite two-dimensional feature matrix."""
    try:
        x = np.asarray(values, dtype=float)
    except (TypeError, ValueError) as exc:
        raise ValueError("X must be numeric") from exc
    if x.ndim != 2 or x.shape[0] < 1 or x.shape[1] < 1:
        raise ValueError("X must be 2D with at least one row and one feature")
    if not np.isfinite(x).all():
        raise ValueError("X must contain only finite values")
    return np.array(x, dtype=float, copy=True)

def _labels(values: object, n: int, *, require_both_classes: bool = False) -> FloatArray:
    """Validate a one-dimensional vector containing both binary classes."""
    try:
        y = np.asarray(values, dtype=float)
    except (TypeError, ValueError) as exc:
        raise ValueError("y must be numeric binary labels") from exc
    if y.ndim != 1 or y.size != n or not np.isfinite(y).all() or not np.isin(y, [0.0, 1.0]).all():
        raise ValueError("y must be a finite 1D vector of 0/1 labels matching X")
    if require_both_classes and np.unique(y).size != 2:
        raise ValueError("training y must contain both binary classes")
    return np.array(y, dtype=float, copy=True)

def _sigmoid(z: FloatArray) -> FloatArray:
    """Numerically stable logistic sigmoid."""
    out = np.empty_like(z, dtype=float)
    positive = z >= 0
    out[positive] = 1.0 / (1.0 + np.exp(-z[positive]))
    exp_z = np.exp(z[~positive])
    out[~positive] = exp_z / (1.0 + exp_z)
    return out

class NumpyMLP:
    """A one-hidden-layer binary classifier trained by mini-batch SGD or Adam.

    The forward pass uses ReLU or tanh hidden activations and a sigmoid output.
    Binary cross-entropy is evaluated from logits for numerical stability.
    Weight initialisation uses a ReLU-aware He scale or a tanh Xavier scale.
    """

    def __init__(
        self, *, hidden_units: int = 16, activation: str = "relu",
        learning_rate: float = 0.02, epochs: int = 400, batch_size: int = 32,
        optimizer: str = "adam", l2: float = 0.0, random_state: int = 42,
    ) -> None:
        for value, name in ((hidden_units, "hidden_units"), (epochs, "epochs"), (batch_size, "batch_size")):
            if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
                raise ValueError(f"{name} must be a positive integer")
        if activation not in {"relu", "tanh"}:
            raise ValueError("activation must be 'relu' or 'tanh'")
        if optimizer not in {"adam", "sgd"}:
            raise ValueError("optimizer must be 'adam' or 'sgd'")
        if not np.isfinite(learning_rate) or learning_rate <= 0:
            raise ValueError("learning_rate must be finite and positive")
        if not np.isfinite(l2) or l2 < 0:
            raise ValueError("l2 must be finite and non-negative")
        if isinstance(random_state, bool) or not isinstance(random_state, int):
            raise ValueError("random_state must be an integer")
        self.hidden_units, self.activation = hidden_units, activation
        self.learning_rate, self.epochs, self.batch_size = float(learning_rate), epochs, batch_size
        self.optimizer, self.l2, self.random_state = optimizer, float(l2), random_state
        self.W1_: FloatArray = np.empty((0, 0), dtype=float)
        self.b1_: FloatArray = np.empty((0, 0), dtype=float)
        self.W2_: FloatArray = np.empty((0, 0), dtype=float)
        self.b2_: FloatArray = np.empty((0, 0), dtype=float)
        self.n_features_in_: int = 0
        self.history_: dict[str, FloatArray] = {}
        self.is_fitted_ = False

    def _activation(self, z: FloatArray) -> FloatArray:
        return np.maximum(z, 0.0) if self.activation == "relu" else np.tanh(z)

    def _activation_gradient(self, z: FloatArray) -> FloatArray:
        if self.activation == "relu":
            return (z > 0.0).astype(float)
        a = np.tanh(z)
        return 1.0 - a**2

    def _forward(self, X: FloatArray) -> tuple[FloatArray, FloatArray, FloatArray, FloatArray]:
        z1 = X @ self.W1_ + self.b1_
        a1 = self._activation(z1)
        logits = a1 @ self.W2_ + self.b2_
        return z1, a1, logits, _sigmoid(logits)

    def _loss_gradients(
        self, X: FloatArray, y: FloatArray
    ) -> tuple[float, tuple[FloatArray, FloatArray, FloatArray, FloatArray]]:
        z1, a1, logits, p = self._forward(X)
        n = X.shape[0]
        data_loss = np.mean(np.maximum(logits, 0.0) - logits * y[:, None] + np.log1p(np.exp(-np.abs(logits))))
        loss = float(data_loss + 0.5 * self.l2 * (np.square(self.W1_).sum() + np.square(self.W2_).sum()))
        dz2 = (p - y[:, None]) / n
        dW2 = a1.T @ dz2 + self.l2 * self.W2_
        db2 = dz2.sum(axis=0, keepdims=True)
        dz1 = (dz2 @ self.W2_.T) * self._activation_gradient(z1)
        dW1 = X.T @ dz1 + self.l2 * self.W1_
        db1 = dz1.sum(axis=0, keepdims=True)
        return loss, (dW1, db1, dW2, db2)

    def loss_and_gradients(
        self, X: object, y: object
    ) -> tuple[float, tuple[FloatArray, FloatArray, FloatArray, FloatArray]]:
        """Return current full-batch loss and gradients after fit initialises weights."""
        if not self.is_fitted_:
            raise RuntimeError("fit must initialise the network before gradients are requested")
        x = _features(X)
        labels = _labels(y, x.shape[0])
        if x.shape[1] != self.n_features_in_:
            raise ValueError("X has a different number of features from the fitted network")
        return self._loss_gradients(x, labels)

    def fit(
        self,
        X: object,
        y: object,
        *,
        validation_data: tuple[object, object] | None = None,
    ) -> "NumpyMLP":
        """Fit mini-batches and optionally record validation loss and accuracy."""
        x = _features(X)
        labels = _labels(y, x.shape[0], require_both_classes=True)
        val_x: FloatArray | None = None
        val_y: FloatArray | None = None
        if validation_data is not None:
            if not isinstance(validation_data, tuple) or len(validation_data) != 2:
                raise ValueError("validation_data must be a (X_validation, y_validation) tuple")
            val_x = _features(validation_data[0])
            val_y = _labels(validation_data[1], val_x.shape[0])
            if val_x.shape[1] != x.shape[1]:
                raise ValueError("validation data must have the same number of features as X")
        rng = np.random.default_rng(self.random_state)
        scale1 = np.sqrt(2.0 / x.shape[1]) if self.activation == "relu" else np.sqrt(2.0 / (x.shape[1] + self.hidden_units))
        scale2 = np.sqrt(2.0 / (self.hidden_units + 1))
        self.W1_ = rng.normal(0.0, scale1, (x.shape[1], self.hidden_units))
        self.b1_ = np.zeros((1, self.hidden_units))
        self.W2_ = rng.normal(0.0, scale2, (self.hidden_units, 1))
        self.b2_ = np.zeros((1, 1))
        self.n_features_in_ = x.shape[1]
        self.is_fitted_ = True
        params = [self.W1_, self.b1_, self.W2_, self.b2_]
        first = [np.zeros_like(p) for p in params]
        second = [np.zeros_like(p) for p in params]
        step, losses, accuracies = 0, [], []
        val_losses, val_accuracies = [], []
        for _ in range(self.epochs):
            order = rng.permutation(x.shape[0])
            for start in range(0, x.shape[0], self.batch_size):
                idx = order[start:start + self.batch_size]
                _, grads = self._loss_gradients(x[idx], labels[idx])
                step += 1
                for j, (parameter, grad) in enumerate(zip(params, grads)):
                    if self.optimizer == "sgd":
                        parameter -= self.learning_rate * grad
                    else:
                        beta1, beta2, eps = 0.9, 0.999, 1e-8
                        first[j] = beta1 * first[j] + (1-beta1) * grad
                        second[j] = beta2 * second[j] + (1-beta2) * grad**2
                        mhat = first[j] / (1-beta1**step)
                        vhat = second[j] / (1-beta2**step)
                        parameter -= self.learning_rate * mhat / (np.sqrt(vhat) + eps)
            epoch_loss, _ = self._loss_gradients(x, labels)
            pred = self._forward(x)[3].ravel() >= 0.5
            losses.append(epoch_loss)
            accuracies.append(float(np.mean(pred == labels)))
            if val_x is not None and val_y is not None:
                val_loss, _ = self._loss_gradients(val_x, val_y)
                val_pred = self._forward(val_x)[3].ravel() >= 0.5
                val_losses.append(val_loss)
                val_accuracies.append(float(np.mean(val_pred == val_y)))
        self.history_ = {"loss": np.asarray(losses), "accuracy": np.asarray(accuracies)}
        if validation_data is not None:
            self.history_["val_loss"] = np.asarray(val_losses)
            self.history_["val_accuracy"] = np.asarray(val_accuracies)
        return self

    def predict_proba(self, X: object) -> FloatArray:
        """Return an n-by-2 array of class-0 and class-1 probabilities."""
        if not self.is_fitted_:
            raise RuntimeError("fit must be called before predict_proba")
        x = _features(X)
        if x.shape[1] != self.n_features_in_:
            raise ValueError("X has a different number of features from the fitted network")
        p = self._forward(x)[3].ravel()
        return np.column_stack((1.0-p, p))

    def predict(self, X: object) -> NDArray[np.int64]:
        """Return class labels at the 0.5 probability threshold."""
        return (self.predict_proba(X)[:, 1] >= 0.5).astype(np.int64)
