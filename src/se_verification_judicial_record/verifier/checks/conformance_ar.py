"""Conformance checks.

These checks verify that the bundle declares conformance with the
specifications it claims to satisfy. They are among the simplest checks
because they inspect bundle metadata rather than records.
"""

from se_verification_judicial_record.verifier.bundle_loader import LoadedBundle
from se_verification_judicial_record.verifier.checks._base import (
    CheckClass,
    CheckResult,
    Failure,
    failing_result,
    passing_result,
)

CHECK_ID_AR = "SVJR.CHECK.CONFORMANCE.AR"
CHECK_ID_SE = "SVJR.CHECK.CONFORMANCE.SE"


def check_conformance_ar(bundle: LoadedBundle) -> CheckResult:
    """SVJR.CHECK.CONFORMANCE.AR.

    The exported system declares AR conformance and identifies the AR version.

    Failure conditions:
    - no AR conformance declaration
    - AR version unspecified or unrecognized
    """
    check_id = CHECK_ID_AR
    check_class = CheckClass.STRUCTURAL
    derives_from = ("JR.CONFORMANCE.AR.REQUIRED",)

    failures: list[Failure] = []

    conformance = bundle.conformance
    versions = bundle.versions

    if not conformance.get("ar"):
        failures.append(
            Failure(
                failure_condition="no AR conformance declaration",
                details="bundle.conformance.ar is missing or false",
            )
        )

    ar_version = versions.get("accountable_record")
    if not ar_version:
        failures.append(
            Failure(
                failure_condition="AR version unspecified",
                details="bundle.versions.accountable_record is missing",
            )
        )

    if failures:
        return failing_result(
            check_id=check_id,
            check_class=check_class,
            derives_from=derives_from,
            failures=tuple(failures),
        )

    return passing_result(
        check_id=check_id,
        check_class=check_class,
        derives_from=derives_from,
    )


def check_conformance_se(bundle: LoadedBundle) -> CheckResult:
    """SVJR.CHECK.CONFORMANCE.SE.

    The exported system declares SE conformance.

    Failure conditions:
    - no SE conformance declaration
    """
    check_id = CHECK_ID_SE
    check_class = CheckClass.STRUCTURAL
    derives_from = (
        "JR.CONFORMANCE.SE.REQUIRED",
        "AR.CONFORMANCE.SE.REQUIRED",
    )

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
            check_id=check_id,
            check_class=check_class,
            derives_from=derives_from,
            failures=tuple(failures),
        )

    return passing_result(
        check_id=check_id,
        check_class=check_class,
        derives_from=derives_from,
    )
