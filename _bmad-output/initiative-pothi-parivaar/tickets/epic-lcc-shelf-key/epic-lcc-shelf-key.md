---
type: epic
title: LCC shelf key
parent: initiative-pothi-parivaar
covers: ["R2", "R3"]
sources:
  - _bmad-output/initiative-pothi-parivaar/archive-v6/epics-sprint-backlog.md
  - _bmad-output/problem-solution-2026-09-12.md
  - _bmad-output/initiative-pothi-parivaar/prd-pothi-parivaar-2026-08-20/prd-pothi-parivaar-2026-08-20.md
companions:
  - _bmad-output/initiative-pothi-parivaar/tickets/epic-lcc-shelf-key/analysis-2-2-shelf-key-collisions.md
status: in-progress
risk: low
---

# LCC shelf key

## Description

Assign a Library of Congress Classification class + Cutter number after a book is saved, and show that call number as a badge on the catalog card. Classification must work **without an ISBN** (small-press and self-published titles).

## Outcome

Family members can order the physical shelves by a key on each book's card, and use it to find the book.

## Requirements

- R1 (parent R2): Users can search books by keyword (title, author, tags) and filter by Format (`Physical`, `Kindle`, `EPUB`, `PDF`), Genre/Topic, Physical Location, and Reading Status.
- R2 (parent R3): Viewing a book displays all metadata, cover art, its exact physical shelf location badge, digital format links, and current/past reader history.
- R3 (v6 Epic 2): A Library of Congress class and Cutter number is assigned after a book is saved and shown as a badge on the catalog card.
- R4 (v6 Epic 2): Classification works without an ISBN.

## Constraints

- A suggested key or a looked-up language is a proposal. A person confirms it.
- Language is never guessed from a book's script or title. Codes are ISO 639-3.
- Catalog search and filtering stay under 100ms on 1,000 books (NFR-1).
- Catalog data clean-up comes before any migration that changes existing keys.

## Done when

- Any book, with or without an ISBN, can be given a class and Cutter number, and its card shows the key as a badge.
- A suggested key is marked provisional until a person confirms it.
- A book's language can be recorded, and the catalog can be filtered by language, including books with none set.
- Keys sort by subject, then language, then author or institution, then date.
- No two books share a shelf key.

## Boundaries

- Non-goal: replacing the physical Room, Unit and Shelf location.
- Non-goal: full Library of Congress subject heading authority control.

## References

- parent — _bmad-output/initiative-pothi-parivaar/initiative-pothi-parivaar.md, Requirements
- analysis — _bmad-output/initiative-pothi-parivaar/tickets/epic-lcc-shelf-key/analysis-2-2-shelf-key-collisions.md
- problem-solving session — _bmad-output/problem-solution-2026-09-12.md
- deferred work — _bmad-output/initiative-pothi-parivaar/deferred-work.md
- technical decisions from v6 — _bmad-output/initiative-pothi-parivaar/archive-v6/epic-2-context.md

## Notes

- Decision: 2026-09-12, the shelf order is Subject, Language, Author or institution, Date. This replaces the August decision to put language first.
- Decision: 2026-12-22, the epic stays in progress although all four stories are done, because shelf-key follow-ups are still in the deferred work.
- Unknown: no story yet makes shelf keys unique. The deferred work describes it as the collision-proof Cutter.
