# Beginner-first guide: how to understand every module

This course takes you from foundations towards advanced machine learning. You do not need to know every technical word before you begin. You do need to build the meaning of each new idea before moving on.

## The seven questions every lesson must answer

For every new concept, ask:

1. **What is it?** Give a plain-language definition.
2. **Why do we need it?** Identify the problem it helps solve.
3. **Where does it come from?** Understand the observation, earlier concept or derivation that produces it.
4. **How does it work?** Follow the steps or operations.
5. **How do I recognise it?** Find clues in a formula, graph, table, dataset or code.
6. **How do I use it?** Complete a small example and interpret the result.
7. **What can go wrong?** State assumptions, limitations and common mistakes.

A definition or formula by itself is not enough. If you cannot answer these questions, revisit the worked example before continuing.

## How to read a mathematical expression

Consider:

$$
f(x)=2x+3
$$

Read it from the inside out:

- $x$ is the input, the value you choose or observe.
- $f$ is the name of the rule.
- $f(x)$ means the output produced when the input is $x$.
- $2x$ means multiply the input by 2.
- $+3$ means add 3 to that result.
- If $x=4$, then $f(4)=2(4)+3=11$.

A formula is a compact instruction. Translate it into words, calculate a small example, then connect it to a graph or code.

## Example: identify a linear relationship

A community project has a fixed setup cost of KES 2,000 and spends another KES 500 for every activity. Let $x$ be the number of activities and $C(x)$ the total cost.

1. The fixed amount is 2,000.
2. The variable amount is 500 for each activity, or $500x$.
3. Add the two parts: $C(x)=500x+2000$.
4. For 4 activities: $C(4)=500(4)+2000=4000$.
5. Every extra activity adds exactly KES 500. That constant rate is why this is a linear/affine relationship.

The formula was built from the situation, not selected by memorising a label.

## Function families: first recognition guide

| Family | What happens? | Recognition clue | Example |
|---|---|---|---|
| Linear/affine | Adds the same amount for each one-unit input increase | $x$ to power 1 | $2x+3$ |
| Quadratic | Contains a squared input; rate of change changes | $x^2$ term | $x^2-4x+3$ |
| Polynomial | Adds terms with whole-number powers | $x^3$, $x^2$, $x$ terms | $2x^3-x+5$ |
| Exponential | Multiplies by the same factor for each equal input step | Input is the exponent | $2^x$ |
| Logarithmic | Reverses exponentiation | Contains $\log$ or $\ln$ | $\log_2(8)=3$ |
| Multivariable | Uses more than one input | $f(x,y)$ or several features | $3x+2y+5$ |

See [Module 03, Lesson 1](module-03/lessons.md#12-function-families-what-they-are-where-they-come-from-and-how-to-recognise-them) for the full explanation, derivations and worked examples.

## What each published module is teaching you to do

| Module | Main idea | Question to keep asking |
|---|---|---|
| 00: Introduction to ML | Frame a real problem before choosing a model | What decision is being supported, and what counts as success? |
| 01: Python | Give instructions to a computer and inspect data | What goes in, what happens, and what comes out? |
| 02: Linear algebra | Represent and transform collections of numbers | What do vector and matrix dimensions mean? |
| 03: Calculus and optimisation | Measure change and choose parameters that reduce an objective | What does the slope or gradient tell me to change? |
| 04: Probability and statistics | Reason about uncertainty and evidence | What is random, what is estimated, and how uncertain is it? |
| 05: Data science and scientific computing | Investigate, prepare and communicate data | What does the data show, and what might mislead me? |
| 06: Supervised learning | Learn a prediction rule from examples with known outcomes | What is the target, what does the model learn, and how is it tested? |
| 07: Model evaluation and validation | Estimate performance on new cases | Does the test resemble the real deployment situation? |
| 08: Unsupervised learning | Explore structure when target labels are not supplied | What pattern is found, and how stable or meaningful is it? |

## How to interpret diagrams and charts

For a **flowchart**, start at the first box, follow each arrow and explain why the next step follows. For a **graph**, read the title, x-axis, y-axis, units, legend and data note before describing the pattern. For a **table**, identify what each row and column represents and compare like with like. For a **code example**, identify the input, operation and output before changing the code.

A useful chart explanation has three parts: **observation** (what is visibly happening), **interpretation** (what it means in context), and **limitation** (what the chart cannot prove).

## A reliable lesson routine

1. Read the lesson purpose and objectives.
2. Learn the new words and symbols.
3. Follow the intuition and diagram.
4. Reproduce the worked example by hand.
5. Run the matching notebook and inspect the output.
6. Change one value and predict the effect.
7. Complete the exercises without looking at the solution.
8. Explain the concept aloud or in writing as if teaching another beginner.
9. Record what is still unclear before proceeding.

## When you get stuck

Return to the prerequisite lesson or glossary. Write down the exact word, symbol or step you do not understand. Find the first line where the reasoning stops making sense. Recalculate the smallest numerical example, then compare your result with the worked solution. Do not skip an unclear foundational idea: later modules deliberately reuse earlier concepts.
