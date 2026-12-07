# Module 05 exercises and solutions

Attempt the exercises before reading the solutions. Verify the computational questions using the notebooks and package functions.

## Exercise 1: Define the analytical unit

A dataset has one row per service request and a request can contain several service items. What is the unit of analysis?

**Solution:** The row-level unit is a request. If the analysis concerns individual items, a separate item-level table is needed. Do not treat a request row as an item row unless the schema and grain support that interpretation.

## Exercise 2: Data formats

Which format is a good candidate for columnar analytical storage, and which is a common portable interchange format?

**Solution:** Parquet is columnar; CSV is a portable text interchange format. The best selection depends on interoperability, schema, size and query pattern.

## Exercise 3: Provenance

A team receives a public dataset and saves a modified copy. Name four items that should be recorded.

**Solution:** Source and owner, retrieval date, licence or terms, transformation description, software or workflow version and checksum are all useful provenance fields.

## Exercise 4: Missingness

A table has 250 observations and 25 missing values in a field. Calculate the missing fraction.

**Solution:** 25/250=0.10, or 10%. This does not determine how missing values should be handled.

## Exercise 5: Duplicate keys

A request table contains two rows with the same request ID. What must be established before removing one?

**Solution:** Establish the dataset grain and business key. Confirm whether the rows are duplicate records or valid line items, then document the keep rule and number of records changed.

## Exercise 6: Join cardinality

A child table has 100 request rows and a parent site table has duplicate site IDs. What is a possible consequence of a many-to-one join?

**Solution:** The join can multiply child rows. Enforce relationship validation and resolve duplicate parent keys before trusting aggregate results.

## Exercise 7: Outliers

A delivery quantity is far larger than the other values. Should it be deleted?

**Solution:** Not automatically. Validate source records, units, data-entry rules and contextual plausibility. Flag it, investigate it and document the decision.

## Exercise 8: Grouped rate

A group requested 200 units and received 150 units. Calculate the aggregate delivery rate.

**Solution:** 150/200=0.75, or 75%. State the numerator and denominator and check how missing quantities were treated.

## Exercise 9: Vectorisation

Why should a vectorised calculation be checked against a simple reference implementation?

**Solution:** Performance improvements are useful only if the result remains correct. An independently understandable reference calculation helps validate equivalence.

## Exercise 10: Reproducibility

A notebook runs only on its author's laptop because it uses an absolute path. What should be changed?

**Solution:** Use a documented project-relative path or configurable input location, declare dependencies and provide execution instructions. Test from a clean environment.

## Exercise 11: Quality dimensions

Give one example of completeness, uniqueness, validity and referential integrity.

**Solution:** Completeness: a required date is present. Uniqueness: request IDs are not duplicated. Validity: quantity is non-negative. Referential integrity: every request site exists in the site register.

## Exercise 12: Reporting limitations

A report says one county has more requests than another. What additional information is needed before calling demand higher?

**Solution:** Consider population or eligible-service denominators, observation period, reporting completeness, service availability and differences in recording practices. Raw counts alone may not support a comparative demand claim.

## Reflection

Write a short paragraph describing how data provenance, quality checks and reproducibility strengthen the credibility of a data investigation.
