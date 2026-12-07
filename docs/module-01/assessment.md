# Module 01 assessment and answer key

## Part A: Multiple-choice quiz

**1. What is the main purpose of a virtual environment?**

A. Encrypt source code  
B. Isolate a project's Python dependencies  
C. Replace the Python interpreter  
D. Convert notebooks into scripts

**2. Which object is mutable?**

A. Tuple  
B. String  
C. List  
D. Integer

**3. What does a Python function's \`return\` statement do?**

A. Prints a value to the screen  
B. Sends a value back to the caller  
C. Saves a value to a file  
D. Installs a package

**4. Which construct closes a file reliably even if an exception occurs?**

A. \`with\` context manager  
B. \`print\`  
C. \`assert\`  
D. \`for\` loop

**5. What is the shape of a NumPy array containing 20 rows and 4 columns?**

A. \`(4, 20)\`  
B. \`(20, 4)\`  
C. \`(80,)\`  
D. \`(20,)\`

**6. For a matrix with observations in rows, what does \`array.mean(axis=0)\` calculate?**

A. Mean of each row  
B. Mean of each column  
C. Overall maximum  
D. Matrix transpose

**7. Which pandas expression selects rows where quantity is negative?**

A. \`df["quantity"] < 0\`  
B. \`df.loc["quantity"]\`  
C. \`df.drop("quantity")\`  
D. \`df.mean(axis=0)\`

**8. Which chart is most suitable for inspecting the distribution of a continuous variable?**

A. Histogram  
B. Network diagram  
C. Pie chart  
D. Gantt chart

**9. What should a useful unit test verify?**

A. Only that the Python file exists  
B. Expected output and relevant failure behaviour  
C. That the function prints something  
D. The colour of a notebook cell

**10. Why should raw data generally be preserved during a quality audit?**

A. So errors remain hidden  
B. So changes are traceable and the source remains available  
C. So no tests are needed  
D. So all missing values can be converted to zero

## Part B: Short response

**11.** Explain why installing a package in one environment may not make it available to a notebook using another kernel.

**12.** Compare a list, tuple, dictionary and set. Give one appropriate use for each.

**13.** Explain the difference between a NumPy vector operation and a Python loop. Give one benefit and one potential pitfall of vectorisation.

**14.** A pandas table contains repeated site-week records. Explain why you should define a duplicate key before deleting records.

**15.** Explain why a missing value should not automatically be replaced with zero.

## Part C: Practical assessment

Build a small Python data-quality audit for a supplied or synthetic CSV. It must validate required columns, profile missingness, identify duplicate keys, apply at least two numeric range checks, check allowed categories and export a machine-readable report. Include at least six automated tests, including invalid input cases.

## Part A answers

| Question | Answer | Rationale |
|---:|---|---|
| 1 | B | Environments isolate dependencies per project |
| 2 | C | Lists can be modified after creation |
| 3 | B | Return makes a result available to the caller |
| 4 | A | The context manager handles resource cleanup |
| 5 | B | Shape is rows followed by columns |
| 6 | B | Axis 0 reduces rows, leaving one result per column |
| 7 | A | The comparison returns a Boolean mask |
| 8 | A | Histograms display numeric distributions |
| 9 | B | Tests should verify behaviour, including failures |
| 10 | B | Raw preservation supports provenance and auditability |

## Part B indicative answers

**11.** A package is installed into a particular interpreter environment. A notebook kernel may point to a different interpreter. Check \`sys.executable\` in the notebook and install the package into that environment or select the correct kernel.

**12.** List: ordered mutable sequence; tuple: fixed ordered record; dictionary: key-value mapping; set: unique collection and membership test.

**13.** Vectorisation applies operations to whole arrays and often uses efficient compiled routines. It can make code clearer and faster. Shape/broadcasting errors and unexpected views or dtypes can produce incorrect results.

**14.** Multiple reports may be valid revisions or separate events. A duplicate definition must reflect the real-world entity and event, such as one site-week. Deleting rows before defining that rule can remove legitimate records.

**15.** Zero is a real numeric value. Missing may mean unknown, not collected, not applicable or withheld. Imputation requires understanding the mechanism and purpose.

## Practical marking rubric: 100 points

| Criterion | Points | Strong evidence |
|---|---:|---|
| Environment and reproducibility | 10 | Dependencies and setup instructions work |
| Python design and readability | 15 | Functions have clear interfaces and documentation |
| Schema and type validation | 10 | Required fields and expected types are checked |
| Completeness and uniqueness | 15 | Missingness and key duplicates are quantified |
| Validity and consistency rules | 15 | Ranges and categories are configurable and tested |
| Visual analysis and interpretation | 10 | Charts are labelled and findings are interpreted carefully |
| Automated testing and error handling | 15 | Normal, boundary and invalid cases are tested |
| Reporting and provenance | 10 | Machine-readable output and limitations are documented |

**Grade bands:** 85–100 excellent and reproducible; 70–84 sound with minor gaps; 50–69 partial with important weaknesses; below 50 requires substantial revision.

## Teacher feedback prompts

- Can another learner reproduce the environment?
- Are the validation thresholds justified by the data contract?
- Does the report distinguish findings from assumptions?
- Does code preserve raw input and explain transformations?
- Do tests verify both positive and negative paths?
