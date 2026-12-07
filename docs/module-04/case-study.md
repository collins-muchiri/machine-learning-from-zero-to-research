# Case study: uncertainty in a service-delivery programme

## Scenario

A fictional service network records weekly requests and referral outcomes. Programme managers need to plan staffing while avoiding claims that exceed the available evidence.

The supplied case is synthetic. It is designed to teach statistical reasoning, not to describe any real organisation, location or population.

## Questions

1. What is the expected weekly request volume and how variable is it?
2. What is the completion probability and how uncertain is the estimate?
3. How would the estimate change after a prior distribution is introduced?
4. What would a predictive interval imply for operational planning?
5. Which assumptions are questionable if demand is seasonal or clustered?

## Data dictionary

| Field | Definition | Type |
|---|---|---|
| week | Sequential observation period | Integer |
| requests | Requests received in the week | Non-negative integer |
| referrals | Referrals initiated in the week | Non-negative integer |
| completed | Referrals completed in the week | Integer from 0 to referrals |

## Analysis protocol

1. Validate that counts are non-negative integers and completed does not exceed referrals.
2. Plot weekly counts and inspect trend, seasonality and unusual observations.
3. Summarise the mean and variance. Compare them before selecting a count model.
4. Estimate a frequentist completion proportion and uncertainty interval.
5. Update the Beta-Binomial model using a clearly stated prior.
6. Update the Gamma-Poisson model using the shape-rate parameterisation.
7. Simulate posterior predictive outcomes and compare them with observed ranges.
8. Write an operational interpretation that distinguishes expected demand from a guaranteed upper bound.

## Discussion prompts

- What happens if weekly demand has a trend?
- Would a Poisson model be plausible when variance greatly exceeds the mean?
- Could missing referral outcomes bias the completion estimate?
- Does a posterior predictive distribution include uncertainty in the rate?
- What information would be needed before using the analysis for actual resource allocation?

## Expected output

A reproducible notebook, a one-page statistical brief and a limitations register. The brief must report estimates with uncertainty, state the model assumptions and avoid causal language.
