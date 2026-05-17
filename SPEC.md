# SE Verification for Judicial Record Specification

Status: Working Draft Specification

This document defines the normative requirements for SE Verification of
Judicial Record (JR) systems.

The verifier checks whether a judicial accountable record system preserves
the structural distinctions required by:

- Structural Explainability (SE)
- Accountable Record (AR)
- Judicial Record (JR)

The verifier operates on exported judicial record bundles produced by
JR-conforming systems.

The verifier does not determine legal correctness, binding authority,
judicial legitimacy, or the substantive merit of any judicial reasoning.

## How to Read This Spec

Keywords MUST, MUST NOT, SHOULD, and MAY
are to be interpreted as described in RFC 2119.

This specification does not prescribe editorial structure,
terminology preference, or documentation layout beyond identifier semantics.

## Check Classes

The verifier organizes checks into the following classes:

- Structural checks: derived from SE, AR, or JR specifications
- Mapping checks: derived from AR.MAPPING.AE.SUPPORTED or AR.MAPPING.EP.SUPPORTED
  when invoked by a verification profile
- Engineering checks: required for export bundle integrity but not derived
  from formal specifications

Each check MUST declare whether it is:

- formal-result-derived
- specification-derived
- profile-derived
- engineering

A check MAY belong to more than one class, but engineering-only checks MUST be
marked explicitly.

## Identifier Semantics and Stability

Each requirement in this document is identified by a stable identifier
of the form `SVJR.*`.

Identifiers are the sole normative reference for conformance.
Textual wording MAY be clarified over time without changing meaning;
any change that alters the requirement MUST result in a new identifier.

Renaming, reordering, or relocating identifiers constitutes a semantic
change and is therefore intentionally diff-visible.

Repository paths, filenames, and section ordering are non-normative and
do not affect identifier meaning.

---

## SVJR.CHECK.AE_MAPPING_WHEN_DECLARED

The verifier MUST check AE mappings when the export bundle declares AE mapping
or when the verification profile requires AE mapping.

Failure conditions:

- an identity-bearing record declares an AE mapping that does not resolve
- an identity-bearing record declares an SE profile kind inconsistent with its
  declared AE mapping
- a required AE mapping is absent

This check derives from AR.MAPPING.AE.SUPPORTED when invoked by this profile.

## SVJR.CHECK.ATTESTATION.PRESENT

The verifier MUST check attestation records when a record type, domain profile,
or implementing system declares that attestation is required.

Failure conditions:

- a record requiring attestation has no attestation record
- an attestation record fails to identify the asserting actor
- an attestation record fails to identify the records being attested

This check derives from AR.ATTESTATION.

## SVJR.CHECK.AUTHORITY_NON_DERIVATION

The verifier MUST check that authority labels, citation records, and review
status records are not used in ways that imply correctness of the cited or
reviewed records.

Failure conditions:

- a record asserts correctness as a substrate fact
- a citation record carries fields that imply correctness of the cited
  authority
- a review status record carries fields that imply legitimacy of the
  underlying decision

This check derives from JR.COLLAPSE.PROHIBITED.

## SVJR.CHECK.CITATION_DEPENDENCY_SEPARATION

The verifier MUST check that citation records and dependency records are
maintained as distinct record types.

Failure conditions:

- a record asserts both citation and dependency without distinguishing the
  two claims
- a citation record contains fields whose meaning is dependency-bearing
- a dependency record fails to be distinguishable from a citation record

This check derives from JR.COLLAPSE.PROHIBITED and JR.CITATION.RECORD.

## SVJR.CHECK.CLAIM_HOLDING_SEPARATION

The verifier MUST check that claim records and holding records are
maintained as distinct record types.

Failure conditions:

- a record asserts both claim and holding without distinguishing the two
- a claim record carries fields whose meaning is controlling
- a holding record fails to be distinguishable from a claim record

This check derives from JR.COLLAPSE.PROHIBITED, JR.CLAIM.RECORD, and
JR.HOLDING.RECORD.

## SVJR.CHECK.COLLAPSE_PROHIBITED

The verifier MUST check that no record in the export bundle simultaneously
asserts membership in categories whose separation is required by AR or JR.

Failure conditions:

