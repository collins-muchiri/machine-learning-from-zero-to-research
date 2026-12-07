# Module 09 worked examples

## Complete worked walkthroughs

## Example 1. Averaging predictions in bagging

Four independently trained trees predict 12, 15, 13 and 20 units.

1. Add predictions: $12+15+13+20=60$.
2. Divide by four trees: $60/4=15$.
3. The bagged prediction is 15.

The average is less influenced by one unusually high tree prediction. This helps when tree errors vary across samples and are not perfectly correlated. It does not guarantee the average is closer to the truth on every case.

## Example 2. Residuals in gradient boosting

Observed values are $y=[10,12,14]$. The current model predicts $F_0(x)=[9,10,16]$.

Residuals are observed minus predicted:

| Observation | Actual | Current prediction | Residual |
|---:|---:|---:|---:|
| 1 | 10 | 9 | 1 |
| 2 | 12 | 10 | 2 |
| 3 | 14 | 16 | -2 |

A shallow tree is trained to predict these residual patterns. Suppose it predicts $h_1(x)=[1,1,-1]$ and the learning rate is $\eta=0.1$.

The updated predictions are $F_1=F_0+0.1h_1=[9.1,10.1,15.9]$. The model moves in the direction that reduces squared error, but only by a controlled fraction of the tree's output.

## Example 3. Why out-of-fold predictions matter in stacking

Suppose there are 100 training rows. A base model is trained on all 100 and predicts those same 100 rows. Its training predictions may be unusually accurate because it has already seen their outcomes. If these predictions are used to train a meta-model, the meta-model learns from unrealistically optimistic inputs.

Instead, split the 100 rows into five folds. Train each base model on 80 rows and predict the remaining 20. Repeat until every row has a prediction from a model that did not train on that row. These 100 out-of-fold predictions form safe training features for the meta-model. Keep the final test set completely separate.

## Example 4. Permutation importance

A model achieves an F1 score of 0.82 on held-out validation data. After shuffling the "previous activity" feature five times, its F1 scores are 0.75, 0.76, 0.74, 0.77 and 0.75.

The average shuffled score is 0.754. The estimated importance is approximately $0.82-0.754=0.066$. This indicates predictive reliance under this dataset, fitted model and metric. It does not show that changing previous activity causes the outcome to change.

## Example 5. Compare a model, not just a score

| Candidate | Validation RMSE | Fit time | Prediction time | Interpretation |
|---|---:|---:|---:|---|
| Linear regression | 12.4 | 0.02 s | 0.001 s | Easy baseline |
| Single tree | 11.9 | 0.03 s | 0.001 s | Readable but unstable |
| Random forest | 8.7 | 0.8 s | 0.02 s | Stronger, larger |
| Gradient boosting | 8.3 | 0.5 s | 0.01 s | Best score in this example |

These numbers are illustrative, not benchmark claims. The 0.4 RMSE difference between forest and boosting may or may not justify the additional tuning or maintenance. Repeat the comparison across folds and report uncertainty before selecting.
