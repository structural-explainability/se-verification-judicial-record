# SE Verification for Judicial Record Conformance Checklist

This document defines the criteria for determining whether an artifact conforms
to the SE Verification for Judicial Record (SVJR) specification.

Identifiers referenced in this document are the sole normative reference.
Section ordering, formatting, and presentation are non-normative.

An artifact may be a verifier, verification profile, verification report,
export-bundle checker, repository, or other deliverable claiming conformance.

## Conformance Overview

An artifact CONFORMS if and only if:

- all mandatory requirements are satisfied
- no prohibited assertions are present
- conformance with Structural Explainability (SE) is preserved
- conformance with Accountable Record (AR) is preserved
- conformance with Judicial Record (JR) is preserved
- verification checks report their source and check class
- verification reports do not assert legal correctness, authority, legitimacy,
  or substantive merit

Failure of any single check constitutes non-conformance.

## SVJR.CHECK.AE_MAPPING_WHEN_DECLARED

- [ ] The verifier checks AE mappings when required by the verification profile.
- [ ] The verifier checks AE mappings when declared by the export bundle.
- [ ] The verifier detects unresolved AE mappings.
- [ ] The verifier detects inconsistent AE/profile-kind declarations.
- [ ] The verifier detects missing AE mappings when required.
- Fail if: required or declared AE mappings are ignored, unresolved, or
  treated as redefining AE, SE profile kinds, identity regimes, or persistence behavior.

## SVJR.CHECK.ATTESTATION.PRESENT

- [ ] The verifier checks attestation records when a record type, domain profile, or
  implementing system declares attestation as required.
- [ ] The verifier detects records requiring attestation that have no attestation record.
- [ ] The verifier detects attestation records that do not identify the asserting actor.
- [ ] The verifier detects attestation records that do not identify the records being attested.
- Fail if: required attestations are missing, unattributed, or disconnected from the records they attest.

## SVJR.CHECK.AUTHORITY_NON_DERIVATION

- [ ] The verifier checks that authority labels do not imply correctness.
- [ ] The verifier checks that citation records do not imply correctness of cited authorities.
- [ ] The verifier checks that review status records do not imply legitimacy of underlying decisions.
- Fail if: authority, citation, or review status is used to assert correctness,
  legitimacy, obligation, enforcement, or substantive merit.

## SVJR.CHECK.CITATION_DEPENDENCY_SEPARATION

- [ ] The verifier checks that citation records and dependency records are distinct record types.
- [ ] The verifier detects records that assert both citation and dependency without
  distinguishing the two claims.
- [ ] The verifier detects citation records with dependency-bearing fields.
- [ ] The verifier detects dependency records that are not distinguishable from citation records.
- Fail if: citation is treated as dependency or dependency is hidden inside citation structure.

## SVJR.CHECK.CLAIM_HOLDING_SEPARATION

- [ ] The verifier checks that claim records and holding records are distinct record types.
- [ ] The verifier detects records that assert both claim and holding without distinguishing the two.
- [ ] The verifier detects claim records with controlling-status fields.
- [ ] The verifier detects holding records that are not distinguishable from claim records.
- Fail if: what an opinion says is collapsed into what a decision holds.

## SVJR.CHECK.COLLAPSE_PROHIBITED

- [ ] The verifier checks that no record simultaneously asserts membership in categories
  whose separation is required by AR or JR.
- [ ] The verifier detects violations of AR.COLLAPSE.PROHIBITED.
- [ ] The verifier detects violations of JR.COLLAPSE.PROHIBITED.
- Fail if: a record collapses categories such as citation/dependency, claim/holding,
  dependency/validity, later treatment/rewrite, explanation/proof, or authority/correctness.

## SVJR.CHECK.CONFORMANCE.AR

- [ ] The verifier checks that the exported system declares conformance with AR.
- [ ] The verifier checks that the exported system identifies the AR version.
- [ ] The verifier detects missing AR conformance declarations.
- [ ] The verifier detects missing or unrecognized AR versions.
- Fail if: the export bundle does not identify the AR contract it targets.

## SVJR.CHECK.CONFORMANCE.SE

- [ ] The verifier checks that the exported system declares conformance with SE.
- [ ] The verifier detects missing SE conformance declarations.
- Fail if: the export bundle does not declare SE conformance while claiming SVJR verification.

## SVJR.CHECK.DEPENDENCY_NON_VALIDITY

- [ ] The verifier checks that dependency records do not imply legal validity.
- [ ] The verifier checks that dependency records do not imply correctness of depended-upon records.
- [ ] The verifier checks that reports do not treat dependency as proof.
- [ ] The verifier checks that dependency-risk reports assert risk rather than automatic invalidity.
- Fail if: dependency is treated as legal validity, correctness, authority, legitimacy, proof,
  or automatic invalidity.

