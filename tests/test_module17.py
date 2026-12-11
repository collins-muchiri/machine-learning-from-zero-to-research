import numpy as np
import pytest

from module17 import (
    AffineCoupling2D,
    CategoricalAutoregressiveModel,
    categorical_nll,
    cosine_beta_schedule,
    ddpm_reverse_mean,
    ddpm_reverse_step,
    diagonal_gaussian_kl,
    diagonal_gaussian_log_prob,
    forward_diffusion_sample,
    gan_discriminator_loss,
    gan_generator_nonsaturating_loss,
    linear_beta_schedule,
    predict_clean_from_noise,
    rbf_mmd_squared,
    reparameterize,
    sample_two_component_mixture,
    sliced_wasserstein_distance,
    vae_elbo,
)


def test_autoregressive_model_smooths_and_probabilities_sum_to_one():
    model = CategoricalAutoregressiveModel(vocab_size=2, context_size=1, alpha=1.0)
    model.fit([[0, 1, 0], [0, 1, 1]])
    probabilities = model.predict_proba([0])
    assert probabilities.sum() == pytest.approx(1.0)
    assert probabilities[1] > probabilities[0]


def test_autoregressive_generation_is_reproducible_and_keeps_prefix():
    model = CategoricalAutoregressiveModel(vocab_size=3, context_size=2).fit(
        [[0, 1, 2, 1], [0, 1, 2, 2]]
    )
    first = model.generate([0, 1], 8, random_state=41)
    second = model.generate([0, 1], 8, random_state=41)
    np.testing.assert_array_equal(first, second)
    np.testing.assert_array_equal(first[:2], [0, 1])


def test_autoregressive_rejects_invalid_inputs():
    with pytest.raises(ValueError):
        CategoricalAutoregressiveModel(1)
    with pytest.raises(ValueError):
        CategoricalAutoregressiveModel(3).fit([[]])
    with pytest.raises(ValueError):
        CategoricalAutoregressiveModel(3).fit([[0, 3]])
    model = CategoricalAutoregressiveModel(3).fit([[0, 1]])
    with pytest.raises(ValueError):
        model.generate([0], 1, temperature=0)


def test_vae_kl_is_zero_for_identical_standard_normal_distributions():
    kl = diagonal_gaussian_kl(np.zeros((2, 3)), np.zeros((2, 3)))
    np.testing.assert_allclose(kl, [0.0, 0.0], atol=1e-12)


def test_vae_kl_matches_one_dimensional_hand_calculation():
    kl = diagonal_gaussian_kl([1.0], [np.log(0.25)])
    assert kl.item() == pytest.approx(0.81814718056)


def test_reparameterisation_and_gaussian_log_density_are_reproducible():
    first = reparameterize([[1.0, 0.0]], [[0.0, np.log(0.25)]], random_state=8)
    second = reparameterize([[1.0, 0.0]], [[0.0, np.log(0.25)]], random_state=8)
    np.testing.assert_array_equal(first, second)
    log_prob = diagonal_gaussian_log_prob([0.0], [0.0], [0.0])
    assert log_prob.item() == pytest.approx(-0.9189385332)


def test_vae_elbo_and_categorical_nll():
    assert vae_elbo([-1.0, -2.0], [0.5, 0.25]) == pytest.approx(-1.875)
    assert categorical_nll([[0.8, 0.2], [0.25, 0.75]], [0, 1]) > 0
    with pytest.raises(ValueError):
        categorical_nll([[0.2, 0.2]], [0])


def test_gan_losses_are_finite_for_extreme_logits():
    discriminator = gan_discriminator_loss([25.0, -25.0], [-25.0, 25.0])
    generator = gan_generator_nonsaturating_loss([-25.0, 25.0])
    assert np.isfinite(discriminator)
    assert np.isfinite(generator)
    assert generator > 0


def test_affine_coupling_is_invertible_and_log_determinants_cancel():
    flow = AffineCoupling2D()
    points = np.asarray([[0.0, 1.0], [2.0, -1.5], [-0.5, 3.0]])
    transformed, forward_logdet = flow.forward(points)
    recovered, inverse_logdet = flow.inverse(transformed)
    np.testing.assert_allclose(recovered, points, atol=1e-12)
    np.testing.assert_allclose(forward_logdet + inverse_logdet, 0.0, atol=1e-12)
    assert np.all(np.isfinite(flow.log_prob(transformed)))


def test_flow_rejects_wrong_shapes():
    with pytest.raises(ValueError):
        AffineCoupling2D().forward([1.0, 2.0])


def test_diffusion_schedules_are_valid():
    linear = linear_beta_schedule(20)
    cosine = cosine_beta_schedule(20)
    assert np.all((linear > 0) & (linear < 1))
    assert np.all((cosine > 0) & (cosine < 1))
    assert np.all(np.diff(linear) > 0)


def test_forward_diffusion_and_noise_prediction_recover_clean_input():
    betas = linear_beta_schedule(10)
    clean = np.asarray([[1.0, -1.0], [2.0, 0.5]])
    noise = np.asarray([[0.2, -0.1], [1.0, 0.0]])
    noisy, returned_noise = forward_diffusion_sample(clean, [2, 7], betas, noise)
    recovered = predict_clean_from_noise(noisy, [2, 7], returned_noise, betas)
    np.testing.assert_allclose(recovered, clean, atol=1e-12)


def test_ddpm_reverse_step_at_zero_has_no_extra_noise():
    betas = linear_beta_schedule(10)
    noisy = np.asarray([[0.5, -0.2]])
    epsilon = np.zeros_like(noisy)
    mean = ddpm_reverse_mean(noisy, epsilon, 0, betas)
    step = ddpm_reverse_step(noisy, epsilon, 0, betas, random_state=9)
    np.testing.assert_array_equal(step, mean)


def test_sample_metrics_identical_sets_are_zero_and_shifted_sets_are_positive():
    real = sample_two_component_mixture(200, random_state=12)
    same = real.copy()
    shifted = real + np.asarray([1.0, 0.0])
    assert rbf_mmd_squared(real, same) == pytest.approx(0.0, abs=1e-12)
    assert sliced_wasserstein_distance(real, same, random_state=3) == pytest.approx(0.0)
    assert rbf_mmd_squared(real, shifted) > 0
    assert sliced_wasserstein_distance(real, shifted, random_state=3) > 0


def test_sample_metrics_validate_dimensions_and_sample_counts():
    with pytest.raises(ValueError):
        rbf_mmd_squared([[1.0, 2.0]], [[1.0, 2.0]])
    with pytest.raises(ValueError):
        sliced_wasserstein_distance([[1.0], [2.0]], [[1.0, 2.0], [2.0, 3.0]])
