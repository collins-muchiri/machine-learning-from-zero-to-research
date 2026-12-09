# Module 13 worked examples

All numbers are teaching illustrations. They are not estimates from a real programme.

## Example 1: Potential outcomes and the ATE

Suppose a synthetic population contains four units:

| Unit | Y(0) | Y(1) | Individual effect |
|---|---:|---:|---:|
| A | 0 | 1 | 1 |
| B | 1 | 1 | 0 |
| C | 0 | 0 | 0 |
| D | 0 | 1 | 1 |

The ATE is the average of the four individual contrasts:

\[
ATE=\frac{1+0+0+1}{4}=0.5.
\]

The treatment increases the binary outcome by 0.5 on average in this artificial population. Real observational records do not show both columns for each unit. The example is possible because the data are simulated.

## Example 2: Inverse-probability weighting by hand

Two treated observations have outcomes 1 and 0 with estimated propensities 0.25 and 0.50. Their treated weights are 4 and 2. The weighted treated mean is:

\[
\bar Y_{1,w}=\frac{4(1)+2(0)}{4+2}=\frac{4}{6}=0.667.
\]

Two control observations have outcomes 0 and 1 with propensities 0.50 and 0.80. Their control weights are 2 and 5. The weighted control mean is:

\[
\bar Y_{0,w}=\frac{2(0)+5(1)}{2+5}=\frac57=0.714.
\]

The normalised IPW contrast is approximately 0.667 - 0.714 = -0.047. The estimate is unstable with only four observations and says nothing about causal validity unless the identifying assumptions hold.

## Example 3: Difference-in-differences

| Group | Before | After | Change |
|---|---:|---:|---:|
| Treated | 50 | 61 | 11 |
| Comparison | 48 | 53 | 5 |

Subtract the comparison trend from the treated trend: 11 - 5 = 6. The estimate is six outcome units if the comparison trend represents the treated group's counterfactual change.

## Example 4: Wald instrumental-variable ratio

Suppose Z=1 versus Z=0 changes mean treatment take-up by 0.20 and mean outcome by 0.06. The Wald ratio is 0.06 / 0.20 = 0.30. Under independence, exclusion, relevance and monotonicity, this has a complier-average interpretation. It is not the universal effect for every unit.

## Example 5: Reading a propensity diagnostic

Suppose a fitted propensity distribution ranges from 0.02 to 0.98. Some treated units may receive weights close to 50, while some controls may receive similarly large weights. This is a warning about weak overlap and variance. Do not simply cap weights without documenting the clipping rule, target-population implications and sensitivity to alternatives.

## Reproduce with Python

~~~python
from module13 import make_confounded_data, difference_in_means, ipw_ate

sim = make_confounded_data(n=5000, seed=21, treatment_effect=1.5)
crude = difference_in_means(sim.outcome, sim.treatment)
weighted = ipw_ate(sim.outcome, sim.treatment, sim.propensity)
print(f"Known simulated ATE: {sim.true_ate:.3f}")
print(f"Unadjusted association: {crude:.3f}")
print(f"Oracle-propensity IPW: {weighted:.3f}")
~~~

The simulated propensity is an oracle input. In a real study it must be estimated from pre-treatment covariates and checked for overlap and balance.
