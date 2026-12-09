# Academic verification standard

## Purpose

This standard defines the evidence required before a technical lesson, theorem, algorithm, worked example or research claim is marked academically verified. A bibliography entry alone is not evidence that every claim in a lesson is supported.

## Unit of review

The primary unit is the **claim**: a sentence, equation, theorem statement, algorithmic guarantee, numerical example, chart interpretation or dataset assertion that could be checked independently.

Each claim receives a stable identifier and a location in the repository.

## Required claim record

| Field | Requirement |
|---|---|
| Claim ID | Stable module and lesson identifier |
| Location | File, heading and paragraph or equation |
| Claim type | Definition, theorem, derivation, algorithm, numerical result, data or asset |
| Claim text | Exact wording or a short description |
| Source | Primary or authoritative supporting source |
| Locator | Page, section, theorem, equation, API or dataset record |
| Assumptions | Conditions required for the claim to hold |
| Verification | Independent derivation, calculation, test or provenance check |
| Status | One of the controlled statuses below |
| Reviewer note | Exceptions, caveats and follow-up work |

## Controlled statuses

1. **Not reviewed:** no substantive check performed.
2. **Source identified:** a plausible source has been located, but the match and locator are not yet confirmed.
3. **Source verified:** the source and locator were checked and support the claim.
4. **Independently verified:** the mathematics, calculation, code behaviour or provenance was independently checked in addition to the source.
5. **Approved:** the evidence, assumptions, wording and instructional explanation passed review.

Do not mark a claim approved merely because a CI workflow passed. Automated tests establish only the behaviours they actually test.

## Evidence requirements by claim type

### Definitions and mathematical identities

Check the authoritative source and confirm that notation, domains and conditions agree with the lesson. If a result is derived, show the intermediate steps needed by the intended learner.

### Theorems and convergence guarantees

Record the exact theorem or proposition, assumptions and conclusion. Check objective convexity, differentiability, smoothness, constraints, step sizes, stochastic assumptions and constraint qualifications as relevant. Avoid extending a theorem beyond its stated conditions.

### Algorithm descriptions

Check update equations against the original paper or authoritative algorithm source. Define the update convention, initial state, bias correction, stopping rule and important implementation details. Library implementations may differ in update ordering and defaults.

### Numerical examples

Recalculate independently using hand arithmetic, a second implementation or a symbolic/numerical check. Record units, rounding and tolerances. Do not silently change a source example without documenting the correction.

### Code and library behaviour

Check code against the installed dependency versions and official API documentation. Record version-sensitive defaults and test edge cases. Distinguish an algorithm's theoretical properties from a particular library implementation.

### Dataset and visual assets

Record creator or publisher, original location, access date, licence, permitted use, attribution and transformations. Do not place personal or beneficiary records in public teaching materials.

## Repository registers\n\nMaintain the [claim verification register](CLAIM_VERIFICATION_REGISTER.csv), [dataset provenance register](DATASET_PROVENANCE_REGISTER.csv) and [visual asset licence register](VISUAL_ASSET_LICENCE_REGISTER.csv) alongside the lesson files. Each row must describe actual repository content and its current evidence status. Do not mark a planned dataset or unreviewed asset as verified.\n\n## Review workflow

1. Identify the claims in the lesson.
2. Locate primary research or authoritative reference material.
3. Confirm the exact locator and relevant assumptions.
4. Check mathematical statements and worked calculations independently.
5. Check code and APIs against the repository's locked environment.
6. Verify dataset provenance and visual-asset rights.
7. Update the claim register with evidence and status.
8. Review the beginner-facing explanation separately.
9. Resolve review comments and re-run affected tests and notebooks.
10. Mark approved only when evidence supports the exact claim.

## Release rule

The module development standard governs whether a module can be called a published teaching package. The academic verification standard adds traceability and independent evidence. If a claim remains unresolved, qualify or remove it; do not invent a citation or imply that verification has occurred.
