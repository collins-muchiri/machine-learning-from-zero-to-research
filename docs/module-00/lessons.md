# Module 00 lessons: Introduction to Machine Learning

> **New to this material?** Start with the [Beginner learning guide](../beginner-learning-guide.md) for help with mathematical notation, formulas, technical vocabulary and code examples.

These eight lessons are designed to be read in sequence. Each includes the central idea, worked reasoning, an activity and a check for understanding.

---


## Visual roadmap

Use this map to see how the module's ideas connect. Read the explanation, trace the example, run the linked practical, attempt the questions, and record one limitation before moving on.

~~~mermaid
flowchart TD
 A[Operational question] --> B[Define prediction target]
 B --> C[Identify data and prediction time]
 C --> D[Choose task and baseline]
 D --> E[Train and evaluate]
 E --> F[Communicate evidence and limits]
 F -->|New evidence| A
~~~

![Side-by-side examples of regression predicting a number and classification predicting a class.](../assets/learning/module-00-task-types.svg)

*Use the target type to distinguish regression from classification. The scatter points are illustrative, not measured data.*

**Follow-up materials:** [Worked examples](worked-examples.md) | [Exercises and solutions](exercises-solutions.md) | [Case study](case-study.md) | [Assessment](assessment.md) | [Portfolio assignment](portfolio.md)  
**Practical notebooks:** [Notebook 1](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/00_framing_and_regression_baseline.ipynb) | [Notebook 2](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/01_data_splits_and_leakage.ipynb)


## Lesson 1. What machine learning is

**Source basis:** [Mitchell (1997)](references.md#mitchell-1997); [Domingos (2012)](references.md#domingos-2012).


**Objectives:** Define machine learning; identify task, experience, performance measure, model and learning procedure; explain why unseen-data evaluation matters.

Imagine a regional organisation wants to estimate how many hygiene kits each service point may need next week. A fixed rule might send the same amount every week. A data-driven approach could learn a relationship between historical demand and factors such as service days, recent usage and calendar effects. The output is an estimate to support a planner, not an automatic instruction.

Machine learning (ML) develops methods that use data or interaction to fit a model or policy for a defined task. A useful learning problem has five ingredients:

- **Task (T):** what the system must do, such as estimate weekly demand.
- **Experience (E):** examples or interactions from which it learns.
- **Performance measure (P):** how success is assessed, such as mean absolute error.
- **Model:** a representation that maps inputs to outputs.
- **Learning procedure:** the process that adjusts model parameters or policy.

A model is not the same as a learning algorithm. The model is the fitted representation; the algorithm is the procedure used to fit it.

For a simple regression problem, a model may be written as:

\[
\hat y = w_0 + w_1x
\]

Here x is an input, y is an observed target, and the hat denotes a prediction. Training estimates w0 and w1 from examples. The fitted relationship is not proof that x causes y.

For one observation, squared error is \(L(y,\hat y)=(y-\hat y)^2\). Across n observations, mean squared error is:

\[
MSE=\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat y_i)^2
\]

A low training error is not enough: the model may have memorised training examples. Use held-out examples to estimate performance on new cases.

**When ML is not appropriate:** a deterministic rule may be better when the rule is known, stable and auditable. A database query is better for retrieving an exact stored fact. A spreadsheet formula may be sufficient for a small transparent process. Use ML when patterns are difficult to specify manually, relevant examples exist, errors can be measured, and expected benefit justifies the cost and risk.

### Worked example

A logistics team wants to estimate next week's hygiene-kit demand.

1. **Task:** predict a number of kits needed per service point.
2. **Experience:** historical weekly demand records and information known before the forecast.
3. **Performance measure:** mean absolute error (MAE), measured in kits.
4. **Model:** a rule such as predicted demand = 2 × recent average + 5.
5. **Learning procedure:** use historical examples to estimate the model's coefficients.

This example separates the task, data, score, model and fitting method. It also shows why a model is not the same thing as the algorithm used to train it.

**Activity:** Pick a familiar operational process. Write the decision, a possible prediction and one reason a rule-based method may be sufficient.

**Check:** What are T, E and P in the supply-demand example? Why does low training error not prove reliability?

---

## Lesson 2. AI, machine learning, deep learning and statistical learning

