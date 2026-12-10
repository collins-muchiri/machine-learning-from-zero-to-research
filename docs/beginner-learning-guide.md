# Beginner learning guide

This guide is for learners who are new to mathematics, programming and machine learning. You do not need to understand every formula before beginning. The course introduces the foundations in sequence. Your task is to understand one idea, follow one example, try one variation and then move forward.

## Start at the beginning

Study the published modules in this order. Each module prepares you for the next one.

| Order | Module | What you learn in plain language |
|---:|---|---|
| 1 | [00. Introduction to Machine Learning](module-00/index.md) | What machine learning is, what problems it can solve and how to judge its results |
| 2 | [01. Python Programming](module-01/index.md) | How to give instructions to a computer and work with data |
| 3 | [02. Linear Algebra](module-02/index.md) | How numbers, lists of numbers and tables of numbers represent data and model operations |
| 4 | [03. Calculus and Optimisation](module-03/index.md) | How quantities change and how a model can adjust its parameters to reduce error |
| 5 | [04. Probability and Statistics](module-04/index.md) | How to describe uncertainty and learn from a sample of observations |
| 6 | [05. Data Science and Scientific Computing](module-05/index.md) | How to obtain, check, prepare, analyse and explain data |
| 7 | [06. Supervised Learning](module-06/index.md) | How to learn from examples that have known answers |
| 8 | [07. Model Evaluation and Validation](module-07/index.md) | How to test whether a model is likely to work on new data |
| 9 | [08. Unsupervised Learning](module-08/index.md) | How to explore groups, patterns and unusual observations when no target answer is supplied |
| 10 | [09. Ensemble Learning](module-09/index.md) | How to combine many models — bagging, random forests, boosting and stacking — to make better decisions than any single model |
| 11 | [10. Advanced Statistical and Probabilistic Learning](module-10/index.md) | How to quantify uncertainty: likelihoods, Bayesian updating, calibration and prediction intervals |
| 12 | [11. Advanced Optimisation](module-11/index.md) | How optimisation algorithms adjust model parameters and handle difficult objectives |
| 13 | [12. Feature Engineering and Representation Learning](module-12/index.md) | How to prepare useful features and build leakage-safe representations |
| 14 | [13. Causal Machine Learning](module-13/index.md) | How to distinguish association from causal effects and evaluate interventions carefully |
| 15 | [14. Neural Network Foundations](module-14/index.md) | How neurons, layers and backpropagation combine to learn nonlinear patterns |

Modules 15–28 remain future curriculum outlines. Check the [development status](curriculum/development-status.md) before moving beyond Module 14.

## How to read a mathematical expression

A formula is a compact way of writing a relationship. It is not a magic instruction. Read it from left to right, identify each symbol, then substitute simple values.

\[
f(x)=2x+3
\]

Read it as: "The function named \(f\) takes an input \(x\), doubles it, and adds 3."

| Part | Meaning |
|---|---|
| \(f\) | The name of the rule |
| \(x\) | The input value |
| \(f(x)\) | The output produced by the rule for input \(x\) |
| \(2\) | The coefficient: multiply the input by 2 |
| \(+\) | Add the next quantity |
| \(3\) | A constant: add 3 regardless of the input |

To calculate the output for \(x=4\):

1. Replace every \(x\) with 4: \(f(4)=2(4)+3\).
2. Multiply first: \(2(4)=8\).
3. Add 3: \(8+3=11\).
4. State the meaning: when the input is 4, the output is 11.

Do not skip the substitution and calculation steps when you are learning a new formula.

## Symbols you will see often

