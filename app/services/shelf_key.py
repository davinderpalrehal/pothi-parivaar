"""Subject-first shelf-key formatting (scheme A).

Sort order encoded in the badge: LCC class + optional topic mark, then
language, then who (person or institution), then year. The key is an address
and may change; ``classification_status`` says whether a kid's guess is still
provisional.
"""
from __future__ import annotations

from typing import Optional

CLASSIFICATION_PROVISIONAL = "provisional"
CLASSIFICATION_CONFIRMED = "confirmed"
CLASSIFICATION_STATUSES = frozenset(
    {CLASSIFICATION_PROVISIONAL, CLASSIFICATION_CONFIRMED}
)

# Household topic marks. Codes are short, stable, and appended to the LCC class.
# Kids may leave topic blank (broad class only); an adult can refine later.
SUBJECT_TOPICS: tuple[tuple[str, str], ...] = (
    ("KES", "Kesh / uncut hair"),
    ("REH", "Rehat / maryada"),
    ("GUR", "Gurbani / scripture"),
    ("JAN", "Janamsakhi / Guru biography"),
    ("HIS", "Sikh / Indic history"),
    ("RIT", "Rites and customs"),
    ("PIC", "Picture / early reader"),
    ("FAI", "Fairy / folk tale"),
    ("GAM", "Games / annuals"),
    ("COL", "Colouring / activity"),
    ("LLM", "Computing / language models"),
    ("MUS", "Music"),
    ("REF", "Reference / dictionary"),
    ("SCH", "Schoolwork"),
)


def normalize_topic(value: Optional[str]) -> Optional[str]:
    if value is None:
        return None
    stripped = value.strip().upper()
    if not stripped:
        return None
    if not stripped.isascii() or not stripped.isalnum() or not (2 <= len(stripped) <= 6):
        raise ValueError("topic must be 2–6 letters or digits")
    return stripped


def normalize_status(value: Optional[str]) -> Optional[str]:
    if value is None:
        return None
    stripped = value.strip().lower()
    if not stripped:
        return None
    if stripped not in CLASSIFICATION_STATUSES:
        raise ValueError("classification_status must be provisional or confirmed")
    return stripped


def normalize_shelf_who(value: Optional[str]) -> Optional[str]:
    if value is None:
        return None
    stripped = " ".join(value.split())
    return stripped or None


def format_shelf_key(
    lcc_call_number: Optional[str],
    subject_topic: Optional[str] = None,
    language: Optional[str] = None,
    shelf_who: Optional[str] = None,
    publication_year: Optional[int] = None,
    cutter_number: Optional[str] = None,
) -> Optional[str]:
    """Build the scheme-A badge, or a legacy ``CLASS CUTTER`` fallback.

    Returns None when there is no class to shelve under.
    """
    lcc = (lcc_call_number or "").strip()
    if not lcc:
        return None

    topic = normalize_topic(subject_topic) if subject_topic else None
    subject = f"{lcc}.{topic}" if topic else lcc
    who = normalize_shelf_who(shelf_who)
    year = str(publication_year) if publication_year is not None else None
    lang = (language or "").strip().lower() or None

    if who or year or lang or topic:
        parts = [subject]
        if lang:
            parts.append(lang)
        if who:
            parts.append(who)
        if year:
            parts.append(year)
        return " · ".join(parts)

    cutter = (cutter_number or "").strip()
    if cutter:
        return f"{lcc} {cutter}"
    return lcc
