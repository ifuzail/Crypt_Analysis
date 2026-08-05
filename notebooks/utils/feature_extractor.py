"""
Utilities for parsing Quranic Corpus FEATURES.
"""

from typing import Dict


def parse_features(features: str) -> Dict[str, str]:
    """
    Convert

    STEM|POS:N|LEM:Hamod|ROOT:Hmd|M|NOM

    into

    {
        "POS": "N",
        "LEM": "Hamod",
        "ROOT": "Hmd"
    }
    """

    result = {}

    if not isinstance(features, str):
        return result

    for item in features.split("|"):

        if ":" in item:
            key, value = item.split(":", 1)
            result[key] = value

    return result