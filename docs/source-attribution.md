# Source citation and attribution standard

Use this standard for every published lesson, worked example, diagram, notebook, dataset and research project. The goal is to let a learner identify the original source, locate the exact version used and understand what has been changed.

The first-pass review of published Modules 00–10 is tracked in the [citation audit](citation-audit.md).

## 1. Cite claims where they appear

Cite material claims close to the paragraph, equation, table or figure they support. Include a **References** section at the end of each substantial lesson or project page. Do not rely on a general reading list to support a specific technical claim.

Use an author-date citation in the text, such as (Hastie, Tibshirani, & Friedman, 2009), and provide the complete reference at the end. For an organisation-authored web resource, use the organisation name and publication or update year where available. If no date is published, use n.d. and record the access date.

For a specific claim, prefer the primary research paper, original documentation or authoritative textbook over an unattributed summary. Cite the edition, chapter, section, page, equation or figure when it can be identified.

## 2. Reference formats

**Book**

> Author, A. A., & Author, B. B. (Year). *Title of book* (edition). Publisher. URL or DOI.

**Research paper**

> Author, A. A., Author, B. B., & Author, C. C. (Year). Title of paper. *Journal or Conference, volume*(issue), pages. DOI or stable URL.

**Software or documentation**

> Organisation or Author. (Year or version). *Product or documentation title* (version). URL. Accessed YYYY-MM-DD.

**Dataset**

> Provider. (Year or release date). *Dataset title* (version or identifier) [Data set]. URL. Licence: name and link. Accessed YYYY-MM-DD.

**Figure, chart or adapted visual**

> State whether the visual is original, reproduced or adapted. For adapted material, cite the source and explain the adaptation in the caption. Record the source asset and its licence.

## 3. Dataset and experiment provenance

Each project using external data must record:

- Provider, dataset title, stable URL or identifier, version and retrieval date.
- Licence, terms of use, attribution requirements and any restrictions.
- Original file names, formats, dimensions and a checksum where practical.
- Cleaning, filtering, joins, exclusions, transformations and derived variables.
- Train, validation and test split logic, random seed and leakage controls.
- Whether the data are synthetic, public, restricted or personally identifiable.

Never commit confidential or restricted records. A public download does not automatically mean unrestricted reuse.

## 4. Code, packages and model provenance

Record the source repository and commit or release for reused code. Name important package versions, model checkpoints, pretrained weights and external APIs. Explain local modifications. Preserve the licence notices required by the original project.

For experiments, link the code and configuration used to produce the result. Do not describe an experiment as reproduced unless its inputs, environment, method and outputs have been checked.

## 5. Required lesson checklist

Before publishing or materially revising a lesson, verify:

- [ ] Non-original factual and technical claims have nearby citations.
- [ ] Equations, algorithms and named methods have an authoritative source.
- [ ] References include enough details to locate the exact source.
- [ ] Dataset provenance and reuse terms are stated.
- [ ] Figures and code examples have clear ownership or attribution.
- [ ] Software versions and experiment assumptions are recorded.
- [ ] Broken links and citations have been checked.

This standard is prospective for new and revised material. Existing lessons still require a source-by-source editorial review; do not add invented citations merely to satisfy a checklist.
