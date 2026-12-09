# Module 12 worked examples

These examples show the reasoning between raw observations and the representation presented to a model. All values are illustrative.

## Example 1: Decide which fields are valid features

A prediction is made when a service request arrives. The raw row contains:

| Field | Value | Role |
|---|---|---|
| request number | 10452 | Identifier |
| travel time | 35 minutes | Candidate numeric feature |
| channel | phone | Nominal category |
| arrival time | 12 March, 09:30 | Datetime feature |
| closure time | 13 March, 14:00 | Future outcome information |
| final satisfaction score | 4 | Post-outcome information |

**Step 1: State the prediction time.** The decision is made at arrival, so only information available then can be used.

**Step 2: Classify the fields.** Travel time is numeric, channel is nominal, arrival time is a datetime, and the request number is an identifier. Closure time and final satisfaction occur after the prediction point.

**Step 3: Decide what to exclude.** Closure time and final satisfaction are not valid predictors for this task. A high model score that depends on them would not represent a usable arrival-time prediction.

**Step 4: Document the contract.** Record units, source, time availability, missingness meaning and limitations for each retained feature.

**Interpretation:** Feature design begins with the task and information timeline, not with a request to convert every column into numbers.

## Example 2: Fit a standard scaler on the training set

Suppose the training measurements are 40, 50 and 60 minutes.

The training mean is:

[
mu = (40+50+60)/3=50
]

The population standard deviation for this illustrative calculation is:

[
sigma = sqrt{((40-50)^2+(50-50)^2+(60-50)^2)/3}
=sqrt{200/3}approx 8.165
]

For a value of 60 minutes:

[
z=(60-50)/8.165approx 1.225
]

The scaled value is approximately 1.225 standard deviations above the training mean.

Now imagine a held-out value of 70 minutes. It must be transformed using the same fitted training mean and standard deviation:

[
z_{	ext{held-out}}=(70-50)/8.165approx 2.449
]

Do not calculate a new mean and standard deviation from the held-out batch. Doing so would make the representation depend on the evaluation or inference data.

## Example 3: Construct an interaction term

Let (x_1) be travel time in minutes and (x_2) be daily request volume. For one row, (x_1=30) and (x_2=40).

The interaction is:

[
x_1x_2=30	imes40=1,200
]

A predictive model can include both original terms and the interaction:

[
hat y = eta_0+eta_1x_1+eta_2x_2+eta_3x_1x_2
]

The coefficient (eta_3) allows the fitted association for travel time to vary with request volume. The coefficient is learned from training data; the multiplication itself does not establish a causal relationship.

Scale the source variables where appropriate, fit polynomial expansion inside the pipeline and evaluate whether the interaction improves held-out performance enough to justify its extra complexity.

## Example 4: Calculate a lag and rolling average without leakage

A centre records daily request counts:

| Day | Requests |
|---:|---:|
| 1 | 10 |
| 2 | 12 |
| 3 | 15 |
| 4 | 13 |

To predict day 4:

- One-day lag: day 3 = 15.
- Three-observation trailing mean: ((10+12+15)/3=12.33).

The day-4 target of 13 is not included. The calculation must shift the series before calculating the rolling average.

An incorrect calculation would include 13 in the average. That leaks the target into its own feature and makes evaluation misleading.

For multiple centres, compute lags within centre after sorting by timestamp. Reject or resolve duplicate entity/timestamp records before feature creation.

## Example 5: Interpret a simple PSI comparison

Suppose a reference period has 80% of requests in a short-travel bin and 20% in a long-travel bin. A current period has 50% and 50%.

The PSI contribution for the short-travel bin is:

[
(0.50-0.80)ln(0.50/0.80)
approx (-0.30)(-0.470)=0.141
]

The long-travel contribution is:

[
(0.50-0.20)ln(0.50/0.20)
approx (0.30)(0.916)=0.275
]

The two-bin PSI is approximately (0.141+0.275=0.416).

This indicates that the current distribution differs from the reference distribution under the stated bins. It does not prove that the model is inaccurate. Check data collection, missingness, operational changes and model performance before making a retraining decision.
