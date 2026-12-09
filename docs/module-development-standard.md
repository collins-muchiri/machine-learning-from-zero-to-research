# Teaching module development standard

A module is a teaching experience, not a list of topics. A learner must be able to understand the ideas, follow a worked method, practise independently, check their understanding and produce evidence of competence without needing an instructor to invent missing materials.

## Definition of a published teaching module

A module may be labelled **Teaching package published** only when the required items below are present and linked from its module landing page.

| Component | Minimum requirement |
|---|---|
| Module landing page | Purpose, audience, prerequisites, measurable outcomes, estimated effort, tools, learning sequence and completion criteria |
| Lesson guide | Every lesson has objectives, an explanation, intuition or a visual, a worked example, a guided activity and a knowledge check |
| Worked examples | At least three complete examples, with reasoning and intermediate steps rather than final answers only |
| Practice and solutions | Exercises at more than one difficulty level, answer key or worked solutions, and reflection prompts |
| Practical laboratory | At least two guided labs or notebooks with setup instructions, tasks, expected outputs and interpretation questions |
| Data and resources | Dataset or data-generation instructions, data dictionary, provenance, licence and privacy notes where applicable |
| Applied case study | A realistic problem, stakeholder context, constraints, investigation prompts and expected deliverables |
| Assessment | Knowledge and practical assessment, marking rubric, performance levels and feedback guidance |
| Capstone | A portfolio-ready project with acceptance criteria, reproducibility requirements and a clear submission structure |
| References | Credible textbooks, papers and official technical documentation, with links and access dates where appropriate |
| Website integration | Working navigation, cross-links, readable mathematics, accessible diagrams, code-copy support and a clear next step |
| Quality assurance | Strict documentation build, passing unit tests and successful execution of every notebook included in the module |

A module can be useful before every optional enhancement is ready, but its status must say exactly what exists. Do not describe an outline as a complete course module.

## Standard lesson structure

Use this structure for every lesson. A short lesson may combine sections, but it must still teach, demonstrate, practise and check.

1. **Learning objectives:** specific actions the learner can demonstrate.
2. **Why this matters:** a decision, question or practical problem where the concept is useful.
3. **Concept and intuition:** plain-language explanation, terminology, assumptions and limitations.
4. **Formal treatment:** equations, derivations, diagrams or algorithm steps where relevant. Define every symbol.
5. **Worked example:** show the complete reasoning, not only the final answer.
6. **Guided practice:** a task the learner completes, with starter code or structured prompts where useful.
7. **Knowledge check:** short questions that reveal misconceptions. Provide answers or link to a solution page.
8. **Application and reflection:** connect the concept to a case study, operational decision or research question.
9. **Further study:** references and the next lesson or lab.



## Beginner-first explanation standard

A lesson is not beginner-friendly merely because it contains a definition and an equation. A first-time learner should be able to explain what is happening and why without guessing what an unexplained symbol or step means.

For every new concept, teach the following sequence. Short lessons may combine headings, but they must cover the questions.

1. **What is it?** Give a plain-language definition before specialist vocabulary.
2. **Why do we need it?** Identify the question, problem or limitation that led to the concept.
3. **Where does it come from?** State whether the expression is a definition, an algebraic derivation, a modelling assumption, an empirical estimate or an algorithm rule. Do not present an assumption as a mathematical fact.
4. **How does it work?** Explain the operations or reasoning in the order they happen. Do not skip an algebraic step that a beginner would need to reproduce.
5. **How do I recognise it?** Give visible clues in an equation, data table, graph, output or code. Explain at least one common look-alike or misconception where useful.
6. **When is it useful, and when is it not?** State the conditions, assumptions and main limitations.
7. **Can I follow a complete example?** Substitute actual values, show intermediate calculations or code output, and explain the result in ordinary words with units where relevant.
8. **Can I try it myself?** Include a guided task and knowledge check. Provide a worked answer on the same page, in a collapsible answer, or through a clearly labelled solution link.

### Formula and notation requirements

Every formula introduced to learners must:

- Be introduced in words before it is shown.
- Define every symbol, subscript, superscript, parameter and unit close to the formula.
- Explain the meaning of the left-hand side and right-hand side.
- Explain the source of the formula. If it is derived, show the intermediate steps. If it is a definition or modelling assumption, say so explicitly.
- Be followed by a small numerical example with all substitutions visible.
- Be interpreted in the context of the problem. Explain what the result means, not only what number was calculated.
- Include domain, shape, sign or other restrictions that affect whether the expression is valid.

A statement such as "using matrix differentiation" or "by Bayes' theorem" is not a derivation for a beginner. Briefly show the important intermediate step, then link to the deeper derivation if it is outside the lesson's scope.

### Code and algorithm requirements

For a new code pattern or algorithm:

- Explain what each input represents and what output should be produced.
- Walk through one small input by hand before or alongside the code.
- Explain unfamiliar syntax, function arguments, array shapes and important intermediate values.
- Show the expected output or describe it precisely.
- Explain why the code implements the mathematical or conceptual rule.
- Include a common error or edge case so the learner can recognise when the method is being misused.

### Vocabulary and visual requirements

- Define specialist vocabulary when first introduced. Avoid using a new technical word to explain another new technical word without an explanation.
- Expand acronyms at first use.
- Use one consistent example through a lesson where possible, then show how the idea transfers to another setting.
- Use a diagram when the learner needs to see a sequence, dependency or structure. Use a chart when the learner needs to see values, distributions, change or comparisons.
- A caption must tell the learner what to notice. A visual must never replace the written explanation or the reasoning steps.

