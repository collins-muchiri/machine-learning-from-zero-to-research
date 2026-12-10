import numpy as np
import pytest
from module14 import NumpyMLP, make_xor_classification

def test_mlp_learns_noisy_xor_and_returns_probabilities():
    X, y = make_xor_classification(900, noise=0.04, random_state=14)
    model = NumpyMLP(hidden_units=16, epochs=350, learning_rate=0.02, batch_size=32, random_state=14).fit(X, y)
    probabilities = model.predict_proba(X)
    assert probabilities.shape == (900, 2)
    assert np.all((probabilities >= 0) & (probabilities <= 1))
    assert np.allclose(probabilities.sum(axis=1), 1.0)
    assert np.mean(model.predict(X) == y) > 0.94
    assert model.history_["loss"].shape == (350,)

def test_mlp_training_is_reproducible():
    X, y = make_xor_classification(300, random_state=2)
    settings = dict(hidden_units=10, epochs=60, random_state=8)
    first, second = NumpyMLP(**settings).fit(X, y), NumpyMLP(**settings).fit(X, y)
    np.testing.assert_allclose(first.predict_proba(X), second.predict_proba(X))

def test_mlp_exposes_gradients_for_finite_difference_check():
    X, y = make_xor_classification(40, random_state=3)
    model = NumpyMLP(hidden_units=4, epochs=1, random_state=5).fit(X, y)
    loss, gradients = model.loss_and_gradients(X[:8], y[:8])
    assert np.isfinite(loss)
    eps, original = 1e-6, model.W1_[0, 0]
    model.W1_[0, 0] = original + eps
    plus = model.loss_and_gradients(X[:8], y[:8])[0]
    model.W1_[0, 0] = original - eps
    minus = model.loss_and_gradients(X[:8], y[:8])[0]
    model.W1_[0, 0] = original
    assert gradients[0][0, 0] == pytest.approx((plus-minus)/(2*eps), abs=1e-5)

def test_mlp_rejects_invalid_data_and_unfitted_predictions():
    with pytest.raises(RuntimeError):
        NumpyMLP().predict([[0.0, 1.0]])
    with pytest.raises(ValueError):
        NumpyMLP().fit([[1.0], [2.0]], [0, 0])
    with pytest.raises(ValueError):
        NumpyMLP(hidden_units=0)

def test_mlp_supports_single_row_inference_and_validation_history():
    X, y = make_xor_classification(240, random_state=17)
    X_train, y_train = X[:200], y[:200]
    X_validation, y_validation = X[200:201], y[200:201]
    model = NumpyMLP(hidden_units=8, epochs=12, random_state=17).fit(
        X_train,
        y_train,
        validation_data=(X_validation, y_validation),
    )

    assert model.predict_proba(X_validation).shape == (1, 2)
    assert model.predict(X_validation).shape == (1,)
    assert model.history_["val_loss"].shape == (12,)
    assert model.history_["val_accuracy"].shape == (12,)

    # A single-example gradient calculation is valid even when its label batch
    # contains only one class.
    loss, gradients = model.loss_and_gradients(X_validation, y_validation)
    assert np.isfinite(loss)
    assert all(np.isfinite(gradient).all() for gradient in gradients)


def test_mlp_rejects_malformed_validation_data():
    X, y = make_xor_classification(60, random_state=18)
    with pytest.raises(ValueError, match="validation_data"):
        NumpyMLP(epochs=2).fit(X, y, validation_data=(X[:5],))
    with pytest.raises(ValueError, match="same number of features"):
        NumpyMLP(epochs=2).fit(X, y, validation_data=(np.ones((5, 3)), y[:5]))