| Symbol or notation | How to read it | What it usually means |
|---|---|---|
| \(=\) | equals | The two sides have the same value |
| \(\neq\) | is not equal to | The two sides have different values |
| \(+\), \(-\), \(\times\), \(/\) | add, subtract, multiply, divide | Arithmetic operations |
| \(x^2\) | x squared | \(x\) multiplied by itself |
| \(2^x\) | two to the power x | 2 multiplied by itself x times when x is a positive whole number |
| \(f(x)\) | f of x | Output of function f at input x |
| \(f'(x)\) | f prime of x | Derivative: instantaneous rate of change of f with respect to x |
| \(\Delta x\) | delta x | A change in x |
| \(\sum\) | sum | Add a sequence of values |
| \(\frac{a}{b}\) | a divided by b | A ratio or fraction |
| \(\sqrt{x}\) | square root of x | A value which, when squared, gives x |
| \(\partial\) | partial derivative symbol | Rate of change with respect to one input while other inputs are held fixed |
| \(\nabla\) | gradient symbol | Vector containing partial derivatives of a function |
| \(\theta\) | theta | A parameter, often a model value that is adjusted during training |
| \(\hat y\) | y hat | A model's predicted value; y without a hat is often the observed value |
| \(P(A)\) | probability of A | Chance assigned to event A |
| \(P(A\mid B)\) | probability of A given B | Chance of A after restricting attention to cases where B is true |
| \(X\) | capital X | Often a data matrix whose rows are observations and columns are features |
| \(Xw\) | X multiplied by w | A set of weighted sums, often used to produce model predictions |

The exact meaning of a letter depends on the lesson. Always use the definition given near the formula rather than assuming that a letter always means the same thing.

## How to tell where a formula comes from

A formula can enter a lesson for different reasons. Ask which kind of formula you are looking at.

1. **A definition:** it gives a precise meaning to a new idea. For example, a derivative is defined using a limit of average rates of change.
2. **An algebraic result:** it is obtained by rearranging or combining earlier relationships. The lesson should show the intermediate steps.
3. **A model assumption:** it represents a proposed description of a process. For example, a constant percentage growth assumption produces an exponential expression.
4. **A quantity estimated from data:** its unknown values are calculated from observations. A model coefficient is often estimated this way.
5. **An algorithm rule:** it describes a repeated computational step. The lesson should explain why that step moves the calculation toward its objective.

A good lesson tells you which one applies. When a formula is derived, follow each line and check what algebraic operation was performed. When a formula is assumed, the lesson should explain why the assumption is reasonable and how you can check it.

## How to recognise a function or method

Do not try to memorise names alone. Look for the pattern in the equation, table, data or graph.

For example, in a table with equally spaced inputs:
- If the output increases by the same amount each time, a linear pattern may be appropriate.
- If the first differences change but the second differences are constant, a quadratic pattern may be appropriate.
- If the output is multiplied by the same factor each time, an exponential pattern may be appropriate.

These are clues, not proof. Real data contain noise, and several models may fit a small dataset. Read the [Module 03 function-family lesson](module-03/lessons.md#12-function-families-what-they-mean-and-how-to-recognise-them) for a complete explanation and graph.

## How to learn a new technical term

When a lesson introduces a term such as *gradient*, *eigenvector*, *likelihood*, *regularisation*, *calibration* or *silhouette score*:

1. Find its plain-language meaning.
2. Identify the problem it helps solve.
3. Locate the formula or procedure, if one is used.
4. Follow a small worked example from the first step to the result.
5. Explain the result in ordinary words.
6. Identify one assumption or situation where the method may not work well.

A term is not understood merely because you can repeat its definition. You should be able to recognise it in a new example and explain why it is being used.

## How to read the Python examples

Read code in the same way you read a recipe: identify the inputs, the operation and the result.

| Code idea | Plain-language meaning |
|---|---|
| **name = value** | Store a value under a name |
| **function_name(...)** | Run a named procedure and pass it the values inside the brackets |
| **return result** | Send a calculated result back to the code that called the function |
| **if condition:** | Run a block only when a condition is true |
| **for item in items:** | Repeat a block for each item in a collection |
| **import numpy as np** | Make a library available and give it a shorter name |
| **array.shape** | Show the number of elements along each axis |
| **df["column"]** | Select a column from a pandas DataFrame |

Python uses **=** for assignment and **==** for comparison. These are different operations. Run each code block, inspect the output and change one input at a time. Do not copy a long code block without checking what its variables contain.

## A repeatable lesson routine

For every lesson:

1. **Preview:** Read the objectives and the first paragraph. Identify any prerequisite term.
2. **Understand:** Read the plain-language explanation before trying to memorise the formal definition.
3. **Trace:** Write down the meaning of every symbol, variable, unit and input.
4. **Follow:** Work through the example line by line. Do the arithmetic yourself.
5. **Recognise:** Look for the same idea in an equation, table, chart or code block.
6. **Practise:** Complete the activity without copying the worked answer.
7. **Check:** Try the knowledge-check questions, then consult the linked solutions.
8. **Apply:** Change one value, assumption or parameter and explain what changed.
9. **Reflect:** Write one sentence about what you understand and one question that remains.

If an explanation uses a term before defining it, pause and consult the earlier module or the linked reference. The aim is understanding, not speed.

## What to do when you are stuck

- If the algebra is unclear, write one line at a time and check the arithmetic with small numbers.
- If an equation is unclear, list each symbol and its meaning before substituting values.
- If a graph is unclear, read the title, axes, units and labels before describing its shape.
- If code fails, read the error message, identify the line, inspect the input types and reproduce the issue with the smallest example.
- If a model result is surprising, check the data, assumptions, preprocessing and evaluation design before blaming the algorithm.

Use the [study guide](study-guide.md), [visual learning gallery](visual-learning-gallery.md) and each module's worked-example and solution pages as companions, not replacements for the lesson itself.


## Continuing into deep learning

After Module 14, study [Module 15: Computer Vision](module-15/index.md) and [Module 16: Sequence Models and NLP](module-16/index.md) when their review release is published. Use their NumPy-first notebooks before adding optional GPU frameworks.
