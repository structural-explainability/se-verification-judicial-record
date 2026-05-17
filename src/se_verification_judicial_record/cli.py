"""cli.py - Public command-line entry points."""

from se_verification_judicial_record.commands.manifest import (
    sync_main,
)
from se_verification_judicial_record.commands.reference import (
    ref_export_main,
    ref_validate_main,
)
from se_verification_judicial_record.commands.root import main
from se_verification_judicial_record.commands.validate import validate_main
from se_verification_judicial_record.commands.verify import verify_main

__all__ = [
    "main",
    "ref_export_main",
    "ref_validate_main",
    "sync_main",
    "validate_main",
    "verify_main",
]


if __name__ == "__main__":
    raise SystemExit(main())
