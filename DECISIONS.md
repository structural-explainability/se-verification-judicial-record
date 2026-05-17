# Decisions

This document records founding decisions.

## Decision 1: Define SE Verification for Judicial Record as a verification profile

Decision: `se-verification-judicial-record` is a verification profile that
checks whether judicial accountable record systems preserve the distinctions
required by JR, AR, and SE.

Rationale: Judicial Record specifies what record systems must do. SE
Verification for Judicial Record specifies what verifiers check. The two
specifications are paired: JR defines requirements, SVJR defines verification
of those requirements.

Consequences:

- The repository depends on `accountable-record` and `judicial-record`.
- Verification checks derive from AR, JR, or SE constraints.
- The verifier does not determine legal correctness, binding authority, or
  judicial legitimacy.

## Decision 2: Operate on exported judicial record bundles

Decision: The verifier operates on bundles exported from judicial record
systems rather than on the systems themselves.

Rationale: Exported bundles are the handoff artifact between the record
system and external review. Operating on bundles allows the verifier to be
run against any conforming judicial record system, not only against
`judicial-record`.

Consequences:

- The verifier reads exports defined by `judicial-record/EXPORTS.md`.
- The verifier does not require access to the producing system's internals.
- Third-party judicial record implementations that produce conforming bundles
  may be verified by the same tool.

## Decision 3: Trace every check to its derivation source

Decision: Each check declares whether it derives from SE, AR, or JR
specifications, or from explicit engineering requirements.

Rationale: A verifier whose checks are not traceable becomes one more
opinionated checklist. The distinctive property of SE verification is that
substantive checks have formal grounding. Making the derivation source
explicit preserves that property and makes failed checks meaningful.

Consequences:

- Each check identifier names the constraint it implements.
- Engineering checks are declared separately from specification-derived
  checks.
- Verification reports include derivation traces for each check.

## Decision 4: Produce verification reports as durable artifacts

Decision: The verifier produces structured verification reports that identify
passing checks, failing checks, the records involved, and the derivation
sources of each check.

Rationale: A verifier whose output is just a pass/fail summary cannot support
contestation or audit. Verification reports must be inspectable artifacts
that downstream readers can examine independently.

Consequences:

- Reports identify each check performed and its outcome.
- Failing checks identify the records and constraints involved.
- Reports are reproducible from the export bundle.
- Reports do not assert correctness of records beyond the checks performed.

## Decision 5: Do not claim verification completeness

Decision: The verifier does not claim to check every possible failure of a
judicial record system.

Rationale: Verifiers always have gaps. Claiming completeness would overstate
what verification delivers and would undermine credibility when gaps are
discovered.

Consequences:

- The verifier checks the constraints it declares and no others.
- New checks may be added in subsequent versions.
- A passing verification report means the checked constraints were satisfied,
  not that the system is free of all possible failures.

## Decision 6: Keep verification optional from the record system's perspective

Decision: SE verification is a property a judicial record system may seek,
not a requirement for the record system to be useful.

Rationale: Judicial record systems may be useful in their domain whether or
not they are SE-verified. Verification is a quality property the system can
carry, similar to security audits or accessibility conformance.

Consequences:

- Judicial Record systems are not required to claim SE verification.
- Systems claiming SE verification produce conforming export bundles.
- The verifier does not modify or replace the systems it checks.

## Decision 7: Use working draft status

Decision: The initial version is a working draft verification profile.

Rationale: The verifier will be stress-tested as judicial record
implementations evolve and as new failure modes are discovered.

Consequences:

- Version `0.1.0` is appropriate for the initial release.
- Check additions may occur as the JR model evolves.
- Identifier changes should still be treated as serious and diff-visible.
