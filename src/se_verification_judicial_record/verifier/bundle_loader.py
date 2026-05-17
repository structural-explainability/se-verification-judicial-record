"""Load and parse exported judicial record bundles."""

from dataclasses import dataclass
import json
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class LoadedBundle:
    """A parsed judicial record bundle.

    Holds the raw bundle structure plus convenience accessors for
    common bundle properties used by checks.
    """

    raw: dict[str, Any]

    @property
    def bundle_id(self) -> str | None:
        """Bundle ID, if present."""
        return self.raw.get("bundle_id")

    @property
    def schema(self) -> str | None:
        """Schema, if present."""
        return self.raw.get("schema")

    @property
    def versions(self) -> dict[str, str]:
        """Versions, if present."""
        return self.raw.get("versions", {})

    @property
    def conformance(self) -> dict[str, bool]:
        """Conformance declarations, if present."""
        return self.raw.get("conformance", {})

    @property
    def manifest(self) -> dict[str, Any]:
        """Manifest, if present."""
        return self.raw.get("manifest", {})

    @property
    def records(self) -> list[dict[str, Any]]:
        """Records, if present."""
        return self.raw.get("records", [])

    def records_of_type(self, record_type: str) -> list[dict[str, Any]]:
        """Get records of a specific type."""
        return [r for r in self.records if r.get("record_type") == record_type]


def load_bundle(path: Path) -> LoadedBundle:
    """Load a bundle from a JSON file."""
    with path.open("r", encoding="utf-8") as f:
        raw = json.load(f)
    return LoadedBundle(raw=raw)