- a record asserts membership in two or more categories listed in
  AR.COLLAPSE.PROHIBITED or JR.COLLAPSE.PROHIBITED in ways that violate
  the separation requirement

This check derives from AR.COLLAPSE.PROHIBITED and JR.COLLAPSE.PROHIBITED.

## SVJR.CHECK.CONFORMANCE.AR

The verifier MUST check that the exported system declares conformance with
AR and identifies the AR version.

Failure conditions:

- no AR conformance declaration
- AR version unspecified or unrecognized

This check derives from JR.CONFORMANCE.AR.REQUIRED.

## SVJR.CHECK.CONFORMANCE.SE

The verifier MUST check that the exported system declares conformance with SE.

Failure conditions:

- no SE conformance declaration

This check derives from JR.CONFORMANCE.SE.REQUIRED and AR.CONFORMANCE.SE.REQUIRED.

## SVJR.CHECK.DEPENDENCY_NON_VALIDITY

The verifier MUST check that dependency records are not used to imply legal
validity, correctness, authority, or legitimacy.

Failure conditions:

- a dependency record asserts validity of the dependent record
- a dependency record asserts correctness of the depended-upon record
- a report treats dependency as proof of legal validity
- a dependency-risk report asserts invalidity rather than dependency risk

This check derives from AR.DEPENDENCY.RECORD, JR.DEPENDENCY.RECORD, and
JR.COLLAPSE.PROHIBITED.

## SVJR.CHECK.EP_MAPPING_WHEN_DECLARED

The verifier MUST check EP mappings when the export bundle declares EP mapping
or when the verification profile requires EP mapping.

Failure conditions:

- a dependency, graph, state, delta, or history record declares an EP mapping
  that does not resolve
- a graph or continuity record is used to imply identity persistence
- a required EP mapping is absent

This check derives from AR.MAPPING.EP.SUPPORTED when invoked by this profile.

## SVJR.CHECK.EXPLANATION_NON_AUTHORITATIVE

The verifier MUST check that explanation records are recorded as derived
views and not as authoritative substrate.

Failure conditions:

- an explanation record claims authoritative status
- an explanation record replaces the records it explains
- an explanation record is referenced as proof rather than as derived view

This check derives from AR.EXPLANATION.RECORD and JR.COLLAPSE.PROHIBITED.

## SVJR.CHECK.EXPORT_BUNDLE_INTEGRITY

The verifier MUST check that the export bundle satisfies AR.EXPORT.BUNDLE
requirements.

Failure conditions:

- missing manifest
- record references that do not resolve
- record type or count mismatch between manifest and records
- AR or JR version not declared
- missing source traces required by AR.EXPORT.BUNDLE

This check derives from AR.EXPORT.BUNDLE and includes engineering checks
required for export bundle integrity.

## SVJR.CHECK.HOLDING_CURRENT_STATUS_NON_ASSERTION

The verifier MUST check that holding records do not assert their current
controlling status in subsequent contexts as substrate facts.

Failure conditions:

- a holding record asserts that it remains controlling in later contexts
- a holding record is modified to reflect later treatment
- current treatment or authority status is stored directly on the historical
  holding record rather than through a distinct later treatment, governance,
  review, or interpretation record

This check derives from JR.HOLDING.RECORD and JR.LATER_TREATMENT.RECORD.

## SVJR.CHECK.IDENTITY_RECORD_DECLARED

The verifier MUST check that identity-bearing records are declared as such
and use stable identifiers.

Failure conditions:

- a record functions as identity-bearing without being declared as such
- an identity-bearing record uses unstable or absent identifiers

This check derives from AR.IDENTITY.RECORD.

## SVJR.CHECK.INTERPRETATION_NON_MUTATING

The verifier MUST check that interpretation records do not modify substrate
records.

Failure conditions:

- an interpretation record contains fields that overwrite substrate fields
- a substrate record contains fields that are derived from interpretation

This check derives from AR.INTERPRETATION.RECORD and AR.CONFORMANCE.IB.REQUIRED.

## SVJR.CHECK.LATER_TREATMENT_ADDITIVE

The verifier MUST check that later treatment records are recorded additively
and do not modify the treated records.

Failure conditions:

- a treated record is modified to reflect later treatment
- a later treatment record asserts erasure of the treated record
- a later treatment record fails to identify the nature of the treatment

