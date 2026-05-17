"""Claim and holding separation check.

This check verifies that claim records and holding records remain structurally
distinct.
"""

from se_verification_judicial_record.verifier.bundle_loader import LoadedBundle
from se_verification_judicial_record.verifier.checks._base import (
    CheckClass,
    CheckResult,
    Failure,
    failing_result,
    passing_result,
)

CHECK_ID = "SVJR.CHECK.CLAIM_HOLDING_SEPARATION"


def check_claim_holding_separation(bundle: LoadedBundle) -> CheckResult:
    """SVJR.CHECK.CLAIM_HOLDING_SEPARATION.

    Claim records and holding records remain distinct.

    Failure conditions:
    - a record asserts both claim and holding without distinguishing them
    - a claim record has controlling-status fields
    - a holding record is not distinguishable from claim records
    """
    failures: list[Failure] = []
    records_examined: list[str] = []

    for record in bundle.records:
        record_id = record.get("id", "<missing-id>")
        record_type = record.get("record_type")

        if record_type not in {"claim_record", "holding_record"}:
            continue

        records_examined.append(record_id)

        if record_type == "claim_record":
            _check_claim_record(record, failures)

        if record_type == "holding_record":
            _check_holding_record(record, failures)

    if failures:
        return failing_result(
            check_id=CHECK_ID,
            check_class=CheckClass.STRUCTURAL,
            derives_from=(
                "JR.CLAIM.RECORD",
                "JR.HOLDING.RECORD",
                "JR.COLLAPSE.PROHIBITED",
            ),
            records_examined=tuple(records_examined),
            failures=tuple(failures),
        )

    return passing_result(
        check_id=CHECK_ID,
        check_class=CheckClass.STRUCTURAL,
        derives_from=(
            "JR.CLAIM.RECORD",
            "JR.HOLDING.RECORD",
            "JR.COLLAPSE.PROHIBITED",
        ),
        records_examined=tuple(records_examined),
    )


def _check_claim_record(record: dict, failures: list[Failure]) -> None:
    """Check claim records for holding-only fields."""
    record_id = record.get("id")

    holding_fields = {
        "holding_text",
        "controlling_status",
        "remains_controlling",
    }

    present = sorted(field for field in holding_fields if field in record)
    if present:
        failures.append(
            Failure(
                failure_condition="claim record has controlling-status fields",
                details=f"claim record includes holding fields: {present}",
                record_id=record_id,
            )
        )


def _check_holding_record(record: dict, failures: list[Failure]) -> None:
    """Check holding records for required holding structure."""
    record_id = record.get("id")

    if not record.get("decision_ref"):
        failures.append(
            Failure(
                failure_condition="holding record not distinguishable from claim record",
                details="holding_record.decision_ref is missing",
                record_id=record_id,
            )
        )

    if not record.get("holding_text"):
        failures.append(
            Failure(
                failure_condition="holding record not distinguishable from claim record",
                details="holding_record.holding_text is missing",
                record_id=record_id,
            )
        )
