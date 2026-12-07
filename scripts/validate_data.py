#!/usr/bin/env python3
"""Validate Biomimicry Knowledge Commons JSON records and relationships."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
ERRORS: list[str] = []


def load(name: str):
    path = DATA / name
    try:
        with path.open(encoding="utf-8") as handle:
            return json.load(handle)
    except (OSError, json.JSONDecodeError) as exc:
        ERRORS.append(f"{name}: cannot load valid JSON ({exc})")
        return None


def require(condition: bool, message: str) -> None:
    if not condition:
        ERRORS.append(message)


def unique_ids(records, label: str) -> set[str]:
    seen: set[str] = set()
    for index, record in enumerate(records or []):
        identifier = record.get("id") if isinstance(record, dict) else None
        require(isinstance(identifier, str) and bool(identifier.strip()),
                f"{label}[{index}]: missing non-empty id")
        if isinstance(identifier, str):
            require(identifier not in seen, f"{label}: duplicate id {identifier}")
            seen.add(identifier)
    return seen


def check_urls(items, label: str) -> None:
    for index, item in enumerate(items or []):
        if not isinstance(item, dict):
            ERRORS.append(f"{label}[{index}]: expected an object")
            continue
        require(bool(item.get("label")), f"{label}[{index}]: missing label")
        url = item.get("url")
        if url:
            parsed = urlparse(url)
            require(parsed.scheme in {"http", "https"} and bool(parsed.netloc),
                    f"{label}[{index}]: invalid URL {url!r}")


entries = load("entries.json")
researchers = load("researchers.json")
applications = load("applications.json")
inventory = load("original_researcher_inventory.json")

for name, value in (("entries.json", entries), ("researchers.json", researchers),
                    ("applications.json", applications)):
    require(isinstance(value, list), f"{name}: top-level value must be an array")

if isinstance(entries, list):
    entry_ids = unique_ids(entries, "entries")
    for index, entry in enumerate(entries):
        if not isinstance(entry, dict):
            ERRORS.append(f"entries[{index}]: expected an object")
            continue
        for field in ("title", "organism", "domain", "mechanism", "application"):
            require(bool(entry.get(field)), f"entries[{index}] ({entry.get('id')}): missing {field}")
        check_urls(entry.get("sources", []), f"entries[{index}].sources")

if isinstance(researchers, list):
    researcher_ids = unique_ids(researchers, "researchers")
    for index, researcher in enumerate(researchers):
        if not isinstance(researcher, dict):
            ERRORS.append(f"researchers[{index}]: expected an object")
            continue
        for field in ("name", "profile", "provenance", "verificationStatus"):
            require(bool(researcher.get(field)),
                    f"researchers[{index}] ({researcher.get('id')}): missing {field}")
        check_urls(researcher.get("resources", []), f"researchers[{index}].resources")

if isinstance(applications, list):
    application_ids = unique_ids(applications, "applications")
    for index, application in enumerate(applications):
        if not isinstance(application, dict):
            ERRORS.append(f"applications[{index}]: expected an object")
            continue
        for field in ("title", "humanNeed", "biologicalModel", "mechanism", "status"):
            require(bool(application.get(field)),
                    f"applications[{index}] ({application.get('id')}): missing {field}")
        for researcher_id in application.get("researcherIds", []):
            require(researcher_id in researcher_ids,
                    f"application {application.get('id')}: unknown researcher {researcher_id}")
        check_urls(application.get("sourceLinks", []),
                   f"applications[{index}].sourceLinks")

if isinstance(researchers, list) and isinstance(applications, list):
    for researcher in researchers:
        for application_id in researcher.get("relatedApplicationIds", []):
            require(application_id in application_ids,
                    f"researcher {researcher.get('id')}: unknown application {application_id}")

if isinstance(inventory, dict):
    placements = inventory.get("entries", [])
    names = {item.get("name") for item in placements if isinstance(item, dict)}
    require(len(placements) == inventory.get("original_entry_count"),
            "original researcher inventory: placement count does not match metadata")
    require(len(names) == inventory.get("unique_names"),
            "original researcher inventory: unique-name count does not match metadata")
    for index, item in enumerate(placements):
        require(bool(item.get("name")) and bool(item.get("original_category")),
                f"original researcher inventory[{index}]: missing name or category")
    categories = {item.get("name") for item in inventory.get("categories", [])}
    for index, item in enumerate(placements):
        require(item.get("original_category") in categories,
                f"original researcher inventory[{index}]: category is not declared")

if ERRORS:
    print("Biomimicry Knowledge Commons data validation FAILED:")
    for error in ERRORS:
        print(f" - {error}")
    sys.exit(1)

print("Biomimicry Knowledge Commons data validation PASSED")
print(f" - {len(entries)} biological strategy records")
print(f" - {len(researchers)} detailed researcher profiles")
print(f" - {len(applications)} application records")
print(f" - {inventory['original_entry_count']} original researcher placements")
print(f" - {inventory['unique_names']} unique inventoried people")
