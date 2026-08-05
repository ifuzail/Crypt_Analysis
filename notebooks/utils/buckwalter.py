"""
Buckwalter ↔ Arabic transliteration utilities.
"""
import pandas as pd
from typing import Optional

BW_TO_AR = {

    "'": "ء",
    "|": "آ",
    ">": "أ",
    "<": "إ",
    "&": "ؤ",
    "}": "ئ",

    "A": "ا",
    "b": "ب",
    "p": "ة",
    "t": "ت",
    "v": "ث",
    "j": "ج",
    "H": "ح",
    "x": "خ",
    "d": "د",
    "*": "ذ",
    "r": "ر",
    "z": "ز",
    "s": "س",
    "$": "ش",
    "S": "ص",
    "D": "ض",
    "T": "ط",
    "Z": "ظ",
    "E": "ع",
    "g": "غ",
    "f": "ف",
    "q": "ق",
    "k": "ك",
    "l": "ل",
    "m": "م",
    "n": "ن",
    "h": "ه",
    "w": "و",
    "Y": "ى",
    "y": "ي",

    "F": "ً",
    "N": "ٌ",
    "K": "ٍ",
    "a": "َ",
    "u": "ُ",
    "i": "ِ",
    "~": "ّ",
    "o": "ْ",
    "`": "ٰ",
    "{": "ٱ"
}

def buckwalter_to_arabic(text):
    if pd.isna(text):
        return None

    text = str(text)

    return "".join(BW_TO_AR.get(c, c) for c in text)