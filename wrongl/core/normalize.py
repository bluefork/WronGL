"""Persian/Arabic text normalization helpers."""
from __future__ import annotations

ZWNJ = "\u200c"
ZWJ = "\u200d"

_ARABIC_TO_PERSIAN = {
    'ي': 'ی', 'ى': 'ی', 'ك': 'ک', 'ة': 'ه', 'ۀ': 'ه',
    'أ': 'ا', 'إ': 'ا', 'ؤ': 'و', 'ٱ': 'ا',
}

def normalize_arabic(text: str) -> str:
    return "".join(_ARABIC_TO_PERSIAN.get(ch, ch) for ch in text)

def strip_zwj(text: str) -> str:
    return text.replace(ZWJ, "")