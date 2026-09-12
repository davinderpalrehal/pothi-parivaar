"""Map known house-as-author rows onto canonical publishers."""

import re
from typing import Optional

from sqlmodel import Session, select

from app.models import Author, Book, BookAuthor
from app.services.book_service import get_or_create_publisher, list_book_authors
from app.services.honorific_service import load_enabled_honorifics
from app.services.name_rules import AuthorName, MONONYM_LAST, joined_short_forms


_PUNCT_RE = re.compile(r"[^\w\s]+", re.UNICODE)


def _reconstruct_display_name(author: Author) -> str:
    parts = [author.first_name or "", author.middle_name or ""]
    last = author.last_name or ""
    if last.strip() and last != MONONYM_LAST:
        parts.append(last)
    return " ".join(part.strip() for part in parts if part and part.strip())


def _normalize_house_name(value: str) -> str:
    collapsed = _PUNCT_RE.sub(" ", value.lower())
    return " ".join(collapsed.split())


def canonical_publisher_for_author(author: Author) -> Optional[str]:
    reconstructed = _reconstruct_display_name(author)
    norm = _normalize_house_name(reconstructed)
    if not norm:
        return None
    if norm in {"unknown author", "unknown"}:
        return None
    tokens = norm.split()
    if tokens == ["ji"]:
        return None

    last = (author.last_name or "").strip()
    token_set = set(tokens)

    if (
        "missionary college" in norm
        or "regd" in token_set
        or ("ludhiana" in token_set and "sikh" in token_set)
    ):
        return "Sikh Missionary College"
    if "harpercollins" in norm.replace(" ", "") or (
        "harper" in token_set and ("publish" in norm or "collins" in token_set)
    ):
        return "HarperCollins"
    if "international" in token_set and "greeting" in norm:
        return "International Greetings"
    if "theosophical" in token_set or (last == "House" and "publishing" in norm):
        return "Theosophical Publishing House"
    if "alligator" in token_set and "ltd" in token_set:
        return "Alligator Products"
    if "autumn" in token_set and "publishing" in norm:
        return "Autumn Publishing"
    if "reader" in token_set and "digest" in token_set:
        return "Reader's Digest"
    if "dharam" in token_set and "parchar" in token_set:
        return "Dharam Parchar Centre"
    if "sikh" in token_set and "supreme" in token_set and "council" in token_set:
        return "Sikh Supreme Council"
    if "sikh" in token_set and "wom" in norm and "socie" in norm:
        return "Sikh Women's Society"
    return None


def _refresh_derived_author(session: Session, book: Book) -> None:
    names = [
        AuthorName(
            first_name=author.first_name,
            last_name=author.last_name,
            middle_name=author.middle_name,
        )
        for author in list_book_authors(session, book.id)
    ]
    book.author = joined_short_forms(names, load_enabled_honorifics(session))


def migrate_house_authors_to_publishers(session: Session) -> int:
    """Unlink mapped house-authors, attach the canonical publisher, fill empty who.

    Idempotent. Does not change ``classification_status`` or LCC class. Deletes
    a house-author only when no book links remain.
    """
    authors = list(session.exec(select(Author)).all())
    converted = 0
    dirty = False
    mapped_authors: list[Author] = []

    for author in authors:
        canonical = canonical_publisher_for_author(author)
        if not canonical:
            continue
        publisher = get_or_create_publisher(session, canonical)
        links = list(
            session.exec(select(BookAuthor).where(BookAuthor.author_id == author.id)).all()
        )
        for link in links:
            book = session.get(Book, link.book_id)
            if book is None:
                session.delete(link)
                dirty = True
                continue
            if book.publisher_id is None:
                book.publisher_id = publisher.id
            session.delete(link)
            session.flush()
            remaining = list_book_authors(session, book.id)
            if not remaining and not (book.shelf_who or "").strip():
                book.shelf_who = canonical
            _refresh_derived_author(session, book)
            session.add(book)
            converted += 1
            dirty = True
        mapped_authors.append(author)

    for author in mapped_authors:
        leftover = session.exec(
            select(BookAuthor).where(BookAuthor.author_id == author.id)
        ).first()
        if leftover is None:
            session.delete(author)
            dirty = True

    if dirty:
        session.commit()
    return converted
