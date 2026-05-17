# Judicial Record Verification Checks

Status: Working Draft

This document catalogs the checks performed by
`se-verification-judicial-record`.

Each check derives from one or more constraints declared in
Structural Explainability (SE), Accountable Record (AR), or Judicial Record (JR).
A small number of checks are engineering checks required for export bundle
integrity.

This document is the prose companion to `index.json`, which provides the
machine-readable catalog.

## Check Organization

Checks are organized into three classes:

- **Structural checks** derive from SE, AR, or JR specifications.
- **Mapping checks** derive from AR.MAPPING.AE.SUPPORTED or
  AR.MAPPING.EP.SUPPORTED when invoked by a verification profile.
- **Engineering checks** are required for export bundle integrity but do not
  derive from formal specifications.

Each check declares its class.

## Check Identifier Pattern

Check identifiers use the form `SVJR.CHECK.<NAME>`.

Each check identifier:

- names the property being checked
- declares the upstream constraint(s) the check implements
- declares the failure conditions that produce a non-passing result
- declares the records or structures the check inspects

## Failure Reporting

Each check produces one of three outcomes:

- **pass**: the check found no failure conditions
- **fail**: the check found one or more failure conditions
- **inapplicable**: the records the check inspects are not present in the bundle

Verification reports identify the outcome of each check along with the records
involved.

---

## SVJR.CHECK.ATTESTATION.PRESENT

Class: structural

Derives from: AR.ATTESTATION

What this check inspects: attestation records and the records they attest.

Failure conditions:

- a record requiring attestation has no attestation record
- an attestation record fails to identify the asserting actor
- an attestation record fails to identify the records being attested

Notes: This check applies only to records that JR or the implementing system
declares as requiring attestation. Records that do not require attestation
produce an inapplicable outcome.

## SVJR.CHECK.AUTHORITY_NON_DERIVATION

Class: structural

Derives from: JR.COLLAPSE.PROHIBITED

What this check inspects: authority labels, citation records, and review
status records.

Failure conditions:

- a record asserts correctness as a substrate fact
- a citation record carries fields that imply correctness of the cited
  authority
- a review status record carries fields that imply legitimacy of the
  underlying decision

Notes: Authority and correctness are distinct categories. A record may
identify an authority without asserting that the authority is correct, and a
record may identify a review status without asserting that the underlying
decision is legitimate.

## SVJR.CHECK.CITATION_DEPENDENCY_SEPARATION

Class: structural

Derives from: JR.COLLAPSE.PROHIBITED, JR.CITATION.RECORD

What this check inspects: citation records and dependency records.

Failure conditions:

- a record asserts both citation and dependency without distinguishing the two
  claims
- a citation record contains fields whose meaning is dependency-bearing
- a dependency record fails to be distinguishable from a citation record

Notes: A citation records that a reference was made. A dependency records
that reliance was declared. The two are separate records and must remain
distinguishable in the bundle.

## SVJR.CHECK.CLAIM_HOLDING_SEPARATION

Class: structural

Derives from: JR.COLLAPSE.PROHIBITED, JR.CLAIM.RECORD, JR.HOLDING.RECORD

What this check inspects: claim records and holding records.

Failure conditions:

- a record asserts both claim and holding without distinguishing the two
- a claim record carries fields whose meaning is controlling
- a holding record fails to be distinguishable from a claim record

Notes: A claim is what an opinion says. A holding is what a decision decides.
The two are separate records and must remain distinguishable in the bundle.

## SVJR.CHECK.COLLAPSE_PROHIBITED

Class: structural

Derives from: AR.COLLAPSE.PROHIBITED, JR.COLLAPSE.PROHIBITED

What this check inspects: all records in the bundle.

Failure conditions:

- a record asserts membership in two or more categories listed in
  AR.COLLAPSE.PROHIBITED or JR.COLLAPSE.PROHIBITED in ways that violate the
  separation requirement

Notes: This is the general collapse check. The category-specific separation
checks above are special cases of this check; together they cover the
prohibited collapses for the judicial domain.

## SVJR.CHECK.CONFORMANCE.AR

Class: structural

Derives from: JR.CONFORMANCE.AR.REQUIRED

What this check inspects: bundle conformance declarations.

Failure conditions:

- no AR conformance declaration
- AR version unspecified or unrecognized

## SVJR.CHECK.CONFORMANCE.SE

Class: structural

Derives from: JR.CONFORMANCE.SE.REQUIRED, AR.CONFORMANCE.SE.REQUIRED

What this check inspects: bundle conformance declarations.

Failure conditions:

- no SE conformance declaration

## SVJR.CHECK.EXPLANATION_NON_AUTHORITATIVE

Class: structural

Derives from: AR.EXPLANATION.RECORD, JR.COLLAPSE.PROHIBITED

What this check inspects: explanation records and the records they explain.

Failure conditions:

- an explanation record claims authoritative status
- an explanation record replaces the records it explains
- an explanation record is referenced as proof rather than as derived view

Notes: Explanation records are derived views. They support inspection of the
records they explain; they do not become substitutes for those records.

## SVJR.CHECK.EXPORT_BUNDLE_INTEGRITY

Class: engineering

Derives from: AR.EXPORT.BUNDLE

