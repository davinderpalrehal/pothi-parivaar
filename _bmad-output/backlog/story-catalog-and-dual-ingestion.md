---
type: story
title: "Catalog CRUD, Search/Filters, and Dual Ingestion (FR-1–FR-6)"
after: []
refined: true
hitl: false
risk: low
---

# Catalog CRUD, Search/Filters, and Dual Ingestion (FR-1–FR-6)

## Description

The catalog scaffold creates, lists, and deletes books and looks up ISBNs, but families cannot edit a book, filter by format/location/reading status, or add a stack quickly. Delete uses browser `confirm`, add-book errors are silent, and there is no Save & Add Next — blocking UJ-1, UJ-2, and UJ-3.

Close those gaps on the existing FastAPI book/ISBN routes and Vue catalog: server-side multi-filters, edit from book detail, Vuetify delete confirmation, visible add-book errors, and Save & Add Next. ISBN lookup stays advisory prefill and never blocks manual `POST /books`.

## Requirements

- Given mixed formats, rooms, tags, and session states, when keyword + genre + format + room + status are applied together, then only books matching every selected filter appear.
- Given book detail, when title/author/location are edited and saved, then the card and detail show the new values without a full page reload.
- Given Add Book, when ISBN lookup fails, then the user can still type and save; when it succeeds, fields are prefilled and remain editable.
- Given a stack of books, when Save & Add Next is used, then the first book is persisted and the dialog stays open on a blank form.
- Given `pytest tests/`, existing reader tests and the new catalog/ISBN tests all pass.

## Notes

- Decision: a standalone v6 build with no epic, already done when it was migrated on 2026-12-22.
