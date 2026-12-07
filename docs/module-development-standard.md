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

```markdown
# Lesson N: [Concept]

## Learning objectives
By the end of this lesson, you can...

## Why this matters
Describe the decision or practical problem.

## Concept and intuition
Explain the idea, define terminology and state assumptions.

## Formal treatment
Derive the relevant equation or algorithm and define each symbol.

## Worked example
Show the steps, intermediate calculations and interpretation.

## Guided practice
Give the learner a task, starter code or structured prompts.

## Knowledge check
Ask questions that test understanding. Link to the answer key.

## Application and reflection
Connect the lesson to the case study or capstone.

## Further study
Link the next lesson, notebook and references.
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


## Beginner-first explanation requirement

A learner with no prior exposure to the topic must be able to answer **what is it, why do we need it, where does it come from, how does it work, how do I recognise it, and how do I use or check it?** A definition or formula alone is not a complete explanation.

For every new concept, the author must:

1. Start with a familiar situation or concrete question before introducing specialist vocabulary.
2. Define the concept in plain language, then give its formal definition.
3. Explain the origin or derivation of the rule, formula or algorithm. If a full proof is beyond the lesson, explain the key reasoning and assumptions.
4. Define every symbol immediately, including units, shapes and valid input ranges where relevant.
5. Work through a numerical example line by line, showing substitutions, intermediate results and interpretation.
6. Explain how to recognise the concept in an equation, dataset, graph, code or real problem. Include common look-alikes and misconceptions.
7. Explain what changes when an input, parameter or assumption changes.
8. Connect the concept to the machine-learning task or decision it supports.
9. Use a labelled visual when it improves understanding: diagram for relationships or process, chart for numerical behaviour, table for comparison, or annotated code for implementation. Every visual needs a caption and a plain-text explanation.
10. End with a short learner check and worked answers or a clear link to them.

Do not write compressed topic lists such as "linear: formula; quadratic: formula" and assume that the learner already knows the terms. Explain the words before expecting the learner to use them. Use this progression: concrete intuition → vocabulary → visual → formal rule → derivation → worked example → guided practice → independent check → application.

For mathematics, show the algebraic steps between lines and state why each operation is valid. For code, explain the input data, each important operation, expected output and interpretation. For algorithms, explain the problem, assumptions, procedure, stopping condition and failure modes.
