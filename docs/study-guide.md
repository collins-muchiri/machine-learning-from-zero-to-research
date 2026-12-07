# How to study this course

## A repeatable weekly routine

1. **Preview:** Read the lesson objectives and prerequisite list.
2. **Study:** Work through the concept notes and visual explanations.
3. **Derive:** Reproduce important equations and explain each term.
4. **Code:** Run the worked example, then implement a small variation.
5. **Investigate:** Change one assumption or parameter at a time.
6. **Evaluate:** Record metrics, plots, errors and limitations.
7. **Reflect:** Write what changed in your understanding and what remains unclear.

## How to use notebooks

- Run notebooks from top to bottom in a clean environment.
- Fix random seeds when deterministic behaviour is appropriate, and document remaining sources of nondeterminism.
- Keep data acquisition separate from analysis.
- Explain important code blocks in Markdown.
- Record package versions and dataset provenance.
- Do not silently overwrite raw data.
- Keep credentials and private data out of notebooks and Git history.

## Mathematics practice

Do not memorise equations without understanding their assumptions. For each important expression:

- Define every symbol.
- State the dimensions or units.
- Explain the intuition.
- Work through a numerical example.
- Identify the assumptions under which the expression is valid.
- Connect the expression to code and observable model behaviour.

## Experiment log

For each substantial experiment, record:

| Field | What to record |
|---|---|
| Question | What are you testing? |
| Hypothesis | What do you expect and why? |
| Data | Source, version, licence and split |
| Method | Model, preprocessing and configuration |
| Evaluation | Metrics and validation design |
| Result | Observations, uncertainty and errors |
| Limitations | What the experiment cannot establish |
| Reproduction | Environment, command and seed |

## Troubleshooting

When results differ from expectations, check data leakage, label quality, preprocessing, train/test contamination, class imbalance, metric choice, random seeds, numerical stability and environment versions before assuming the algorithm is at fault.


## How to learn from diagrams and charts

Use the [visual learning gallery](visual-learning-gallery.md) alongside the lesson notes. For each diagram, trace the arrows and explain why each step comes next. For each chart, read the title, axes, units, legend and data note before interpreting the pattern. Then write one evidence-based observation and one limitation. Treat teaching visuals as aids to reasoning, not as substitutes for reading the method or checking the underlying notebook.

A reliable follow-through sequence is: **read the lesson → reproduce the worked example → run the matching notebook → attempt the exercises without looking at the solution → compare your reasoning → record one unresolved question.**


## How to approach a concept you have never seen before

Do not start by memorising the formula. Use this sequence:

1. **Name the thing:** explain it in your own words.
2. **Find the problem:** identify the question it helps answer.
3. **Trace its origin:** understand the earlier idea, observation or derivation that leads to it.
4. **Read the notation:** explain every symbol and its role.
5. **Follow one example:** substitute actual numbers and calculate each intermediate step.
6. **Recognise it:** find the same idea in a graph, table, dataset, code or real situation.
7. **Change something:** alter one input or assumption and predict what should happen.
8. **Connect it:** explain how the idea is used by the next algorithm or module.
9. **Check yourself:** answer the lesson questions without looking, then compare with the worked solution.

If a lesson introduces a word or equation that you cannot explain, pause. Find its definition in the glossary or prerequisite lesson before continuing. It is better to understand one concept properly than to read ten unfamiliar formulas quickly.