### Beginner acceptance test

A learner who has completed the stated prerequisites should be able to answer these questions after reading a lesson:

- Can I describe the concept without repeating the formal definition?
- Can I explain why it is useful?
- Can I identify where the formula or method comes from?
- Can I define every symbol and reproduce the worked calculation?
- Can I recognise a suitable example and a common misuse?
- Can I explain what the result means in this context?

If any answer is no, the lesson needs more teaching before it is considered complete.

## Practical laboratory standard

Each lab must state its learning outcomes, prerequisites, estimated time, environment setup, input data, task sequence, expected outputs and interpretation questions. Notebooks should run from a clean kernel in documented order. Avoid dependence on private files, unlicensed datasets, hidden network calls or undocumented local paths.

When a module includes reusable code, separate implementation from demonstration, validate inputs, document public functions and add unit tests for normal cases and important failure conditions.

## Assessment standard

Assess both understanding and application. Include a rubric with observable criteria, point weights and descriptions of proficient work. Learners must be able to distinguish a technically correct result from a defensible interpretation. Assess assumptions, limitations, reproducibility, ethical use and communication where relevant.

## Website and release standard

- Give each published module a landing page and a visible lesson sequence.
- Link every lesson to relevant examples, labs, exercises and the assessment.
- Provide previous/next navigation or an equivalent clear route through the module.
- Use accessible headings, meaningful link text, alt text for informative images and readable tables.
- Build the documentation with `mkdocs build --strict`.
- Run the module's unit tests and execute all of its notebooks from clean kernels.
- Confirm that referenced files, datasets, downloads and external resources resolve.
- Update the development-status page only after the evidence above has been checked.

## Reusable lesson page template

Use this template as a guide. Combine sections only when the learner can still find each part of the explanation.

```markdown
# Lesson N: [Concept]

## Learning objectives
State what the learner can do by the end.

## Start with the idea
Explain it in ordinary language and state why it matters.

## Terms and notation
Define specialist words, symbols, inputs, outputs and units.

## Where the idea or formula comes from
Explain whether it is a definition, derivation, assumption, estimate or algorithm rule.

## How it works
Walk through the logic or steps in order.

## Worked example
Use actual values, show every important step and interpret the result.

## How to recognise and use it
Give cues, a suitable use case, assumptions and one common mistake.

## Guided practice
Give the learner a task or starter code.

## Check your understanding
Ask questions and provide answers or link to a clearly labelled solution.

## Apply and continue
Connect to the case study, notebook, assessment and next lesson.
```

## Status vocabulary

- **Teaching package published:** required teaching components exist and release checks pass.
- **Published, improvement required:** a usable package exists, but a specific teaching or quality gap remains visible.
- **Roadmap outline only:** topics and intended outcomes are listed, but the teaching package is not yet built.
- **In review:** content is on a branch or pull request and is not yet part of the published site.

The status is an evidence statement, not a marketing label.


## Readability, accessibility and visual learning standard

Every published module and its website presentation must also satisfy these learner-interface requirements:

- Use a clear page title, short orientation paragraph, descriptive headings and a predictable sequence. Keep paragraphs focused and define specialist terms when they first appear.
- Keep the main reading column comfortable for long-form study. On small screens, prevent tables, code and diagrams from forcing horizontal page overflow.
- Use meaningful link labels and provide a clear route from each lesson to worked examples, exercises and solutions, case study, assessment, project and matching notebook.
- Provide accessible text alternatives for informative visuals. Add captions that explain what the learner should notice, identify illustrative or synthetic data and state important interpretation limits.
- Use diagrams to show relationships or process order and charts to support a defined analytical point. Do not use decorative visuals as substitutes for explanation.
- Ensure keyboard focus is visible, colour is not the only way to encode meaning, contrast remains usable in light and dark themes, and motion respects reduced-motion preferences.
- Check layouts on desktop and narrow mobile widths. Tables and equations must remain readable and navigable.
- Provide a printable reading layout and retain sufficient text information when images are unavailable.

New modules should use the shared stylesheet and visual gallery patterns rather than inventing inconsistent page layouts.

## Mathematics rendering standard

All teaching pages render formulas with MathJax v3 through
`pymdownx.arithmatex` (`generic: true`). To keep output consistent across
modules and editors, use one delimiter convention site-wide:

- Inline math: `\( ... \)` — for example, `\(y = X\beta + \varepsilon\)`.
- Display math: `\[ ... \]` on its own lines.
- Do not use `$$ ... $$` or `\begin{equation}` in new content. Legacy
  `$$` blocks in Modules 02–03 are tolerated by the MathJax configuration
  and flagged as warnings; convert them opportunistically when editing
  those files.
- Never write pseudo-LaTeX variable syntax such as `${theta}` in prose —
  it renders as literal text. Use inline math or `` `code` `` instead.
- Every formula must follow the existing rule set above: define each
  symbol near the formula, state whether it is a definition, derivation,
  assumption or algorithm rule, and pair it with a worked numeric example.

CI enforces this with `python tools/check_math.py`, which fails on
unbalanced delimiters or literal `${...}` sequences outside code fences
and warns on legacy `$$` usage. Run it locally before opening a pull
request that touches any file under `docs/`.
