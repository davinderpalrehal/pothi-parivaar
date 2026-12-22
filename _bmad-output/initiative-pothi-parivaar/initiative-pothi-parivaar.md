---
type: initiative
title: Pothi Parivaar
sources:
  - _bmad-output/initiative-pothi-parivaar/prd-pothi-parivaar-2026-08-20/prd-pothi-parivaar-2026-08-20.md
  - _bmad-output/initiative-pothi-parivaar/brief-pothi-parivaar-2026-08-20/brief-pothi-parivaar-2026-08-20.md
companions:
  - _bmad-output/initiative-pothi-parivaar/architecture-pothi-parivaar-2026-08-20/architecture-pothi-parivaar-2026-08-20.md
status: in-progress
risk: low
---

# Pothi Parivaar

## Description

A centralized, mobile-first home library and reading tracking platform for the family's 1,000+ physical and digital books. It exposes a REST API so the self-hosted Hermes agent can act as a family librarian.

## Outcome

Family members can catalog, find and track the family's books, and Hermes can recommend them, in a way that builds reading habits rather than replacing reading.

## Requirements

- R1 (FR-1): Any family member can create or update a Book record with fields: Title, Author(s), Publication Year, ISBN (optional), Genres/Tags, Cover Image (URL or upload), Summary, Page Count, Format(s), and Physical Location.
- R2 (FR-2): Users can search books by keyword (title, author, tags) and filter by Format (`Physical`, `Kindle`, `EPUB`, `PDF`), Genre/Topic, Physical Location, and Reading Status.
- R3 (FR-3): Viewing a book displays all metadata, cover art, its exact physical shelf location badge, digital format links, and current/past reader history.
- R4 (FR-4): Users can remove or archive a book record.
- R5 (FR-5): The "Add Book" interface provides clean, prominent manual input fields (Title, Author, Year, Location, Tags) allowing children to enter book details without requiring an ISBN or external API call.
- R6 (FR-6): The "Add Book" interface includes a prominent ISBN lookup action. Entering a valid 10-digit or 13-digit ISBN queries public book APIs (Open Library / Google Books) to autofill title, author, publication date, description, cover image URL, and page count.
- R7 (FR-7): The system supports configurable physical locations with a 3-tier hierarchy: Room, Unit, Shelf.
- R8 (FR-8): Books can be flagged with digital formats (`Kindle`, `EPUB`, `PDF`) with optional local file path or cloud link note.
- R9 (FR-9): The system provides a lightweight list of named Family Readers (e.g., Davinderpal, Daughter 1 [10yo], Child 2 [7yo], Wife). Any reader can be assigned as the active reader of a book with one tap.
- R10 (FR-10): Active readers can update their current page number on an in-progress book.
- R11 (FR-11): Books transition through states: `Available` → `Reading` → `Finished`. Marking a book as `Finished` records the completion timestamp, assigns it to the reader's history, and increments the book's `read_count`.
- R12 (FR-12): API endpoint allowing query parameters: `query`, `author`, `genre`, `format`, `location`, `status`, and `limit`.
- R13 (FR-13): API endpoint accepting `topic`, `age_appropriate` (e.g. 7, 10, adult), and `exclude_read_by` parameters.
- R14 (FR-14): API endpoint returning currently active reading sessions across all family members.

## Constraints

- NFR-1 (Performance): Web UI initial load < 1s; catalog search & filtering queries return in < 100ms on a 1,000+ item database.
- NFR-2 (Mobile-First Responsiveness): Clean touch-friendly interface optimized for smartphone and tablet screens (large touch targets, readable typography).
- NFR-3 (Deployment Simplicity): Single-container or lightweight self-hosted stack deployable on a Linux VPS alongside Hermes with minimal RAM/CPU footprint.
- NFR-4 (Data Integrity & Backups): SQLite or Postgres database with automated local backups to ensure the family's catalog data is never lost.

## Done when

- SM-1 (Catalog Adoption): 100+ books cataloged within the first 2 weeks of VPS deployment. *(Validates FR-1, FR-5, FR-6)*.
- SM-2 (Daily Kid Engagement): Children independently logging page progress or picking books at least 4 days a week. *(Validates FR-9, FR-10, FR-11)*.
- SM-3 (Hermes Utility): Hermes successfully recommending available physical books in response to family queries. *(Validates FR-12, FR-13)*.

## Boundaries

- Non-goal: In-App Digital Reader: Pothi Parivaar is a catalog, location, and progress tracker; it will not render an in-browser EPUB or PDF reader in V1.
- Non-goal: Complex Multi-User Authentication: No user passwords, OAuth, or permission lockdowns in V1. All family members share the single local web interface.
- Non-goal: Multi-Tenant / Public Sharing: No community lending or multi-family accounts in V1.
- Non-goal: Full Digital Note-taking Sync: Deep notes and reading journals remain on physical paper index cards / notebooks in V1.
- SM-C1 (Speed over Learning): Do not optimize for 100% automated barcode scanning if it eliminates the children's opportunity to inspect physical books and practice manual cataloging.
- SM-C2 (Screen Time vs. Reading Time): Time spent inside the web app should be minimal (search & log); reading time must happen with physical/digital books.

## References

- prd — _bmad-output/initiative-pothi-parivaar/prd-pothi-parivaar-2026-08-20/prd-pothi-parivaar-2026-08-20.md
- brief — _bmad-output/initiative-pothi-parivaar/brief-pothi-parivaar-2026-08-20/brief-pothi-parivaar-2026-08-20.md
- architecture — _bmad-output/initiative-pothi-parivaar/architecture-pothi-parivaar-2026-08-20/architecture-pothi-parivaar-2026-08-20.md
- deferred work — _bmad-output/initiative-pothi-parivaar/deferred-work.md

## Notes

- Decision: 2026-12-22, v6 never mapped epics to PRD requirements. The user approved this mapping: epic 1 covers R1, R2, R6 and R12; epic 2 covers R2 and R3; epic 3 covers R9.
- Decision: 2026-12-22, R4, R5, R7, R8, R10, R11, R13 and R14 belong to no epic. Finished standalone builds in `_bmad-output/backlog/` delivered some of them. R8 and R13 have entries in the deferred work.
