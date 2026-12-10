# Module 14 assessment and marking rubric

## Assessment structure

Total: **100 points**. Proposed pass mark: 70%. Correct code without an explanation of tensor shapes, loss semantics and validation evidence is incomplete.

| Component | Points |
|---|---:|
| Neurons, layers and model architecture | 10 |
| Forward pass and tensor shapes | 15 |
| Loss functions and numerical stability | 10 |
| Backpropagation and gradient checking | 20 |
| Activations and initialisation | 10 |
| Optimisation and regularisation lab | 15 |
| Reproducible capstone | 15 |
| Communication and reflection | 5 |
| **Total** | **100%** |

## Knowledge assessment: 25 points

- **22–25:** Correct mathematical explanations, shapes and gradient reasoning.
- **18–21:** Strong understanding with small omissions.
- **13–17:** Partial understanding; several operations or assumptions remain unclear.
- **0–12:** Important concepts such as logits, loss, gradients or validation are confused.

## Practical implementation: 40 points

| Criterion | Points | Proficient evidence |
|---|---:|---|
| Data and baseline | 5 | Correct split, target and simple comparison |
| Forward pass | 8 | Correct operations, shapes and probabilities |
| Loss and gradients | 10 | Correct loss and backpropagation derivation |
| Gradient verification | 7 | Analytical gradient agrees with finite difference within a stated tolerance |
| Training implementation | 5 | Reproducible updates and history |
| Tests and edge cases | 5 | Input validation, deterministic behaviour and meaningful failure tests |

## Capstone: 30 points

| Criterion | Points | Proficient evidence |
|---|---:|---|
| Model design | 5 | Architecture justified and shapes documented |
| Comparative evaluation | 7 | Baseline, logistic model and MLP use same split |
| Training diagnostics | 6 | Curves and failure modes interpreted |
| Reproducibility | 5 | Seeds, software, hardware and settings documented |
| Responsible interpretation | 4 | Synthetic limits and deployment concerns stated |
| Communication | 3 | Findings are clear, accurate and reproducible |

## Non-compensable errors

A proficient rating is not possible if the final test set is repeatedly used for model selection; a training score is presented as generalisation; logits are confused with probabilities; gradients are described as the optimiser update; or the report omits the synthetic nature and limitations of the data.

## Feedback guidance

Identify whether the learner's main gap is mathematical, implementation, optimisation or evaluation. Ask for one concrete diagnostic (shape trace, numerical gradient, learning curve or held-out error analysis) rather than recommending a larger network by default.
