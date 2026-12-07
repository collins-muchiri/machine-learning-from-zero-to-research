"""Validated probability rules for finite events."""
from collections.abc import Mapping

def _probability(value, name="probability"):
    value = float(value)
    if not 0.0 <= value <= 1.0:
        raise ValueError(f"{name} must be between zero and one")
    return value

def conditional_probability(joint, given):
    """Return P(A|B) from P(A and B) and P(B)."""
    joint, given = _probability(joint, "joint"), _probability(given, "given")
    if joint > given:
        raise ValueError("joint probability cannot exceed the conditioning event")
    if given == 0:
        raise ValueError("conditioning event must have positive probability")
    return joint / given

def bayes_theorem(prior, likelihood, evidence):
    """Return P(H|E) = P(E|H)P(H)/P(E)."""
    prior = _probability(prior, "prior")
    likelihood = _probability(likelihood, "likelihood")
    evidence = _probability(evidence, "evidence")
    if evidence == 0:
        raise ValueError("evidence probability must be positive")
    posterior = prior * likelihood / evidence
    if posterior > 1 + 1e-12:
        raise ValueError("inputs imply an invalid posterior probability")
    return min(1.0, posterior)

def total_probability(conditional, priors):
    """Compute P(E) = sum_i P(E|H_i)P(H_i) for exhaustive hypotheses."""
    if not isinstance(conditional, Mapping) or not isinstance(priors, Mapping):
        raise TypeError("conditional and priors must be mappings with matching keys")
    if set(conditional) != set(priors) or not conditional:
        raise ValueError("conditional and priors must have identical non-empty keys")
    weights = {key: _probability(value, "prior") for key, value in priors.items()}
    if abs(sum(weights.values()) - 1.0) > 1e-9:
        raise ValueError("prior probabilities must sum to one")
    return sum(_probability(conditional[key], "conditional probability") * weights[key]
               for key in weights)
