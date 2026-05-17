"""Versioning check.

This check verifies that exported bundles declare required version targets.
"""

from se_verification_judicial_record.verifier.bundle_loader import LoadedBundle
from se_verification_judicial_record.verifier.checks._base import (
    CheckClass,
    CheckResult,
    Failure,
    failing_result,
    passing_result,
)

CHECK_ID = "SVJR.CHECK.VERSIONING"


def check_versioning(bundle: LoadedBundle) -> CheckResult:
    """SVJR.CHECK.VERSIONING.

    The exported system declares AR, JR, and implementing-system versions.

    Failure conditions:
    - AR version missing
    - JR version missing
    - implementing system version missing
    """
    failures: list[Failure] = []

    if not bundle.versions.get("accountable_record"):
        failures.append(
            Failure(
                failure_condition="AR version missing",
                details="bundle.versions.accountable_record is missing",
            )
        )

    if not bundle.versions.get("judicial_record"):
        failures.append(
            Failure(
                failure_condition="JR version missing",
                details="bundle.versions.judicial_record is missing",
            )
        )

    if not bundle.versions.get("implementing_system"):
        failures.append(
            Failure(
                failure_condition="implementing system version missing",
                details="bundle.versions.implementing_system is missing",
            )
        )

    if failures:
        return failing_result(
            check_id=CHECK_ID,
            check_class=CheckClass.STRUCTURAL,
            derives_from=("AR.VERSIONING", "JR.VERSIONING"),
            failures=tuple(failures),
        )

    return passing_result(
        check_id=CHECK_ID,
        check_class=CheckClass.STRUCTURAL,
        derives_from=("AR.VERSIONING", "JR.VERSIONING"),
    )
