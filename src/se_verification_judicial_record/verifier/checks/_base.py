"""Base types for verifier checks.

A check inspects a LoadedBundle and produces a CheckResult. Checks are pure
functions over bundle state; they do not modify the bundle or perform I/O.
"""

from dataclasses import dataclass
from enum import StrEnum
from typing import Protocol

from se_verification_judicial_record.verifier.bundle_loader import LoadedBundle


class CheckClass(StrEnum):
    """The class of a check, as declared in CHECKS.md."""

    STRUCTURAL = "structural"
    MAPPING = "mapping"
    ENGINEERING = "engineering"


class Outcome(StrEnum):
    """The outcome of running a check against a bundle."""

    PASS = "pass"  # noqa: S105 not a password, just a check outcome
    FAIL = "fail"
    INAPPLICABLE = "inapplicable"


@dataclass(frozen=True)
class Failure:
    """A single failure finding from a check.

    A check may produce zero or more failures. A check that produces zero
    failures has outcome PASS or INAPPLICABLE; a check that produces one or
    more failures has outcome FAIL.
    """

    failure_condition: str
    record_id: str | None = None
    records_involved: tuple[str, ...] = ()
    details: str | None = None


@dataclass(frozen=True)
class CheckResult:
    """The result of running a check against a bundle."""

    check_id: str
    check_class: CheckClass
    derives_from: tuple[str, ...]
    outcome: Outcome
    records_examined: tuple[str, ...] = ()
    failures: tuple[Failure, ...] = ()


class Check(Protocol):
    """Protocol for a verifier check.

    Concrete checks implement this protocol by providing a callable that
    takes a LoadedBundle and returns a CheckResult.
    """

    check_id: str
    check_class: CheckClass
    derives_from: tuple[str, ...]

    def __call__(self, bundle: LoadedBundle) -> CheckResult:
        """Run the check on a bundle and return the result."""
        ...


def passing_result(
    check_id: str,
    check_class: CheckClass,
    derives_from: tuple[str, ...],
    records_examined: tuple[str, ...] = (),
) -> CheckResult:
    """Construct a passing CheckResult."""
    return CheckResult(
        check_id=check_id,
        check_class=check_class,
        derives_from=derives_from,
        outcome=Outcome.PASS,
        records_examined=records_examined,
        failures=(),
    )


def failing_result(
    check_id: str,
    check_class: CheckClass,
    derives_from: tuple[str, ...],
    failures: tuple[Failure, ...],
    records_examined: tuple[str, ...] = (),
) -> CheckResult:
    """Construct a failing CheckResult."""
    return CheckResult(
        check_id=check_id,
        check_class=check_class,
        derives_from=derives_from,
        outcome=Outcome.FAIL,
        records_examined=records_examined,
        failures=failures,
    )


def inapplicable_result(
    check_id: str,
    check_class: CheckClass,
    derives_from: tuple[str, ...],
) -> CheckResult:
    """Construct an inapplicable CheckResult.

    Used when the records a check examines are not present in the bundle,
    so the check cannot produce a meaningful pass or fail outcome.
    """
    return CheckResult(
        check_id=check_id,
        check_class=check_class,
        derives_from=derives_from,
        outcome=Outcome.INAPPLICABLE,
        records_examined=(),
        failures=(),
    )
