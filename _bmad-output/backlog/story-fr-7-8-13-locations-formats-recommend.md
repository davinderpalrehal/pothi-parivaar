---
type: story
title: "Hierarchical Physical Location Management (FR-7)"
after: []
refined: true
hitl: false
risk: low
---

# Hierarchical Physical Location Management (FR-7)

## Description

Add/edit book forms use three free-text location fields, so the same shelf is typed inconsistently and families cannot pick an existing Room → Unit → Shelf. The Location table and `POST /locations` exist but books never write to them; ShelfManager only browses book occupancy.

Keep `Book.location_room` / `location_unit` / `location_shelf` as the source of truth (AD-5). Use `Location` as a 3-tier autocomplete registry: pick an existing triple or type a new one, upserting on save. ShelfManager can add a shelf; the map includes registered shelves with zero books.

## Requirements

- Given registered shelves, when add/edit picks one or types a new triple, then the book stores `location_*` and the registry contains that triple once.
- Given a shelf created on the map with no books, when summary loads, then the chip appears with `book_count` 0 and clicking it still filters the catalog by room.
- Given `pytest tests/`, existing catalog/reader/hermes tests and `tests/test_locations.py` all pass.

## Notes

- Decision: a standalone v6 build with no epic, already done when it was migrated on 2026-12-22.
