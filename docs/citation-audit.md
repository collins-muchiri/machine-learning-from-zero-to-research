# Source-by-source citation audit

**Audit date:** 7 December 2026  
**Scope:** Published teaching packages in Modules 00–10  
**Audit phase:** First-pass bibliographic verification and lesson-level source mapping, with a second-pass version-traceability check on 9 December 2026

## Executive result

The first pass covers all 11 published modules and their **123 lessons**. Each lesson now has a source-basis note and a module-specific reference page. The 11 module reference pages contain **47 reference entries** across scholarly books, primary research papers, and official project or institutional documentation.

This is a source map, not a claim that every statement in every lesson has already received a paragraph-level citation. A full claim, equation, figure, dataset and code-provenance review remains open.

## Module coverage

| Module | Published lessons | Reference page | First-pass source scope | Status |
|---|---:|---|---|---|
| 00 | 8 | [References](module-00/references.md) | ML foundations, generalisation, lifecycle and responsible AI | Bibliography mapped |
| 01 | 11 | [References](module-01/references.md) | Python, NumPy, pandas, Matplotlib and pytest | Official docs mapped |
| 02 | 10 | [References](module-02/references.md) | Linear algebra, numerical linear algebra and PCA | Textbook and method sources mapped |
| 03 | 10 | [References](module-03/references.md) | Calculus, multivariable calculus and optimisation | Volume-specific calculus mapping corrected |
| 04 | 12 | [References](module-04/references.md) | Probability, inference, multiple testing and power | Statistical power source added |
| 05 | 12 | [References](module-05/references.md) | Scientific data practice and reproducible computing | Primary practice papers mapped |
| 06 | 12 | [References](module-06/references.md) | Supervised regression and classification | Textbook, official docs and SVM paper mapped |
| 07 | 12 | [References](module-07/references.md) | Validation, metrics, calibration and robustness | Official docs and research sources mapped |
| 08 | 12 | [References](module-08/references.md) | Clustering, DBSCAN, validation and PCA | Primary method and official docs mapped |
| 09 | 12 | [References](module-09/references.md) | Bagging, random forests, boosting and stacking | Foundational method papers mapped |
| 10 | 12 | [References](module-10/references.md) | Bayesian inference, scoring, calibration and conformal prediction | Primary research and textbook sources mapped |

## Method used

1. Identified the current published lesson files for Modules 00–10 from the repository's MkDocs navigation.
2. Matched lesson topics to suitable scholarly textbooks, original method papers, publisher records and official software or institutional documentation.
3. Checked bibliographic identity, authorship, year, edition or journal details and persistent identifiers against the source publisher, author page, primary proceedings page or official project documentation where available.
4. Created a bibliography page for each module, with a topic-to-source table.
5. Added a source-basis link under every published lesson heading and exposed all reference pages in the course navigation.
6. Corrected two coverage mismatches discovered during the pass: multivariable calculus now points to OpenStax Calculus Volume 3, and statistical power analysis now has a dedicated source.

## Second-pass version traceability check (9 December 2026)

The Module 01 software references were compared with the repository's committed CI dependency lock and primary project documentation. Two moving documentation aliases were replaced with versioned references where an exact versioned documentation path was verifiable:

- Matplotlib now points to its 3.11.2 documentation rather than the `stable` alias; the CI lock also pins Matplotlib 3.11.2.
- pytest now points to the 8.4.x documentation. The CI lock pins pytest 8.4.2, and the official release notes record that patch release on 3 September 2025.
- The Python reference identifies the published Python 3.12.16 documentation. The NumPy and pandas records already name the relevant versions and the CI lock pins NumPy 2.5.5 and pandas 3.1.2; their links still use the projects' current documentation routes and should be checked again when those projects publish a new documentation version.

This is a bounded documentation-version check, not a complete claim-level source verification.

## Mathematical foundations and probability/statistics audit tranche (9 December 2026)

The next source-mapping tranche covers all published lessons in Modules 02–04: 10 linear-algebra lessons, 10 calculus/optimisation lessons and 12 probability/statistics lessons.

### Work completed in this tranche

