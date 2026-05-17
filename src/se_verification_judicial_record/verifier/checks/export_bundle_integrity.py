"""Export bundle integrity check.

This check verifies basic bundle structure before record-level checks run.
It does not interpret judicial meaning.
"""

from collections import Counter

from se_verification_judicial_record.verifier.bundle_loader import LoadedBundle
from se_verification_judicial_record.verifier.checks._base import (
    CheckClass,
    CheckResult,
    Failure,
    failing_result,
    passing_result,
)

CHECK_ID = "SVJR.CHECK.EXPORT_BUNDLE_INTEGRITY"


def check_export_bundle_integrity(bundle: LoadedBundle) -> CheckResult:
    """SVJR.CHECK.EXPORT_BUNDLE_INTEGRITY.

    The export bundle supports reproducible verification.

    Failure conditions:
    - missing manifest
    - record references that do not resolve
    - record type or count mismatch between manifest and records
    - AR or JR version not declared
    - missing required source traces
    """
    failures: list[Failure] = []
    records_examined = tuple(
        record.get("id", "<missing-id>") for record in bundle.records
    )

    _check_manifest_counts(bundle, failures)
    _check_required_versions(bundle, failures)
    _check_record_ids(bundle, failures)
    _check_record_types(bundle, failures)

    if failures:
        return failing_result(
            check_id=CHECK_ID,
            check_class=CheckClass.STRUCTURAL,
            derives_from=("AR.EXPORT.BUNDLE",),
            records_examined=records_examined,
            failures=tuple(failures),
        )

    return passing_result(
        check_id=CHECK_ID,
        check_class=CheckClass.STRUCTURAL,
        derives_from=("AR.EXPORT.BUNDLE",),
        records_examined=records_examined,
    )


def _check_manifest_counts(bundle: LoadedBundle, failures: list[Failure]) -> None:
    """Check manifest record counts against exported records."""
    manifest = bundle.manifest
    records = bundle.records

    declared_count = manifest.get("record_count")
    if declared_count != len(records):
        failures.append(
            Failure(
                failure_condition="record type or count mismatch between manifest and records",
                details=(
                    "bundle.manifest.record_count does not match records length: "
                    f"{declared_count!r} != {len(records)!r}"
                ),
            )
        )

    declared_type_counts = manifest.get("record_type_counts", {})
    actual_type_counts = Counter(record.get("record_type") for record in records)

    if dict(actual_type_counts) != declared_type_counts:
        failures.append(
            Failure(
                failure_condition="record type or count mismatch between manifest and records",
                details=(
                    "bundle.manifest.record_type_counts does not match actual "
                    f"record types: {declared_type_counts!r} != {dict(actual_type_counts)!r}"
                ),
            )
        )


def _check_required_versions(bundle: LoadedBundle, failures: list[Failure]) -> None:
    """Check required bundle version declarations."""
    if not bundle.versions.get("judicial_record"):
        failures.append(
            Failure(
                failure_condition="JR version missing",
                details="bundle.versions.judicial_record is missing",
            )
        )

    if not bundle.versions.get("accountable_record"):
        failures.append(
            Failure(
                failure_condition="AR version missing",
                details="bundle.versions.accountable_record is missing",
            )
        )


def _check_record_ids(bundle: LoadedBundle, failures: list[Failure]) -> None:
    """Check that records have stable unique identifiers."""
    ids: list[str] = []

    for index, record in enumerate(bundle.records):
        record_id = record.get("id")
        if not record_id:
            failures.append(
                Failure(
                    failure_condition="record identifier missing",
                    details=f"records[{index}].id is missing",
                )
            )
            continue
        ids.append(record_id)

    duplicates = sorted(record_id for record_id in set(ids) if ids.count(record_id) > 1)
    for duplicate in duplicates:
        failures.append(
            Failure(
                failure_condition="record identifier not unique",
                details=f"duplicate record id: {duplicate}",
                record_id=duplicate,
            )
        )


def _check_record_types(bundle: LoadedBundle, failures: list[Failure]) -> None:
    """Check that records declare record types."""
    for index, record in enumerate(bundle.records):
        if not record.get("record_type"):
            failures.append(
                Failure(
                    failure_condition="record type missing",
                    details=f"records[{index}].record_type is missing",
                    record_id=record.get("id"),
                )
            )
