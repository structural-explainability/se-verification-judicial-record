"""Citation and dependency separation check.

This check verifies that citation records and dependency records remain
structurally distinct.
"""

from se_verification_judicial_record.verifier.bundle_loader import LoadedBundle
from se_verification_judicial_record.verifier.checks._base import (
    CheckClass,
    CheckResult,
    Failure,
    failing_result,
    passing_result,
)

CHECK_ID = "SVJR.CHECK.CITATION_DEPENDENCY_SEPARATION"


def check_citation_dependency_separation(bundle: LoadedBundle) -> CheckResult:
    """SVJR.CHECK.CITATION_DEPENDENCY_SEPARATION.

    Citation records and dependency records remain distinct.

    Failure conditions:
    - a record asserts both citation and dependency without distinguishing them
    - a citation record has dependency-bearing fields
    - a dependency record is not distinguishable from citation records
    """
    failures: list[Failure] = []
    records_examined: list[str] = []

    for record in bundle.records:
        record_id = record.get("id", "<missing-id>")
        record_type = record.get("record_type")

        if record_type not in {"citation_record", "dependency_record"}:
            continue

        records_examined.append(record_id)

        if record_type == "citation_record":
            _check_citation_record(record, failures)

        if record_type == "dependency_record":
            _check_dependency_record(record, failures)

    if failures:
        return failing_result(
            check_id=CHECK_ID,
            check_class=CheckClass.STRUCTURAL,
            derives_from=(
                "JR.CITATION.RECORD",
                "JR.DEPENDENCY.RECORD",
                "JR.COLLAPSE.PROHIBITED",
            ),
            records_examined=tuple(records_examined),
            failures=tuple(failures),
        )

    return passing_result(
        check_id=CHECK_ID,
        check_class=CheckClass.STRUCTURAL,
        derives_from=(
            "JR.CITATION.RECORD",
            "JR.DEPENDENCY.RECORD",
            "JR.COLLAPSE.PROHIBITED",
        ),
        records_examined=tuple(records_examined),
    )


def _check_citation_record(record: dict, failures: list[Failure]) -> None:
    """Check citation records for dependency-bearing fields."""
    record_id = record.get("id")

    dependency_fields = {
        "dependency_type",
        "dependent_record_ref",
        "depended_upon_record_ref",
        "basis",
    }

    present = sorted(field for field in dependency_fields if field in record)
    if present:
        failures.append(
            Failure(
                failure_condition="citation record has dependency-bearing fields",
                details=f"citation record includes dependency fields: {present}",
                record_id=record_id,
            )
        )


def _check_dependency_record(record: dict, failures: list[Failure]) -> None:
    """Check dependency records for required dependency structure."""
    record_id = record.get("id")

    if not record.get("dependent_record_ref"):
        failures.append(
            Failure(
                failure_condition="dependency record not distinguishable from citation record",
                details="dependency_record.dependent_record_ref is missing",
                record_id=record_id,
            )
        )

    if not record.get("depended_upon_record_ref"):
        failures.append(
            Failure(
                failure_condition="dependency record not distinguishable from citation record",
                details="dependency_record.depended_upon_record_ref is missing",
                record_id=record_id,
            )
        )