**Source basis:** [Mitchell (1997)](references.md#mitchell-1997); [Domingos (2012)](references.md#domingos-2012); [James et al. (2023)](references.md#james-2023).


**Objectives:** Explain the relationships among these fields and identify the method behind examples.

Artificial intelligence (AI) is the broad field concerned with systems that perform tasks associated with intelligent behaviour, including reasoning, planning, perception and language. Not every AI system learns from data. A rule engine, search algorithm or constraint solver can be an AI system without being an ML model.

Machine learning is a family of methods that fits models or policies from data or interaction. Deep learning is a family of ML methods based on neural networks with multiple layers. Statistical learning studies methods for estimating relationships from data and their predictive or inferential properties. It overlaps substantially with ML through ideas such as generalisation, estimation, uncertainty, model complexity and regularisation.

~~~mermaid
flowchart TD
 A[Artificial Intelligence] --> B[Machine Learning]
 A --> C[Search, planning and rule systems]
 B --> D[Deep Learning]
 B --> E[Other ML methods]
 F[Statistical Learning] <-->|conceptual overlap| B
~~~

The diagram is a conceptual map, not a rigid taxonomy. A digital assistant may combine a learned language model, a search system, business rules, databases and a user interface. Calling the whole product “AI” does not tell you which components learn and which follow explicit instructions.

| Example | Main approach | Explanation |
|---|---|---|
| Flag an expired licence using a fixed condition | Rule-based software | The condition is explicitly specified |
| Search candidate paths for a route | Search and optimisation | Candidate paths are explored |
| Predict delivery time from past deliveries | ML | The mapping is estimated from examples |
| Detect objects in images with a layered network | Deep learning | Learned representations process images |
| Estimate an intervention effect with uncertainty | Statistical learning / causal inference | The goal is estimation and inference |

Choose methods by task, data volume and quality, interpretability, latency, hardware, maintenance, licensing, privacy and error costs. For a small tabular dataset, a linear or tree-based model may be more suitable than a neural network. If a rule solves the problem, ML may add unnecessary complexity.

### Worked example

A fixed rule that rejects an expired registration is ordinary rule-based software: the condition is written by a person. A spam classifier trained on labelled messages is machine learning. A deep neural network that reads images is deep learning, a subset of machine learning. Statistical learning studies how relationships are estimated and how uncertainty and generalisation are understood.

One product can combine all four ideas. For example, an application might use a learned image classifier, a search routine and a fixed rule that routes an approved result to the right queue.

**Activity:** List five digital tools and hypothesise whether each uses rules, ML, deep learning or a combination. Mark uncertain answers as hypotheses.

**Check:** Is every AI system an ML system? Can a product combine learned components and rules?

---

## Lesson 3. Learning paradigms

**Source basis:** [Mitchell (1997)](references.md#mitchell-1997); [James et al. (2023)](references.md#james-2023).


**Objectives:** Compare supervised, unsupervised, self-supervised and reinforcement learning, and identify the training signal each needs.

**Supervised learning** uses examples that pair inputs with target values or labels. It can estimate a numerical value (regression) or a category (classification). Its quality depends on label definition, label accuracy and whether training examples represent the intended use setting.

~~~mermaid
flowchart LR
 A[Input examples X] --> C[Learning procedure]
 B[Known targets y] --> C
 C --> D[Trained model]
 E[New input] --> D
 D --> F[Predicted target]
~~~

**Unsupervised learning** uses data without supplied target labels for the task. It may discover groups, unusual examples, low-dimensional structure or data distributions. A cluster is not automatically a meaningful social or operational category; interpretation requires evidence.

**Self-supervised learning** constructs a learning signal from the data itself. A language model may predict a next or hidden token. An image model may learn by comparing transformed views. Pretraining can produce useful representations, but task-specific validation is still necessary.

**Reinforcement learning** studies an agent that takes actions in an environment and receives rewards or penalties. It learns a policy for selecting actions over time.

~~~mermaid
flowchart LR
 A[Agent] -->|action| B[Environment]
 B -->|state and reward| A
 A --> C[Policy update]
 C --> A
~~~

Reward is a designed proxy for what matters. Poorly designed rewards can encourage undesirable behaviour. Safe exploration, constraints and oversight matter.

| Paradigm | Training signal | Example |
|---|---|---|
| Supervised | Human or system-provided labels | Predict equipment failure |
| Unsupervised | No target label | Group similar usage patterns |
| Self-supervised | Signal constructed from data | Predict masked words |
| Reinforcement | Reward from interaction | Learn a policy in a simulator |

Paradigms can be combined, for example self-supervised pretraining followed by supervised fine-tuning.

### Worked example

Suppose we have 1,000 old service requests, each labelled as completed or not completed. Learning from these input-label pairs is supervised learning. If the labels are removed and we ask a method to group similar requests, the task is unsupervised learning. If a model learns to predict a hidden word from surrounding text, it uses a self-created learning signal. If a simulated agent learns by trying actions and receiving rewards, it is reinforcement learning.

The key question is: **what signal teaches the method?** Labels, structure without labels, a prediction task created from data, or rewards from interaction.

**Activity:** Map four scenarios to paradigms: labelled message classification; grouping unlabelled service centres; predicting missing text tokens; learning actions in a simulator.

**Check:** Why is a cluster not necessarily a natural category? Why can reward design be difficult?

---

## Lesson 4. Types of machine learning tasks

**Source basis:** [James et al. (2023)](references.md#james-2023).


**Objectives:** Distinguish regression, classification, ranking, clustering and generation by their outputs and evaluation needs.

- **Regression** predicts a number, such as demand, travel time or energy use. MAE is in the original unit; RMSE penalises large errors more strongly.
- **Classification** predicts a category, such as urgent / routine. Accuracy is the proportion correct. Precision asks how many predicted positives were correct; recall asks how many actual positives were found. Accuracy can be misleading when classes are imbalanced.
- **Ranking** orders candidates by relevance or priority. Relative order matters; precision at k and normalized discounted cumulative gain are examples of ranking metrics.
- **Clustering** groups observations by a definition of similarity. Results depend on features, scaling, distance and algorithm assumptions.
- **Generation** produces new content, such as text, image, audio or structured data. Fluency is not factual correctness. Evaluation may include usefulness, factuality, diversity, safety and provenance.

~~~mermaid
flowchart TB
 A[Problem and input data] --> B{What output is needed?}
 B -->|Number| C[Regression]
 B -->|Category| D[Classification]
 B -->|Ordered list| E[Ranking]
 B -->|Groups without labels| F[Clustering]
 B -->|New content| G[Generation]
~~~

Before choosing an algorithm, define the unit of analysis, input available at prediction time, exact output, prediction time, intended user, error costs and evaluation method.

Examples: number of calls next week is regression; sorting requests into predefined queues is classification; prioritising requests for review is ranking; finding groups of similar districts is clustering; drafting a public information notice is generation followed by human verification.

### Worked example

Consider five questions: "How many requests will arrive?" needs a number, so it is regression. "Will this request be urgent?" needs one of two labels, so it is classification. "Which five requests should staff review first?" needs an ordered list, so it is ranking. "Which sites have similar service patterns?" asks for unlabelled groups, so it is clustering. "Draft a reminder message" asks for new content, so it is generation.

The output you need determines the task. Naming the algorithm first can lead to solving the wrong problem.

**Activity:** Write five problem statements and map each to an output type. For two, explain the harm caused by an incorrect output.

**Check:** Why does generated text need verification? Why is clustering not the same as classification?

---

## Lesson 5. The machine learning lifecycle

**Source basis:** [James et al. (2023)](references.md#james-2023); [NIST AI RMF (2023)](references.md#nist-ai-rmf-2023).


**Objectives:** Describe the lifecycle and explain why deployment does not end the work.

1. **Frame the decision.** Who acts? What happens without a model? Who benefits and who bears error costs? Can a prediction change the decision?
2. **Govern and acquire data.** Record source, collection method, coverage, period, licence, permissions, definitions and limitations.
3. **Inspect and prepare data.** Assess completeness, validity, representativeness, label quality and provenance.
4. **Establish a baseline.** Compare against a simple predictor or current process.
5. **Train and validate.** Fit using training data; use validation data for model selection and tuning.
6. **Evaluate.** Reserve test data for a final estimate after major choices are settled.
7. **Deploy with controls.** Define human review, fallback, access control, rollback and ownership.
8. **Monitor and revise.** Track input quality, data drift, performance, latency, subgroup errors and downstream effects.

~~~mermaid
flowchart TD
 A[Frame problem] --> B[Govern data]
 B --> C[Prepare and inspect]
 C --> D[Baseline]
 D --> E[Train and validate]
 E --> F[Evaluate]
 F --> G{Meets requirements?}
 G -- No --> C
 G -- Yes --> H[Deploy with controls]
 H --> I[Monitor]
 I --> J[Review, update or retire]
 J --> A
~~~

Training data fits model parameters. Validation data informs choices. Test data remains held out for a final estimate. Random splitting may be wrong for time-dependent tasks; chronological splitting may be needed. Repeated people, sites or devices may require group-aware splitting.

Record data versions, code versions, configurations, metrics, assumptions, intended use, limitations and approvals. If a result cannot be reproduced or audited, it cannot be reliably governed.

### Worked example

A team wants a monthly demand forecast. First it defines the decision and the forecast period. Next it checks the source and whether records cover all sites. It cleans missing dates, creates a simple mean baseline, trains candidate models using earlier months, evaluates on later months, and asks a planner to review errors before any deployment. After deployment it monitors forecast error and changes in reporting coverage.

The order matters: a deployment decision should not be made before the team has checked whether the model works for the intended setting.

**Activity:** Draw the lifecycle for spare-parts forecasting. Mark a technical risk and a governance risk at every stage.

**Check:** Why should task framing precede algorithm selection? What should be monitored after deployment?

---

## Lesson 6. Data, features, targets and leakage

**Source basis:** [Domingos (2012)](references.md#domingos-2012); [James et al. (2023)](references.md#james-2023).


**Objectives:** Identify observations, features, targets, labels and data splits; detect leakage.

A dataset represents part of the world. Each row is an observation; the **unit of analysis** might be one delivery, person, facility-month, transaction or image. Each column is a variable. A **feature** is an input; the **target** is the outcome to predict. A data dictionary describes definitions, units, source, timing, allowed values and missing-value meaning.

Features must be available at prediction time. If a team predicts delivery delay at dispatch, actual arrival time cannot be used as an input. It reveals information that only becomes known after the outcome. This is **target leakage**.

Other leakage pathways include duplicate cases split across training and test; preprocessing fitted to the entire dataset before splitting; future records included in training for a forecasting task; or features derived from a target or post-outcome process.

- **Training set:** fits model parameters.
- **Validation set:** supports model comparison and tuning.
- **Test set:** held back for final evaluation.

~~~mermaid
flowchart LR
 A[All observations] --> B[Split before fitting transformations]
 B --> C[Train]
 B --> D[Validation]
 B --> E[Locked test]
 C --> F[Fit preprocessing and model]
 D --> G[Choose and tune]
 G --> H[Final model]
 H --> E
 E --> I[Final evaluation]
~~~

Fit imputation, scaling, feature selection and dimensionality reduction on training data only. Apply the learned transformation to validation and test data without refitting. A pipeline helps enforce this boundary.

Missing does not mean zero. It may mean unknown, not collected, not applicable or withheld. Missingness can differ across groups. Labels can be noisy or inconsistent; document who assigned them and what they actually represent.

### Worked example

At intake, a team wants to predict whether a referral will be completed. Available fields are referral type, intake date and distance to the service point. The target is final completion status. Final closure date is recorded after the outcome is known, so using it as an input would reveal future information. That is target leakage.

A safe feature must be available at the moment the prediction would actually be made, not merely present somewhere in the completed database.

**Activity:** Audit these proposed delivery features: planned distance, planned departure time, forecast weather, actual arrival time, reason recorded after delivery, vehicle type. Which are available at dispatch?

**Check:** Why fit a scaler after splitting? Why might a group split be needed when people contribute multiple rows?

---

## Lesson 7. Baselines, benchmarks and generalisation

**Source basis:** [Domingos (2012)](references.md#domingos-2012); [James et al. (2023)](references.md#james-2023).


**Objectives:** Explain baselines, generalisation, underfitting, overfitting and the no-free-lunch perspective.

A **baseline** is a simple reference for judging whether extra complexity adds value. Regression may use the training mean or median. Classification may predict the most frequent class. An operational baseline can be the existing human process.

A classifier with 95% accuracy may add no value if 95% of cases are in one class and a majority-class predictor achieves the same result. Always compare against a credible baseline on the same evaluation set.

**Generalisation** is performance on new examples from the relevant target setting. Training performance measures fit to training observations. Test performance estimates held-out behaviour, provided the split is sound and resembles deployment.

**Underfitting** means the model is too limited to capture useful patterns, so it performs poorly on both training and unseen data. **Overfitting** means it captures noise or quirks in the training sample, performing well there but poorly on unseen examples.

~~~mermaid
flowchart LR
 A[Too simple] --> B[Underfitting]
 B --> C[Improve useful capacity or features]
 C --> D[Generalisation]
 D --> E[Excessive complexity]
 E --> F[Overfitting]
 F --> G[Regularise, simplify or improve data]
~~~

The **no-free-lunch** perspective says no single algorithm is best for every possible task and data distribution under every criterion. Algorithms embed assumptions and trade-offs. This does not mean all algorithms are equal; it means selection should be evidence-led and context-specific.

A benchmark requires documented data, split, metric, preprocessing and baseline. Repeated tuning against a public test set turns it into a de facto validation set and weakens the final estimate.

### Worked example

Suppose training demand counts are 8, 10 and 12. Their mean is 10, so a mean baseline predicts 10 for each future week. If the held-out actual values are 11, 13 and 14, the absolute errors are 1, 3 and 4. The MAE is (1 + 3 + 4) / 3 = 2.67 kits.

A candidate model must be evaluated on the same held-out weeks. Comparing its training error with the baseline's test error would be an unfair comparison.

**Activity:** Invent a classification task with 98% of examples in one class. Calculate the majority baseline and explain why additional metrics are needed.

**Check:** What does a baseline reveal? Does no-free-lunch mean model choice is random? Why should benchmark protocols be documented?

---

## Lesson 8. Responsible machine learning

**Source basis:** [NIST AI RMF (2023)](references.md#nist-ai-rmf-2023).


**Objectives:** Identify key risks and propose practical safeguards throughout the lifecycle.

Responsibility is not a final checklist. Data collection, target selection, deployment and monitoring can create harm even when code is correct. Developers, domain experts, data stewards, decision-makers, affected communities and institutions all have roles.

**Privacy:** collect only data needed for a legitimate purpose. Confirm authority and permissions; limit access; protect data at rest and in transit; set retention periods; and never put personal or confidential records into public notebooks or repositories. Removing names does not guarantee anonymity.

**Fairness and representation:** ask who is represented, who is missing, how labels were created and whether errors differ across groups. Overall accuracy can hide unequal performance. There is no single fairness metric suitable for every context. Any use of sensitive attributes for an audit requires careful governance and legal review.

**Safety and oversight:** define when human review is required, what evidence reviewers receive, how disagreements are handled and how affected people can challenge an outcome. Oversight is meaningful only if reviewers have authority, time, training and access to evidence.

**Transparency and accountability:** document purpose, intended users, prohibited uses, data provenance, known limitations, subgroup evaluation, dependencies, accountable owner and escalation process. Explain uncertainty in language users understand.

| Risk | Example | Possible safeguard |
|---|---|---|
| Privacy | Personal records copied into public notebook | Minimise data; use synthetic examples |
| Representation | Remote facilities are under-sampled | Audit coverage and fill evidence gaps |
| Label bias | Historical decisions become target labels | Audit label meaning and validate independently |
| Automation bias | Staff accept every suggestion | Training, override, audit and review |
| Distribution shift | Policy changes demand patterns | Monitor, revalidate and define rollback |
| Security | Unauthorised access or manipulated input | Threat modelling, access controls and tests |

### Worked example

A model is proposed to automatically deny assistance to applicants with a high predicted risk. Even a technically accurate model could harm people if the data omit eligible groups, encode historical exclusion, or expose sensitive information. A responsible process checks whether the use is lawful and necessary, measures error across relevant groups, limits access, provides a human review and appeal route, and monitors outcomes.

Accuracy is evidence about prediction, not proof that an automated decision is fair, appropriate or safe.

**Activity:** Identify three groups affected by your case study model. For each, specify a potential benefit, potential harm and safeguard.

**Check:** Why does de-identification not eliminate privacy risk? What makes human oversight meaningful? Name two events that should trigger review or suspension.

**Takeaway:** A prediction is evidence to interpret, not an instruction that removes accountability from the organisation or person using it.

**References:** See the [module bibliography and lesson-to-source map](references.md) for verified publication details and topic-specific source links.

## Continue through the course

<div class="module-path-nav" markdown>

<div markdown>

<span class="path-label">COURSE ROADMAP</span>

[Start with the learning roadmap](../roadmap.md)

</div>

<div markdown>

<span class="path-label">NEXT MODULE</span>

[Module 01: Python Programming for Machine Learning](../module-01/index.md)

</div>

</div>
