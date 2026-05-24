"""Basic validator for StmtForge Cards DB.

Usage:
  python scripts/validate_rules.py
"""

from __future__ import annotations

import json
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator


ROOT = Path(__file__).resolve().parents[1]
CARDS_DIR = ROOT / "rules" / "cards"
SCHEMA_PATH = ROOT / "schemas" / "card-rule.v1.schema.json"


def load_yaml(path: Path) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def main() -> int:
    if not SCHEMA_PATH.exists():
        print(f"ERROR: Schema not found: {SCHEMA_PATH}")
        return 1

    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)

    files = sorted(p for p in CARDS_DIR.glob("*.yaml") if not p.name.startswith("_"))
    if not files:
        print("ERROR: No card YAML files found under rules/cards")
        return 1

    seen_ids: set[str] = set()
    errors: list[str] = []

    for file_path in files:
        data = load_yaml(file_path)

        for error in validator.iter_errors(data):
            path_str = ".".join(str(x) for x in error.path)
            errors.append(f"{file_path.name}: {path_str}: {error.message}")

        card_id = data.get("id")
        if isinstance(card_id, str):
            if card_id in seen_ids:
                errors.append(f"{file_path.name}: duplicate card id: {card_id}")
            seen_ids.add(card_id)

        if "source_url" not in data:
            errors.append(f"{file_path.name}: missing source_url")
        if "last_verified" not in data:
            errors.append(f"{file_path.name}: missing last_verified")

    if errors:
        print("Validation failed:")
        for err in errors:
            print(f"- {err}")
        return 1

    print(f"Validation passed for {len(files)} card files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
