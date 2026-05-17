# Judicial Record Verification Report Format

Status: Working Draft

This document describes the structure of verification reports produced by
`se-verification-judicial-record`.

Verification reports are the durable artifacts the verifier produces when it
runs against an exported judicial record bundle. Reports identify which
checks were performed, which records were examined, which constraints were
satisfied, and which were not.

## Report Purpose

Verification reports support:

- inspection of which checks the verifier performed
- inspection of which records the verifier examined
- inspection of which constraints were satisfied
- inspection of which constraints failed and on which records
- contestation of specific verification outcomes
- audit of the verification process
- comparison across verifier versions

Verification reports do not determine:

- legal correctness
- binding authority
- judicial legitimacy
- substantive merit of any judicial reasoning
- predicted legal outcome

## Report Directory

Generated verification reports should live under:

```text
data/reports/
```

Example structure:

```text
data/
  reports/
    verification-report-example.json
```

## Report Bundle

The primary report artifact is a verification report.

Suggested filename pattern:

```text
data/reports/verification-report-<bundle_id>-<timestamp>.json
```

Suggested top-level shape:

```json
{
  "schema": "se-verification-judicial-record-report-1",
  "report_id": "svjr-report:example",
  "generated_at": "2026-05-16T12:00:00Z",
  "verifier": {
    "id": "se-verification-judicial-record",
    "version": "0.1.0"
  },
  "verified_bundle": {
    "bundle_id": "jr-bundle:example",
    "bundle_schema": "judicial-record-bundle-1",
    "bundle_versions": {
      "judicial_record": "0.1.0",
      "accountable_record": "0.1.0"
    }
  },
  "summary": {
    "checks_run": 0,
    "checks_passed": 0,
    "checks_failed": 0,
    "checks_inapplicable": 0
  },
  "results": []
}
```

## Required Report Fields

A verification report must identify:

- report schema
- report identifier
- generation time
- verifier identifier and version
- verified bundle identifier, schema, and versions
- check result summary
- per-check results

## Verifier Identification

Reports identify the verifier that produced them.

Example:

```json
{
  "verifier": {
    "id": "se-verification-judicial-record",
    "version": "0.1.0",
    "check_catalog_version": "0.1.0"
  }
}
```

Verifier identification supports reproducibility. A report produced by
verifier v0.1.0 can be re-verified by the same version; a report produced by
v0.2.0 may have different outcomes.

## Verified Bundle Identification

Reports identify the bundle they verified.

Example:

```json
{
  "verified_bundle": {
    "bundle_id": "jr-bundle:example",
    "bundle_schema": "judicial-record-bundle-1",
    "bundle_versions": {
      "judicial_record": "0.1.0",
      "accountable_record": "0.1.0"
    }
  }
}
```

Bundle identification supports traceability between the report and the
records that were checked.

## Result Summary

Reports include an aggregate summary of check outcomes.

Example:

```json
{
  "summary": {
    "checks_run": 17,
    "checks_passed": 15,
    "checks_failed": 1,
    "checks_inapplicable": 1
  }
}
```

The summary is for orientation. The substantive content of the report is in
the per-check results.

## Per-Check Results

The `results` array contains one entry per check the verifier ran.

Example:

```json
{
  "results": [
    {
      "check_id": "SVJR.CHECK.CITATION_DEPENDENCY_SEPARATION",
      "check_class": "structural",
      "derives_from": ["JR.COLLAPSE.PROHIBITED", "JR.CITATION.RECORD"],
      "outcome": "pass",
      "records_examined": [
        "citation:opinion:example:to:precedent:001",
        "dependency:opinion:example:on:precedent:001"
      ],
      "failures": []
    },
    {
      "check_id": "SVJR.CHECK.INTERPRETATION_NON_MUTATING",
      "check_class": "structural",
      "derives_from": ["AR.INTERPRETATION.RECORD", "AR.CONFORMANCE.IB.REQUIRED"],
      "outcome": "fail",
      "records_examined": [
        "interpretation:example-doctrinal-reading",
        "opinion:case:example-court:2024:001:majority"
      ],
      "failures": [
        {
          "failure_condition": "an interpretation record contains fields that overwrite substrate fields",
          "records_involved": [
            "interpretation:example-doctrinal-reading"
          ],
          "details": "Field 'opinion_text' in interpretation record overwrites the same field in opinion record."
        }
      ]
    },
    {
      "check_id": "SVJR.CHECK.ATTESTATION.PRESENT",
      "check_class": "structural",
      "derives_from": ["AR.ATTESTATION"],
      "outcome": "inapplicable",
      "records_examined": [],
      "failures": []
    }
  ]
}
```

Each result includes:

- the check identifier
- the check class (structural, mapping, or engineering)
- the derivation source (the upstream identifier(s) the check implements)
- the outcome (pass, fail, or inapplicable)
- the records the check examined
- the failures encountered, if any

## Failure Detail

Each failure includes:

- the failure condition from the check catalog
- the records involved in the failure
- optional details describing the specific finding

Failure detail supports contestation. A reader of the report can locate the
specific records and the specific failure condition, examine them
independently, and dispute or accept the verifier's finding.

## Reproducibility

A verification report must be reproducible from the export bundle.

Reproducibility means:

- running the same verifier version against the same bundle produces the
  same per-check outcomes
- running the verifier against a modified bundle produces different outcomes
  in checks that examine the modified records

Reports do not need to be byte-identical across runs (timestamps and report
identifiers will differ), but the substantive content must match.

## Report Validation

A verification report is valid when:

- required report fields are present
- verifier identification is complete
- verified bundle identification is complete
- check results are present for each check the verifier ran
- each check result identifies its check class and derivation source
- each failure identifies its failure condition and records involved

## Clarifying Statement

A verification report records what the verifier checked.

It does not record everything that could have been checked. It does not
record whether the underlying records are correct, whether the judicial
reasoning was sound, whether the authority was binding, or whether any
outcome was legitimate.

A passing report means the verifier found no failures in the checks it ran.
A failing report means the verifier found one or more failures in specific
checks against specific records. Both kinds of report support inspection
and contestation; neither resolves substantive questions about the records.
