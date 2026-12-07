# Module 00 quiz, answer key and marking rubric

## Part A: Multiple-choice quiz

**1. Which best describes machine learning?**  
A. Any software processing large datasets  
B. Methods using data or interaction to fit models or policies for a task  
C. A synonym for deep learning  
D. A system that always makes unbiased decisions

**2. Which is supervised learning?**  
A. Grouping unlabelled service locations  
B. Predicting delivery time from historical examples with recorded delivery times  
C. Learning from rewards in a simulator  
D. Predicting masked tokens without supplied task labels

**3. Predicting next week's numerical demand is:** A. Regression B. Clustering C. Ranking D. Generation

**4. Which split is usually suitable for forecasting future demand?** A. Random mixing of all dates B. Chronological C. Split after evaluation D. No split

**5. A test set should:** A. Be repeatedly used for tuning B. Remain held out for final evaluation C. Fit the scaler D. Contain training observations only

**6. Actual arrival time used to predict lateness before dispatch is:** A. Regularisation B. Augmentation C. Target leakage D. Clustering

**7. A baseline provides:** A. A guarantee of fairness B. A simple reference to judge added value C. Equal model complexity D. A replacement for test data

**8. A majority-class classifier is useful for:** A. A simple classification baseline B. Proving the data is unbiased C. Preventing distribution shift D. Measuring causal effects

**9. A responsible-ML safeguard is:** A. Publish raw personal data B. Remove review from all high-impact decisions C. Monitor outcomes and define escalation or rollback D. Assume de-identification guarantees anonymity

**10. Before choosing an algorithm, ask:** A. Which has most parameters? B. What decision is supported and what output is needed? C. Which is fashionable? D. How can training score be maximised?

## Part B: Short response

**11.** Explain the difference between AI and ML. Give one AI example that need not learn from data.

**12.** Define feature, target and unit of analysis for a delivery prediction task.

**13.** Explain why low training error does not prove good deployment performance.

**14.** A classifier has 90% accuracy and 90% of observations belong to one class. Which baseline should be calculated and what does it reveal?

**15.** Identify two risks in using historical service allocations as labels for future demand, and a safeguard for each.

## Part C: Applied problem-framing task

A fictional public service team wants to predict which maintenance requests may exceed a five-day resolution target. Write a 500–800 word problem-framing note. Include the decision and users; unit, target and prediction time; candidate features and at least two excluded features; baseline and metrics; split strategy; at least three risks and safeguards; and one reason the team might reject ML.

## Answer key

| Question | Answer | Explanation |
|---:|---|---|
| 1 | B | Learning methods fit models or policies from data or interaction |
| 2 | B | Examples include inputs and known targets |
| 3 | A | Demand is numerical |
| 4 | B | Future records must not influence training |
| 5 | B | It estimates final held-out performance |
| 6 | C | The input reveals information unavailable at prediction time |
| 7 | B | The baseline anchors any claimed improvement |
| 8 | A | Majority prediction is a simple comparator |
| 9 | C | Monitoring and escalation support safe operation |
| 10 | B | Problem framing precedes method selection |

**11. Indicative answer:** AI is the broad field of systems performing tasks associated with intelligent behaviour. ML is a subset that learns patterns or policies from data or interaction. A fixed rule engine can be AI without being ML.

**12.** One row may be one delivery. Features can include planned distance, vehicle class and forecast weather if known at dispatch. The target might be whether arrival is later than the promised date.

**13.** A model may memorise training examples or exploit unstable patterns. Unseen data can differ. Use an appropriate holdout and monitor after deployment.

**14.** Calculate the majority-class baseline. If it reaches 90%, accuracy alone has not shown improvement. Inspect class-specific precision and recall and the cost of each error.

**15.** Allocations may be capped by stock and may reflect historic policy rather than need. Reporting coverage may be unequal. Document supply constraints, validate labels independently and evaluate errors across service points.

## Marking rubric: 100 points

| Criterion | Points | Excellent evidence |
|---|---:|---|
| Decision and task definition | 15 | Clear decision, user, unit, target and prediction time |
| Data and feature reasoning | 15 | Candidate features justified; timing and leakage addressed |
| Baseline and metric choice | 15 | Credible baseline; metrics tied to error consequences |
| Evaluation design | 15 | Split matches intended use; test set protected |
| Responsible-ML analysis | 20 | Specific risks, stakeholders and feasible safeguards |
| Communication and reproducibility | 10 | Structured, precise and transparent assumptions |
| Critical judgement | 10 | Explicit limitations and when ML is not justified |

**Performance bands:** 85–100 strong and defensible; 70–84 competent with limited gaps; 50–69 partial understanding requiring revision; below 50 requires targeted practice and resubmission.

**Teacher feedback guide:** If a feature is unavailable at prediction time, ask learners to draw a timeline. If a metric is selected without context, ask what happens when the model is wrong. If a model is proposed without a baseline, request a simpler comparator.