## SVJR.CHECK.EP_MAPPING_WHEN_DECLARED

- [ ] The verifier checks EP mappings when required by the verification profile.
- [ ] The verifier checks EP mappings when declared by the export bundle.
- [ ] The verifier detects unresolved EP mappings.
- [ ] The verifier detects graph or continuity records used to imply identity persistence.
- [ ] The verifier detects missing EP mappings when required.
- Fail if: required or declared EP mappings are ignored, unresolved, or used to
  infer identity persistence, validity, causation, or explanation.

## SVJR.CHECK.EXPLANATION_NON_AUTHORITATIVE

- [ ] The verifier checks that explanation records are derived views.
- [ ] The verifier detects explanation records that claim authoritative status.
- [ ] The verifier detects explanation records that replace the records they explain.
- [ ] The verifier detects explanation records referenced as proof.
- Fail if: an explanation is treated as authoritative substrate, proof, validation,
  endorsement, or replacement for the records it explains.

## SVJR.CHECK.EXPORT_BUNDLE_INTEGRITY

- [ ] The verifier checks that the export bundle satisfies AR.EXPORT.BUNDLE.
- [ ] The verifier detects missing manifests.
- [ ] The verifier detects unresolved record references.
- [ ] The verifier detects record type or count mismatches between manifest and records.
- [ ] The verifier detects missing AR or JR versions.
- [ ] The verifier detects missing required source traces.
- [ ] Engineering-only subchecks are marked explicitly.
- Fail if: the export bundle cannot support reproducible verification.

## SVJR.CHECK.HOLDING_CURRENT_STATUS_NON_ASSERTION

- [ ] The verifier checks that holding records do not assert current controlling status
  in later contexts as substrate facts.
- [ ] The verifier detects holding records modified to reflect later treatment.
- [ ] The verifier detects current treatment or authority status stored directly on
  historical holding records.
- Fail if: a historical holding record is used to assert current controlling status or
  is modified by later treatment.

## SVJR.CHECK.IDENTITY_RECORD_DECLARED

- [ ] The verifier checks that identity-bearing records are declared as identity-bearing.
- [ ] The verifier checks that identity-bearing records use stable identifiers.
- [ ] The verifier detects records functioning as identity-bearing without declaration.
- [ ] The verifier detects missing or unstable identifiers on identity-bearing records.
- Fail if: identity-bearing records are implicit, unstable, or undeclared.

## SVJR.CHECK.INTERPRETATION_NON_MUTATING

- [ ] The verifier checks that interpretation records do not modify substrate records.
- [ ] The verifier detects interpretation records that overwrite substrate fields.
- [ ] The verifier detects substrate records containing fields derived from interpretation.
- Fail if: interpretation is embedded into or used to mutate substrate records.

## SVJR.CHECK.LATER_TREATMENT_ADDITIVE

- [ ] The verifier checks that later treatment records are additive.
- [ ] The verifier checks that later treatment records do not modify treated records.
- [ ] The verifier detects treated records modified to reflect later treatment.
- [ ] The verifier detects later treatment records that assert erasure of treated records.
- [ ] The verifier detects later treatment records that fail to identify the nature of treatment.
- Fail if: later treatment rewrites, erases, replaces, or mutates the historical record.

## SVJR.CHECK.MAJORITY_CLAIM_NON_COMMITMENT

- [ ] The verifier checks that majority opinion claims are recorded as claims attributable to the opinion.
- [ ] The verifier detects majority claims recorded as substrate facts.
- [ ] The verifier detects systems treating majority claims as authoritative without
  explicit substrate-vs-claim distinction.
- Fail if: a majority opinion claim is treated as a system commitment or substrate fact.

## SVJR.CHECK.PROVENANCE.PRESENT

- [ ] The verifier checks provenance records when a record type, domain profile, or
  implementing system declares provenance as required.
- [ ] The verifier detects records requiring provenance that have no provenance record.
- [ ] The verifier detects provenance records that do not identify sources or methods.
- [ ] The verifier detects provenance records that assert correctness or authority of the derivation.
- Fail if: required provenance is missing, unattributed, or treated as correctness,
  authority, legitimacy, or proof.

## SVJR.CHECK.RECORD_TYPE_DECLARED

- [ ] The verifier checks that each record declares its record type.
- [ ] The verifier detects records with no declared type.
- [ ] The verifier detects declared types not recognized by AR or JR.
- [ ] The verifier detects multiple-type classification that violates AR.COLLAPSE.PROHIBITED or JR.COLLAPSE.PROHIBITED.
- Fail if: record types are missing, unrecognized, or used to collapse prohibited categories.