This check derives from JR.LATER_TREATMENT.RECORD and JR.COLLAPSE.PROHIBITED.

## SVJR.CHECK.MAJORITY_CLAIM_NON_COMMITMENT

The verifier MUST check that majority opinion claims are not recorded as
system commitments.

Failure conditions:

- a claim from a majority opinion is recorded as a substrate fact rather
  than as a claim attributable to the opinion
- the implementing system treats majority claims as authoritative without
  explicit declaration of the substrate-vs-claim distinction

This check derives from JR.COLLAPSE.PROHIBITED.

## SVJR.CHECK.PROVENANCE.PRESENT

The verifier MUST check provenance records when a record type, domain profile,
or implementing system declares that provenance is required.

Failure conditions:

- a record requiring provenance has no provenance record
- a provenance record fails to identify sources or methods
- a provenance record asserts correctness or authority of the derivation

This check derives from AR.PROVENANCE.

## SVJR.CHECK.RECORD_TYPE_DECLARED

The verifier MUST check that each record in the export bundle declares its
record type.

Failure conditions:

- a record has no declared type
- a record's declared type is not recognized by AR or JR
- a record is classified into multiple types in ways violating
  AR.COLLAPSE.PROHIBITED or JR.COLLAPSE.PROHIBITED

This check derives from AR and JR record-type identifiers.

## SVJR.CHECK.REVIEW_STATUS_DECLARED

The verifier MUST check that review status records or fields are present where
required by JR or by the implementing system.

Failure conditions:

- a record requiring review status has no review status record or field
- a review status record fails to identify the record whose status is described
- a review status record is used to assert correctness, legitimacy, or authority
- a review status record is collapsed into a decision record or later treatment record

This check derives from JR.REVIEW_STATUS.RECORD and AR.REVIEW.STATUS.

## SVJR.CHECK.SOURCE_TRACEABILITY

The verifier MUST check that source-backed records reference their sources
through stable identifiers.

Failure conditions:

- a claim, citation, holding, or other source-dependent record fails to
  reference a source
- a source reference does not resolve within the bundle or to a declared
  external source
- a source record is modified in ways that reflect interpretation of its
  contents

This check derives from AR.SOURCE.RECORD and JR.SOURCE_SPAN.REFERENCE.

## SVJR.CHECK.VERSIONING

The verifier MUST check that the exported system declares versions for AR,
JR, and itself.

Failure conditions:

- AR version missing
- JR version missing
- implementing system version missing

This check derives from AR.VERSIONING and JR.VERSIONING.

## SVJR.CONFORMANCE.AR.REQUIRED

Any system claiming conformance with this verification specification MUST
also conform to the Accountable Record (AR) specification.

## SVJR.CONFORMANCE.JR.REQUIRED

Any system claiming conformance with this verification specification MUST
also conform to the Judicial Record (JR) specification.

## SVJR.CONFORMANCE.SE.REQUIRED

Any system claiming conformance with this verification specification MUST
also conform to the Structural Explainability (SE) specification.

## SVJR.DEFINITION.CORE

SE Verification for Judicial Record defines the verification profile for
judicial accountable record systems.

This profile specifies the checks the verifier performs and the structural
sources from which those checks derive.

The verifier does not determine legal correctness or substantive merit.
The verifier checks structural discipline only.

## SVJR.REPORT.STRUCTURE

The verifier MUST produce verification reports that:

- identify each check performed
- identify each record evaluated
- distinguish passing checks from failing checks
- identify the source (SE, AR, JR, or engineering) of each check
- provide trace references from failing checks to the records and identifiers
  involved

Verification reports MUST be reproducible from the export bundle.

This identifier derives from AR.VERIFICATION.TRACE.

## SVJR.SCOPE.EXCLUSIONS

This specification does not define:

- legal advice
- legal correctness
- binding authority
- judicial legitimacy
- judicial record ingestion
- court record publication
- legal research replacement
- domain record implementation
- source data hosting

These concerns are explicitly out of scope.

## SVJR.VERSIONING

The verification profile MUST define versioning rules.

Versioning:

- MUST be explicit
- MUST identify both the SVJR version and the underlying AR and JR versions
- MUST NOT allow silent or implicit change
