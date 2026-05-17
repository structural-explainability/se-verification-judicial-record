"""Run verifier checks against a loaded bundle.

The runner is responsible for executing the registered checks and collecting
their results. The runner does not interpret check results; it only
orchestrates execution.
"""

from collections.abc import Callable, Sequence

from se_verification_judicial_record.verifier.bundle_loader import LoadedBundle
from se_verification_judicial_record.verifier.checks._base import CheckResult, Outcome
from se_verification_judicial_record.verifier.checks.citation_dependency_separation import (
    check_citation_dependency_separation,
)
from se_verification_judicial_record.verifier.checks.claim_holding_separation import (
    check_claim_holding_separation,
)
from se_verification_judicial_record.verifier.checks.conformance_ar import (
    check_conformance_ar,
)
from se_verification_judicial_record.verifier.checks.conformance_se import (
    check_conformance_se,
)
from se_verification_judicial_record.verifier.checks.export_bundle_integrity import (
    check_export_bundle_integrity,
)
from se_verification_judicial_record.verifier.checks.record_type_declared import (
    check_record_type_declared,
)
from se_verification_judicial_record.verifier.checks.source_traceability import (
    check_source_traceability,
)
from se_verification_judicial_record.verifier.checks.versioning import (
    check_versioning,
)

CheckCallable = Callable[[LoadedBundle], CheckResult]


def registered_checks() -> Sequence[CheckCallable]:
    """Return the checks the runner will execute, in declared order.

    Order is stable and corresponds to the alphabetical order of check
    identifiers as documented in CHECKS.md. Additional checks are appended
    here as they are implemented.
    """
    return (
        check_conformance_ar,
        check_conformance_se,
        check_export_bundle_integrity,
        check_record_type_declared,
        check_citation_dependency_separation,
        check_claim_holding_separation,
        check_source_traceability,
        check_versioning,
    )


def run_all_checks(bundle: LoadedBundle) -> list[CheckResult]:
    """Run all registered checks against the bundle and return results.

    Results are returned in execution order. A check that raises an
    exception is not currently caught; this is intentional during early
    development to surface bugs in check implementations. Production
    behavior may differ.
    """
    results: list[CheckResult] = []
    for check in registered_checks():
        result = check(bundle)
        results.append(result)
    return results


def summarize_results(results: Sequence[CheckResult]) -> dict[str, int]:
    """Produce an aggregate summary of check outcomes."""
    summary = {
        "checks_run": len(results),
        "checks_passed": 0,
        "checks_failed": 0,
        "checks_inapplicable": 0,
    }
    for result in results:
        if result.outcome == Outcome.PASS:
            summary["checks_passed"] += 1
        elif result.outcome == Outcome.FAIL:
            summary["checks_failed"] += 1
        elif result.outcome == Outcome.INAPPLICABLE:
            summary["checks_inapplicable"] += 1
    return summary