What this check inspects: bundle structure and internal references.

Failure conditions:

- missing manifest
- record references that do not resolve
- record type or count mismatch between manifest and records
- AR or JR version not declared
- missing source traces required by AR.EXPORT.BUNDLE

Notes: This is an engineering check. It does not derive from a substantive
specification constraint; it checks whether the bundle is well-formed enough
to verify at all.

## SVJR.CHECK.IDENTITY_RECORD_DECLARED

Class: structural

Derives from: AR.IDENTITY.RECORD

What this check inspects: identity-bearing records.

Failure conditions:

- a record functions as identity-bearing without being declared as such
- an identity-bearing record uses unstable or absent identifiers

Notes: Identity-bearing records must be declared explicitly. A record that
behaves as identity-bearing without declaration fails this check even if its
behavior is otherwise consistent with identity-bearing record requirements.

## SVJR.CHECK.INTERPRETATION_NON_MUTATING

Class: structural

Derives from: AR.INTERPRETATION.RECORD, AR.CONFORMANCE.IB.REQUIRED

What this check inspects: interpretation records and the records they
interpret.

Failure conditions:

- an interpretation record contains fields that overwrite substrate fields
- a substrate record contains fields that are derived from interpretation

Notes: Interpretation attaches to substrate records without modifying them.
A substrate record whose fields reflect interpretation has had interpretation
collapsed into the substrate, which violates IB and AR.

## SVJR.CHECK.LATER_TREATMENT_ADDITIVE

Class: structural

Derives from: JR.LATER_TREATMENT.RECORD, JR.COLLAPSE.PROHIBITED

What this check inspects: later treatment records and the records they treat.

Failure conditions:

- a treated record is modified to reflect later treatment
- a later treatment record asserts erasure of the treated record
- a later treatment record fails to identify the nature of the treatment

Notes: Later treatment is additive history. The historical state of the
treated record must remain accessible after later treatment is recorded.

## SVJR.CHECK.MAJORITY_CLAIM_NON_COMMITMENT

Class: structural

Derives from: JR.COLLAPSE.PROHIBITED

What this check inspects: claim records drawn from majority opinions.

Failure conditions:

- a claim from a majority opinion is recorded as a substrate fact rather than
  as a claim attributable to the opinion
- the implementing system treats majority claims as authoritative without
  explicit declaration of the substrate-vs-claim distinction

Notes: A majority opinion's claims are claims, not system commitments. The
fact that the opinion is the majority does not convert its claims into
substrate-level facts.

## SVJR.CHECK.PROVENANCE.PRESENT

Class: structural

Derives from: AR.PROVENANCE

What this check inspects: provenance records and the records they describe.

Failure conditions:

- a record requiring provenance has no provenance record
- a provenance record fails to identify sources or methods
- a provenance record asserts correctness or authority of the derivation

Notes: This check applies only to records that JR or the implementing system
declares as requiring provenance. Records that do not require provenance
produce an inapplicable outcome.

## SVJR.CHECK.RECORD_TYPE_DECLARED

Class: structural

Derives from: AR, JR

What this check inspects: all records in the bundle.

Failure conditions:

- a record has no declared type
- a record's declared type is not recognized by AR or JR
- a record is classified into multiple types in ways violating
  AR.COLLAPSE.PROHIBITED or JR.COLLAPSE.PROHIBITED

## SVJR.CHECK.SOURCE_TRACEABILITY

Class: structural

Derives from: AR.SOURCE.RECORD, JR.SOURCE_SPAN.REFERENCE

What this check inspects: source-backed records and their source references.

Failure conditions:

- a claim, citation, holding, or other source-dependent record fails to
  reference a source
- a source reference does not resolve within the bundle or to a declared
  external source
- a source record is modified in ways that reflect interpretation of its
  contents

Notes: Source traceability is load-bearing for inspection and contestation.
A record without a resolvable source cannot be inspected against the source
it claims to derive from.

## SVJR.CHECK.VERSIONING

Class: structural

Derives from: AR.VERSIONING, JR.VERSIONING

What this check inspects: bundle version declarations.

Failure conditions:

- AR version missing
- JR version missing
- implementing system version missing

---

## Check Class Summary

Of the seventeen checks defined in this document:

- sixteen are structural checks deriving from SE, AR, or JR
- one is an engineering check (`SVJR.CHECK.EXPORT_BUNDLE_INTEGRITY`)
- no mapping checks are defined in v0.1.0

Mapping checks may be added in future versions when AR.MAPPING.AE.SUPPORTED
or AR.MAPPING.EP.SUPPORTED is invoked by a verification profile.

## Adding New Checks

New checks may be added in subsequent versions when:

- a new AR or JR identifier introduces a constraint not yet verified
- a discovered failure mode reveals a gap in coverage
- a domain-specific check is needed for a particular use case

Each new check must declare its class and derivation source. Engineering
checks must be marked as such.

## Clarifying Statement

The check catalog defines what the verifier checks. It does not define what
the verifier concludes about the records beyond the checks performed.

A passing verification report means the checked constraints were satisfied.
It does not mean the records are free of all possible failures, that the
underlying judicial reasoning was correct, that authority was binding, or
that any judicial outcome was legitimate.
