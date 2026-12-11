# site_registry.py
"""
Loads and validates site_registry.yml, the single source of truth for
place names used across the report. Imported directly by the qmd pages'
Python chunks (Quarto executes them with the project root as the working
directory, same as this module's default path).
"""
from pathlib import Path

import pandas as pd
import yaml

REGISTRY_PATH = Path(__file__).resolve().parent / "site_registry.yml"


def load_registry(path: Path = REGISTRY_PATH) -> dict:
    with open(path) as f:
        return yaml.safe_load(f)


def registry_to_frame(registry: dict) -> pd.DataFrame:
    return pd.DataFrame(registry["sites"])


def find_unregistered_codes(data_codes, registry: dict) -> list[str]:
    """Site codes present in the tree data but missing from the registry."""
    registered = {site["code"] for site in registry["sites"]}
    return sorted(set(data_codes) - registered)


def find_unused_codes(data_codes, registry: dict) -> list[str]:
    """Site codes in the registry that never appear in the tree data."""
    registered = {site["code"] for site in registry["sites"]}
    return sorted(registered - set(data_codes))