## SVJR.CHECK.REVIEW_STATUS_DECLARED

- [ ] The verifier checks review status records or fields where required by JR or
  by the implementing system.
- [ ] The verifier detects required review status that is missing.
- [ ] The verifier detects review status records that do not identify the record whose status is described.
- [ ] The verifier detects review status records used to assert correctness, legitimacy, or authority.
- [ ] The verifier detects review status collapsed into decision records or later treatment records.
- Fail if: review status is missing where required or used to assert correctness,
  legitimacy, authority, or historical treatment.

## SVJR.CHECK.SOURCE_TRACEABILITY

- [ ] The verifier checks that source-backed records reference sources through stable identifiers.
- [ ] The verifier detects source-dependent records that fail to reference a source.
- [ ] The verifier detects unresolved source references.
- [ ] The verifier detects source records modified to reflect interpretation of source contents.
- Fail if: claim, citation, holding, dependency, or other source-dependent records lack
  stable source traceability or mutate source records.

## SVJR.CHECK.VERSIONING

- [ ] The verifier checks that the exported system declares AR version.
- [ ] The verifier checks that the exported system declares JR version.
- [ ] The verifier checks that the exported system declares implementing-system version.
- Fail if: AR, JR, or implementing-system versions are missing or implicit.

## SVJR.CONFORMANCE.AR.REQUIRED

- [ ] The verifier specification conforms to AR.
- [ ] The verifier does not weaken, override, or reinterpret AR constraints.
- Fail if: SVJR verification permits records or reports that violate AR constraints.

## SVJR.CONFORMANCE.JR.REQUIRED

- [ ] The verifier specification conforms to JR.
- [ ] The verifier does not weaken, override, or reinterpret JR constraints.
- Fail if: SVJR verification permits records or reports that violate JR constraints.

## SVJR.CONFORMANCE.SE.REQUIRED

- [ ] The verifier specification conforms to SE.
- [ ] The verifier does not weaken, override, or reinterpret SE neutrality constraints.
- Fail if: SVJR verification introduces legal, epistemic, causal, normative, authoritative,
  legitimacy-bearing, obligation-bearing, or enforcement commitments as substrate facts.

## SVJR.DEFINITION.CORE

- [ ] The artifact treats SVJR as a verification profile for judicial accountable record systems.
- [ ] The artifact limits SVJR scope to structural verification checks and verification reports.
- [ ] The artifact does not determine legal correctness or substantive merit.
- Fail if: SVJR is treated as a legal reasoning engine, legal correctness validator,
  citator, court record publisher, or legal research replacement.

## SVJR.REPORT.STRUCTURE

- [ ] Verification reports identify each check performed.
- [ ] Verification reports identify each record evaluated.
- [ ] Verification reports distinguish passing checks from failing checks.
- [ ] Verification reports identify the source of each check.
- [ ] Verification reports provide trace references from failing checks to records and identifiers involved.
- [ ] Verification reports are reproducible from the export bundle.
- Fail if: reports omit check identity, evaluated records, pass/fail distinction,
  source trace, or reproducibility requirements.

## SVJR.SCOPE.EXCLUSIONS

Verify that the artifact does not define:

- [ ] legal advice
- [ ] legal correctness
- [ ] binding authority
- [ ] judicial legitimacy
- [ ] judicial record ingestion
- [ ] court record publication
- [ ] legal research replacement
- [ ] domain record implementation
- [ ] source data hosting

Presence of any excluded concern as an SVJR-defined construct constitutes non-conformance.

## SVJR.VERSIONING

- [ ] The verification profile version is explicit.
- [ ] The verification profile identifies the underlying AR version.
- [ ] The verification profile identifies the underlying JR version.
- [ ] The verification profile does not allow silent or implicit change.
- Fail if: SVJR, AR, or JR versioning is missing, implicit, or silently changed.

## Final Determination

An artifact CONFORMS if:

- all checks above pass
- no prohibited assertions are present
- conformance with Structural Explainability is preserved
- conformance with Accountable Record is preserved
- conformance with Judicial Record is preserved
- verification reports remain structural and traceable
- legal correctness, binding authority, judicial legitimacy, and substantive
  merit remain outside verifier scope

Otherwise, the artifact is NON-CONFORMANT.

## Conformance Declaration

Artifacts claiming conformance SHOULD include a declaration of the form:

```text
Conforms to: SVJR Specification vX.Y
Conforms to: AR Specification vX.Y
Conforms to: JR Specification vX.Y
Conforms to: SE Specification vX.Y
```
