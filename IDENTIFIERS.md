# SE Verification for Judicial Record Identifiers (SVJR)

This document defines the stable requirement identifiers used by the
SE Verification for Judicial Record (SVJR) specification.

Identifiers are the sole normative reference mechanism.
Section ordering, formatting, and presentation are non-normative.

## Overview

Defines the verification identifiers for checking whether a Judicial Record (JR)
system preserves the structural distinctions required by Structural
Explainability (SE), Accountable Record (AR), and Judicial Record (JR).

SVJR verifies structural discipline only.
It does not determine legal correctness, binding authority, judicial legitimacy,
or the substantive merit of judicial reasoning.

## Identifier Semantics and Ordering

Identifiers are the sole normative reference mechanism.
Section ordering, formatting, and presentation are non-normative.

Identifiers are listed in strict alphabetical order to remove editorial
discretion and ensure deterministic placement.

## Identifier Naming Rules

All identifiers follow this pattern:

All identifiers begin with `SVJR.` and use uppercase dot-separated semantic terms.

Identifiers are:

- semantic, not positional
- stable across versions
- reusable across prose, code, reports, and verification traces
- language-agnostic
- suitable for direct mapping to verification rule names

Identifiers MUST NOT be renamed or repurposed.
New identifiers MAY be added only in a new major version of this document.

## Identifier Notes

Each identifier MUST be followed by exactly one note.

- The note MUST be expressed as a single bullet.
- The bullet text MAY wrap across lines.
- No additional bullets, sublists, or structural markers are permitted.
- Notes are explanatory only and do not introduce additional requirements.

## Canonical Identifier List (Alphabetical, with Notes)

SVJR.CHECK.AE_MAPPING_WHEN_DECLARED

- Verifies Accountable Entities mappings when required by the verification profile or
  declared by the export bundle.

SVJR.CHECK.ATTESTATION.PRESENT

- Verifies required attestation records when attestation is required by a record type,
  domain profile, or implementing system.

SVJR.CHECK.AUTHORITY_NON_DERIVATION

- Verifies that authority labels, citation records, and review status records are not
  used to imply correctness.

SVJR.CHECK.CITATION_DEPENDENCY_SEPARATION

- Verifies that citation records and dependency records remain distinct.

SVJR.CHECK.CLAIM_HOLDING_SEPARATION

- Verifies that claim records and holding records remain distinct.

SVJR.CHECK.COLLAPSE_PROHIBITED

- Verifies that records do not collapse categories whose separation is required by AR or JR.

SVJR.CHECK.CONFORMANCE.AR

- Verifies that the exported system declares conformance with AR and identifies the AR version.

SVJR.CHECK.CONFORMANCE.SE

- Verifies that the exported system declares conformance with SE.

SVJR.CHECK.DEPENDENCY_NON_VALIDITY

- Verifies that dependency records are not used to imply legal validity, correctness,
  authority, or legitimacy.

SVJR.CHECK.EP_MAPPING_WHEN_DECLARED

- Verifies Evolution Protocol mappings when required by the verification profile or
  declared by the export bundle.

SVJR.CHECK.EXPLANATION_NON_AUTHORITATIVE

- Verifies that explanation records are derived views and not authoritative substrate.

SVJR.CHECK.EXPORT_BUNDLE_INTEGRITY

- Verifies AR export bundle integrity and associated engineering requirements.

SVJR.CHECK.HOLDING_CURRENT_STATUS_NON_ASSERTION

- Verifies that holding records do not assert current controlling status in later contexts
  as substrate facts.

SVJR.CHECK.IDENTITY_RECORD_DECLARED

- Verifies that identity-bearing records are declared and use stable identifiers.

SVJR.CHECK.INTERPRETATION_NON_MUTATING

- Verifies that interpretation records do not modify substrate records.

SVJR.CHECK.LATER_TREATMENT_ADDITIVE

- Verifies that later treatment records are additive and do not modify treated records.

SVJR.CHECK.MAJORITY_CLAIM_NON_COMMITMENT

- Verifies that majority opinion claims are recorded as attributable claims rather than system commitments.

SVJR.CHECK.PROVENANCE.PRESENT

- Verifies required provenance records when provenance is required by a record type,
  domain profile, or implementing system.

SVJR.CHECK.RECORD_TYPE_DECLARED

- Verifies that each record declares a recognized record type.

SVJR.CHECK.REVIEW_STATUS_DECLARED

- Verifies required review status records or fields where required by JR or
  by the implementing system.

SVJR.CHECK.SOURCE_TRACEABILITY

- Verifies that source-backed records reference sources through stable identifiers.

SVJR.CHECK.VERSIONING

- Verifies that the exported system declares required AR, JR, and implementing-system versions.

SVJR.CONFORMANCE.AR.REQUIRED

- States that SVJR conforms to the Accountable Record specification.

SVJR.CONFORMANCE.JR.REQUIRED

- States that SVJR conforms to the Judicial Record specification.

SVJR.CONFORMANCE.SE.REQUIRED

- States that SVJR conforms to the Structural Explainability specification.

SVJR.DEFINITION.CORE

- Defines SVJR as the SE verification profile for judicial accountable record systems.

SVJR.REPORT.STRUCTURE

- Defines required structure for SVJR verification reports.

SVJR.SCOPE.EXCLUSIONS

- Defines what SVJR explicitly does not verify or determine.

SVJR.VERSIONING

- Defines versioning requirements for the SVJR verification profile.

## Cross-Artifact Consistency Rule

Each identifier in this list MUST appear:

- exactly once in SPEC.md
- exactly once in CONFORMANCE.md
- exactly once in generated requirements artifacts
- exactly once in generated conformance-check artifacts where applicable

Alphabetical order SHOULD be preserved across all artifacts.
