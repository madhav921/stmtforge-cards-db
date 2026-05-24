"""StmtForge cards database package.

This package exposes bundled public card-rule snapshots for distribution.
"""

from __future__ import annotations

from importlib import resources
from pathlib import Path

__all__ = ["package_root", "rules_path", "schemas_path"]


def package_root() -> Path:
    return Path(resources.files(__package__))


def rules_path() -> Path:
    return package_root() / "rules"


def schemas_path() -> Path:
    return package_root() / "schemas"