1. **Module 02, linear algebra:** expanded the bibliography to section-level links for Strang's 5th edition (vectors, dot products, matrices, rank, projections, least squares, eigenvalues, SVD, PCA and numerical conditioning), plus the specific NumPy API references used by the exercises. Added the NumPy broadcasting reference and kept the PCA review as a statistical-method source.
2. **Module 03, calculus and optimisation:** mapped single-variable calculus to OpenStax Volume 1 §§1.1–1.2, 1.5, 2.2, 2.4, 3.1, 3.3–3.4, 3.6 and 4.2–4.3/4.7; mapped multivariable calculus to OpenStax Volume 3 §§4.1–4.8. Added the Baydin et al. (2018) survey for automatic differentiation and connected gradient descent and constrained optimisation to the corresponding chapters of Boyd and Vandenberghe.
3. **Module 04, probability and statistics:** mapped the lessons to Wasserman's relevant chapters and NIST Handbook 151's distribution, MLE, p-value, confidence-interval and Bonferroni sections. Added Benjamini and Yekutieli (2001) alongside Benjamini and Hochberg (1995) so the FDR source map distinguishes independence from dependent-test results.
4. **Mathematical and statistical wording:** repaired malformed matrix and fraction markup found in Module 02 and Module 03 lesson files. Clarified IID assumptions for the sample-mean standard error and classical CLT, the independent/common-p probability model for Beta-Binomial conjugacy, the normal-population assumption for the illustrative t interval, and the dependence assumptions for BH/BY procedures.
5. **Worked-example spot checks:** recalculated representative dot products, matrix products, least-squares and PCA quantities; derivatives, gradients, Hessian eigenvalues, Taylor approximations and gradient-descent updates; and the base-rate, Beta-Binomial, Gamma-Poisson, confidence-interval and multiple-testing examples. This was a targeted arithmetic and dimensional-consistency review, not an independent verification of every exercise and notebook result.

### Scope and limits

This tranche improves source traceability and corrects identified notation/assumption problems. It does **not** establish that every paragraph in Modules 02–04 now has a source citation placed next to each claim. Exact page-level locators, full proof and derivation checks, every exercise and notebook output, code provenance, dataset terms and the rights register for figures and diagrams remain part of the full editorial audit.

The reference count for the repository's first-pass map was 47. The three new module-specific records added in this tranche bring the mapped bibliography to 51 entries. Treat that as a count of bibliography records, not a measure of citation completeness.

## Priority follow-up work

The following work remains necessary before calling the citation audit complete.

### 1. Claim-level citations

Review each lesson paragraph for definitions, non-trivial factual claims, assumptions, named theorems and algorithmic guarantees. Place a citation immediately after the exact claim it supports. When possible, record chapter, section, equation, figure or page numbers. The current lesson-level source notes are a navigation aid, not a substitute for paragraph-level citations.

### 2. Mathematical derivations and worked examples

Check every displayed equation, derivation and worked numerical example for correctness and traceability. Identify whether each derivation is original course exposition or adapted from a source. Cite the underlying theorem or method where applicable. Recompute numerical examples independently.

### 3. Figures, diagrams and visual assets

Create an asset register for every non-original chart, image, diagram, icon or adapted visual. Record its creator, source URL, licence, required attribution, modifications and repository path. Remove or replace assets where rights cannot be established. Do not assume that an image found online is licensed for reuse.

### 4. Datasets and case studies

For every external dataset, record the provider, title, version, retrieval date, terms and licence, source URL or identifier, checksum where practical, and all transformations. Distinguish synthetic examples from real observations. Dataset terms must be checked individually; a public download does not imply unrestricted reuse.

### 5. Notebooks and code

Review imports, copied snippets, reusable algorithms, code templates, pretrained models and external APIs. Record the originating project, release or commit, licence and any modifications. Link important library calls to version-appropriate official documentation. Do not infer source ownership from similarity alone.

### 6. Version and policy maintenance

The reference entries that identify software documentation use the versions checked on 7 December 2026, with the Module 01 version traceability update dated 9 December 2026. Recheck version-sensitive API links when requirements change. The NIST AI RMF citation names version 1.0 (2023) explicitly; do not treat it as an unversioned or permanently current policy statement. OpenStax Calculus Volume 3 is licensed CC BY-NC-SA 4.0; the course links to the source and does not reproduce that book's content.

## Acceptance checklist for final audit closure

- [ ] Every non-trivial factual claim has a nearby, relevant citation.
- [ ] Every equation and named method has a valid source or is identified as an original derivation.
- [ ] Each worked example has been independently recalculated.
- [ ] Every external figure or visual has a verified rights and attribution record.
- [ ] Every dataset has an individual provenance and licence record.
- [ ] Reused code, packages, model weights and APIs have versioned source notes.
- [ ] All DOI, publisher, documentation and dataset links resolve.
- [ ] References have consistent bibliographic details and no invented metadata.
- [ ] MkDocs strict build and relevant automated tests pass after citation edits.

## Related guidance

Use the [source citation and attribution standard](source-attribution.md) for the citation format and minimum evidence requirements. Use the [research reproduction protocol](reproduction-protocol.md) for experiment provenance and replication claims.
