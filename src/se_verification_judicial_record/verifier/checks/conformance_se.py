"""SE conformance check.

This check verifies that the bundle declares conformance with Structural
Explainability.
It inspects bundle metadata rather than records.
"""

from se_verification_judicial_record.verifier.bundle_loader import LoadedBundle
from se_verification_judicial_record.verifier.checks._base import (
    CheckClass,
    CheckResult,
    Failure,
    failing_result,
    passing_result,
)

CHECK_ID = "SVJR.CHECK.CONFORMANCE.SE"


def check_conformance_se(bundle: LoadedBundle) -> CheckResult:
    """SVJR.CHECK.CONFORMANCE.SE.

    The exported system declares SE conformance.

    Failure conditions:
    - no SE conformance declaration
    """
    failures: list[Failure] = []

    if not bundle.conformance.get("se"):
        failures.append(
            Failure(
                failure_condition="no SE conformance declaration",
                details="bundle.conformance.se is missing or false",
            )
        )

    if failures:
        return failing_result(
            check_id=CHECK_ID,
            check_class=CheckClass.STRUCTURAL,
            derives_from=(
                "JR.CONFORMANCE.SE.REQUIRED",
                "AR.CONFORMANCE.SE.REQUIRED",
            ),
            failures=tuple(failures),
        )

    return passing_result(
        check_id=CHECK_ID,
        check_class=CheckClass.STRUCTURAL,
        derives_from=(
            "JR.CONFORMANCE.SE.REQUIRED",
            "AR.CONFORMANCE.SE.REQUIRED",
        ),
    )
