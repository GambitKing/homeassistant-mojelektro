"""Tests for the translation files."""

import json
from pathlib import Path
import re

import pytest

TRANSLATIONS = Path(__file__).parents[1] / "custom_components/mojelektro/translations"


def flatten(data: dict, prefix: str = "") -> dict[str, str]:
    result = {}
    for key, value in data.items():
        if isinstance(value, dict):
            result.update(flatten(value, f"{prefix}{key}."))
        else:
            result[prefix + key] = value
    return result


def load(language: str) -> dict[str, str]:
    path = TRANSLATIONS / f"{language}.json"
    return flatten(json.loads(path.read_text(encoding="utf-8")))


@pytest.mark.parametrize("language", ["sl"])
def test_translation_matches_english(language: str) -> None:
    english, other = load("en"), load(language)
    assert other.keys() == english.keys()
    for key, text in english.items():
        assert other[key]
        assert re.findall(r"{\w+}", other[key]) == re.findall(r"{\w+}", text), key
