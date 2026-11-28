import re

from privacy_filter.interface import PrivacyFilter, RedactResult

# Patterns for personal details. Kept simple on purpose, they catch the common cases, not every case
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
PHONE = re.compile(r"\+?\d[\d\s-]{6,}\d")
NAME_WITH_TITLE = re.compile(r"\b(?:Mr|Mrs|Ms|Miss|Dr)\.?\s+[A-Z][a-z]+")
NAME_AFTER_PHRASE = re.compile(r"\b(?:my name is|name is|called)\s+[A-Z][a-z]+", re.IGNORECASE)

PATTERNS = [
    (EMAIL, "email"),
    (PHONE, "phone number"),
    (NAME_WITH_TITLE, "name"),
    (NAME_AFTER_PHRASE, "name"),
]


class RegexPrivacyFilter(PrivacyFilter):
    """Takes personal details out of text using simple patterns"""

    def redact(self, text: str) -> RedactResult:
        """Swaps any emails, phone numbers and names for a placeholder"""
        removed = []
        for pattern, label in PATTERNS:
            if pattern.search(text):
                text = pattern.sub(f"[{label} removed]", text)
                removed.append(label)
        return RedactResult(clean_text=text, removed=removed)