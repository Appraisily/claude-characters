#!/usr/bin/env python3

from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
CHARACTERS_DIR = ROOT / "characters"
OUTPUT_PATH = ROOT / "characters.json"


SECTION_NAMES = [
    "Summary",
    "Best For",
    "Avoid For",
    "Behavioral Profile",
    "Psychological Profile",
    "Default Behaviors",
    "Voice Sample",
    "Collaboration Notes",
    "Prompt Seed",
    "Example Fits",
]


def extract_section(text: str, section_name: str) -> str:
    pattern = rf"^## {re.escape(section_name)}\n\n(.*?)(?=^## |\Z)"
    match = re.search(pattern, text, re.MULTILINE | re.DOTALL)
    return match.group(1).strip() if match else ""


def parse_bullets(block: str) -> list[str]:
    items = []
    for line in block.splitlines():
        stripped = line.strip()
        if stripped.startswith("- "):
            items.append(stripped[2:].strip())
    return items


def parse_labeled_bullets(block: str) -> dict[str, str]:
    items = {}
    for line in block.splitlines():
        stripped = line.strip()
        if not stripped.startswith("- "):
            continue
        payload = stripped[2:].strip()
        match = re.match(r"`([^`]+)`: (.+)", payload)
        if match:
            items[match.group(1)] = match.group(2).strip()
    return items


def parse_voice_sample(block: str) -> list[str]:
    lines = []
    for line in block.splitlines():
        stripped = line.strip()
        if stripped.startswith("> "):
            lines.append(stripped[2:].strip())
    return lines


def parse_prompt_seed(block: str) -> str:
    match = re.search(r"```md\n(.*?)```", block, re.DOTALL)
    return match.group(1).strip() if match else block.strip()


def parse_character(path: Path) -> dict:
    text = path.read_text()
    title_match = re.search(r"^# (.+)$", text, re.MULTILINE)
    if not title_match:
        raise ValueError(f"Missing title in {path}")

    data = {
        "name": title_match.group(1).strip(),
        "slug": path.stem,
        "path": f"characters/{path.name}",
    }

    summary = extract_section(text, "Summary")
    best_for = extract_section(text, "Best For")
    avoid_for = extract_section(text, "Avoid For")
    behavioral = extract_section(text, "Behavioral Profile")
    psychological = extract_section(text, "Psychological Profile")
    defaults = extract_section(text, "Default Behaviors")
    voice = extract_section(text, "Voice Sample")
    collaboration = extract_section(text, "Collaboration Notes")
    prompt_seed = extract_section(text, "Prompt Seed")
    example_fits = extract_section(text, "Example Fits")

    data["summary"] = summary
    data["best_for"] = parse_bullets(best_for)
    data["avoid_for"] = parse_bullets(avoid_for)
    data["behavioral_profile"] = parse_labeled_bullets(behavioral)
    data["psychological_profile"] = parse_labeled_bullets(psychological)
    data["default_behaviors"] = parse_bullets(defaults)
    data["voice_sample"] = parse_voice_sample(voice)
    data["collaboration_notes"] = parse_labeled_bullets(collaboration)
    data["prompt_seed"] = parse_prompt_seed(prompt_seed)
    data["example_fits"] = parse_bullets(example_fits)

    missing = [name for name in SECTION_NAMES if not extract_section(text, name)]
    if missing:
        data["missing_sections"] = missing

    return data


def main() -> None:
    characters = [parse_character(path) for path in sorted(CHARACTERS_DIR.glob("*.md"))]
    payload = {
        "name": "claude-characters",
        "version": 1,
        "character_count": len(characters),
        "characters": characters,
    }
    OUTPUT_PATH.write_text(json.dumps(payload, indent=2) + "\n")
    print(f"Wrote {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

