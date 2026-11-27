#!/usr/bin/env python3
"""Validate the public-safe onboarding queue without third-party packages."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_QUEUE = ROOT / "data" / "queue.json"

KINDS = {"source_page", "video"}
PROVIDERS = {"web", "youtube", "vimeo"}
DISCOVERY_STATES = {"pending", "in_progress", "discovered", "blocked"}
PROCESSING_STATES = {"not_ready", "queued", "processing", "processed", "failed"}
REVIEW_STATES = {"not_reviewed", "in_review", "reviewed"}
COMPLETION_STATES = {"unknown", "incomplete", "complete"}
REQUIRED_FIELDS = {
    "id",
    "kind",
    "title",
    "source_url",
    "provider",
    "section",
    "part",
    "discovery_status",
    "processing_status",
    "personal_review_status",
    "source_completion_status",
    "notes_path",
    "discovered_from",
}
ID_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def validate(data: object) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["queue root must be an object"]
    if data.get("schema_version") != 1:
        errors.append("schema_version must be 1")
    items = data.get("items")
    if not isinstance(items, list):
        return errors + ["items must be an array"]

    ids: set[str] = set()
    for index, item in enumerate(items):
        prefix = f"items[{index}]"
        if not isinstance(item, dict):
            errors.append(f"{prefix} must be an object")
            continue
        missing = sorted(REQUIRED_FIELDS - item.keys())
        if missing:
            errors.append(f"{prefix} missing fields: {', '.join(missing)}")
            continue

        item_id = item["id"]
        if not isinstance(item_id, str) or not ID_PATTERN.fullmatch(item_id):
            errors.append(f"{prefix}.id must be a lowercase hyphenated identifier")
        elif item_id in ids:
            errors.append(f"{prefix}.id duplicates {item_id!r}")
        else:
            ids.add(item_id)

        _choice(errors, prefix, item, "kind", KINDS)
        _choice(errors, prefix, item, "provider", PROVIDERS)
        _choice(errors, prefix, item, "discovery_status", DISCOVERY_STATES)
        _choice(errors, prefix, item, "processing_status", PROCESSING_STATES)
        _choice(errors, prefix, item, "personal_review_status", REVIEW_STATES)
        _choice(errors, prefix, item, "source_completion_status", COMPLETION_STATES)

        if not isinstance(item["title"], str) or not item["title"].strip():
            errors.append(f"{prefix}.title must be non-empty")
        parsed = urlparse(item["source_url"] if isinstance(item["source_url"], str) else "")
        if parsed.scheme != "https" or not parsed.netloc:
            errors.append(f"{prefix}.source_url must be an absolute HTTPS URL")
        if parsed.username or parsed.password:
            errors.append(f"{prefix}.source_url must not contain credentials")
        if parsed.fragment.lower().startswith("access_token"):
            errors.append(f"{prefix}.source_url must not contain access tokens")

        for field in ("section", "part", "notes_path", "discovered_from"):
            if item[field] is not None and not isinstance(item[field], str):
                errors.append(f"{prefix}.{field} must be a string or null")
        notes_path = item["notes_path"]
        if isinstance(notes_path, str) and (
            not notes_path.startswith("notes/") or ".." in Path(notes_path).parts
        ):
            errors.append(f"{prefix}.notes_path must stay inside notes/")

    for index, item in enumerate(items):
        if isinstance(item, dict):
            parent = item.get("discovered_from")
            if parent is not None and parent not in ids:
                errors.append(f"items[{index}].discovered_from references unknown id {parent!r}")
    return errors


def _choice(errors: list[str], prefix: str, item: dict, field: str, choices: set[str]) -> None:
    if item[field] not in choices:
        errors.append(f"{prefix}.{field} must be one of {', '.join(sorted(choices))}")


def main(argv: list[str]) -> int:
    queue_path = Path(argv[1]) if len(argv) > 1 else DEFAULT_QUEUE
    try:
        data = json.loads(queue_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot read {queue_path}: {exc}", file=sys.stderr)
        return 2
    errors = validate(data)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"Queue valid: {queue_path} ({len(data['items'])} items)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
