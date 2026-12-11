# Module 17 capstone: A reproducible generative-model comparison

## Project brief

Compare two generative modelling approaches on a governed synthetic dataset. Explain the target distribution, justify the architectures, implement or inspect their mathematical components, evaluate generated samples and document whether the results are suitable for the stated simulation purpose.

The minimum viable project can compare a categorical autoregressive model with a simple independent-sampling baseline, or compare a synthetic Gaussian generator with a flow transformation. Advanced learners may add a small VAE, GAN or diffusion denoiser using an optional framework, but a large pretrained model is not required.

## Required stages

### 1. Define the use case and target
State what is being generated, who will use it, what decisions it may support and what errors would matter. Write the target distribution explicitly, such as p(x), p(x_1:T) or p(x|c).

### 2. Data rights and provenance
Use synthetic data created by documented code or data with explicit permission. Record source, owner, licence or approval, transformations, sensitive fields, retention, release permissions and known exclusions. Do not infer permission from public availability.

### 3. Split and baseline
Create train, validation and held-out test partitions before fitting. Group related sequences, near-duplicates or scenario variants so they cannot leak across partitions. Establish a transparent baseline.

### 4. Model and objective
Describe the architecture, probability assumptions, loss, optimiser, parameterisation, sampling procedure and hyperparameters. Explain why this family fits the data type and task. Distinguish a component demonstration from an end-to-end trained model.

### 5. Reproducible experiment
Record repository commit, environment, framework versions, dataset manifest, seeds, hardware, training configuration, checkpoint hash and sample-generation settings. Use multiple seeds and a fixed evaluation sample count.

### 6. Evaluation and failure analysis
Assess fidelity, diversity and coverage separately. Include likelihood where it is valid, sample-based metrics with a declared feature space, visual inspection and a comparison with the baseline. Review rare modes, invalid outputs, conditional mismatch and possible memorisation.

### 7. Responsible-use decision
Assess privacy, consent, copyright and licence compatibility, memorisation, misuse, output disclosure, human review, incidents and stop-use authority. State a clear release decision: approved for the narrow simulation, restricted, or not approved.

## Deliverables

Executable notebooks or scripts, tests, environment and model configuration, data manifest, split definition, baseline comparison, generated sample set, metric report, sample review, failure analysis, model card, provenance record and a 1,500–2,000-word technical report.

## Acceptance criteria

- [ ] Target distribution and task are explicit.
- [ ] Data provenance and permission are documented.
- [ ] Related examples are grouped before the split.
- [ ] A simple baseline is included.
- [ ] Architecture and objective assumptions are explained.
- [ ] Sampling settings and seeds are recorded.
- [ ] At least five independent seeds are evaluated where feasible.
- [ ] Fidelity, diversity and coverage are discussed separately.
- [ ] Metric definitions, sample count and feature space are reported.
- [ ] Potential memorisation and training-data leakage are assessed.
- [ ] Generated examples are clearly labelled and not represented as observations.
- [ ] Human oversight and a stop-use procedure are documented.
- [ ] Limitations and a defensible release decision are included.

## Suggested submission

~~~text
generative-model-comparison/
├── README.md
├── data/
│   ├── manifest.md
│   └── split-definition.md
├── configs/
│   └── experiment.yaml
├── notebooks/
├── src/
├── tests/
└── reports/
    ├── model-comparison.md
    ├── evaluation-and-failures.md
    ├── model-card.md
    └── responsible-use.md
~~~
