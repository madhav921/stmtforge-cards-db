from __future__ import annotations

import json
from pathlib import Path

import pytest
import yaml
from jsonschema import Draft202012Validator


ROOT = Path(__file__).resolve().parents[1]
RULES_DIR = ROOT / "rules" / "cards"
SCHEMA_PATH = ROOT / "schemas" / "card-rule.v1.schema.json"
MANIFEST_PATH = ROOT / "rules" / "_manifest.yaml"


@pytest.fixture(scope="module")
def schema() -> dict:
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def validator(schema: dict) -> Draft202012Validator:
    return Draft202012Validator(schema)


def _load_yaml(path: Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def test_rule_files_are_present() -> None:
    rule_files = [p for p in RULES_DIR.glob("*.yaml") if not p.name.startswith("_")]
    assert rule_files, "No rule YAML files were found"


def test_card_rules_validate_against_schema(validator: Draft202012Validator) -> None:
    for path in sorted(p for p in RULES_DIR.glob("*.yaml") if not p.name.startswith("_")):
        data = _load_yaml(path)
        errors = sorted(validator.iter_errors(data), key=lambda err: err.path)
        assert not errors, f"{path.name} failed schema validation: {[err.message for err in errors]}"


def test_card_ids_are_unique() -> None:
    seen: set[str] = set()
    for path in sorted(p for p in RULES_DIR.glob("*.yaml") if not p.name.startswith("_")):
        data = _load_yaml(path)
        card_id = data.get("id")
        assert card_id, f"{path.name} missing id"
        assert card_id not in seen, f"duplicate card id: {card_id}"
        seen.add(card_id)


def test_release_manifest_has_file_hashes() -> None:
    manifest = _load_yaml(MANIFEST_PATH)
    files = manifest.get("files") or []
    assert files, "Manifest file list is empty"
    assert all("path" in item and "sha256" in item for item in files)
