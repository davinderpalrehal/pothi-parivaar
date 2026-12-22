---
title: 'Publisher write UI and house-as-author cleanup'
ticket: '5'
type: feature
created: '2026-09-12'
status: done
baseline_revision: '93bf30888d5ecc83797e5fb20d9ebd854c308c07'
review_loop_iteration: 0
context:
  - '_bmad-output/initiative-pothi-parivaar/tickets/epic-structured-authors-and-optional-publishers/publishers.md'
  - '_bmad-output/initiative-pothi-parivaar/archive-v6/epic-1-context.md'
  - 'AGENTS.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** Add Book and Book Detail have no publisher field, so houses are typed as people (first/last). Production has zero `Publisher` rows; several Author records are organizations. Those fake surnames still feed shelf-key “who.”

**Approach:** Optional publisher name on add/edit (API already accepts `publisher_name`). One-time cleanup maps known house-authors to a canonical publisher, unlinks them, and fills empty `shelf_who` from that house when the book has no remaining person authors.

## Boundaries & Constraints

**Always:**
- Vue 3 + Vuetify 3. One optional organization name, not first/middle/last. Empty publisher is valid. Authors stay optional. A book may have people, a house, both, or neither.
- Same publisher name reuses one record (case-insensitive match; keep the first stored spelling).
- Writes send `publisher_name` (string or empty to clear). Do not send a publisher id from the client.
- Cleanup is idempotent, runs on startup with existing schema migrate, and does not change `classification_status` or LCC class.
- After cleanup, classify “who” prefills publisher name when there are zero authors (already falls through to `book.publisher.name` if `shelf_who` is empty).
- Branch `feat/publisher-write-and-cleanup`.

**Ask First:**
- Publisher browse / autocomplete list UI.
- Treating “Unknown Author” / honorific-only rows as publishers.
- Changing publisher uniqueness to something other than normalized name.

**Never:**
- Require a publisher. ISBN lookup or the old author-string migration creating publishers.
- Inventing a first name for a house. Custom CSS. Browsing publishers as its own page.
- Mass re-key or marking keys confirmed.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| House-only add | Title + publisher `Sikh Missionary College`, zero authors | Book has that publisher, no authors; classify who prefills the house | Missing title still blocks |
| Clear publisher | Edit sends `publisher_name: ""` | `publisher` is null | N/A |
| Reuse name | Two books `harper collins` / `Harper Collins` | One publisher row; first spelling kept | N/A |
| Person + house | Author Singh + publisher College | Both stored; classify who stays the person last name | Incomplete author row still blocks |
| Cleanup college variants | Several Author rows that are the College, linked to books | One publisher “Sikh Missionary College”; those author links gone; empty `shelf_who` set to that name if no person authors remain | Do not delete a person author; do not invent publishers for unlisted names |
| Cleanup leftover | Author only linked to cleaned books | Orphan house-author row deleted | Leave authors still linked to a non-mapped book |

</frozen-after-approval>

## Code Map

- `frontend/src/components/AddBookDialog.vue` -- `AuthorRows` at ~L90; `form` / `createPayload()` (~L413) already spreads form fields. Add `publisher_name` on the form (empty string → omit or send `""` only on explicit clear; add should send the trimmed name or omit). ISBN path must not set publisher.
- `frontend/src/components/BookDetailDialog.vue` -- edit form after `AuthorRows` (~L25); `emptyEditForm` / `startEdit` (~L457–505) hydrate `book.publisher?.name`; `updatePayload()` (~L513) include `publisher_name` (empty clears). Read-only view should show the house name when present.
- `frontend/src/components/ClassifySuggestDialog.vue` -- `defaultWho()` (~L188) already uses publisher after authors/`shelf_who`. After cleanup this works if `publisher` is on the book payload (it is via `BookRead`).
- `app/services/book_service.py` -- `get_or_create_publisher` (~L82) is exact `name ==`. Change to case-insensitive reuse. `_set_publisher` (~L130) already clears on blank.
- `app/services/publisher_cleanup.py` -- **new**. Canonical alias table + migrate function (see Design Notes). Call from `app/database.py` `migrate_schema` after author-string migrate (~L176), same Session pattern.
- `app/models.py` -- `BookCreate`/`BookUpdate.publisher_name` already exist; no new columns.
- `tests/test_authors_and_publishers.py` -- reuse + magazine cases exist; add case-insensitive reuse and cleanup fixture tests.
- `tests/test_shelf_key.py` -- optional: house-only book classify who via read `publisher` / `shelf_who` after cleanup.

## Tasks & Acceptance

**Execution:**
- [x] `app/services/book_service.py` -- case-insensitive publisher reuse -- one house, many casings
- [x] `app/services/publisher_cleanup.py` -- idempotent alias → publisher, unlink, shelf_who, delete orphans -- production dirt
- [x] `app/database.py` -- invoke cleanup on startup -- VPS picks it up on deploy
- [x] `frontend/src/components/AddBookDialog.vue` -- optional Publisher field; POST `publisher_name` -- CAP-8 write
- [x] `frontend/src/components/BookDetailDialog.vue` -- show/edit/clear publisher -- CAP-8 write
- [x] `tests/test_authors_and_publishers.py` -- matrix: reuse, clear, cleanup college variants -- I/O matrix

**Acceptance Criteria:**
- Given Add Book with title and publisher only, when saved, then GET shows `publisher.name` and `authors: []`.
- Given two books with the same publisher spelled differently, when saved, then they share one publisher id.
- Given edit clears the publisher field, when saved, then `publisher` is null.
- Given a book linked only to a mapped house-author, when migrate runs twice, then it has that canonical publisher, no house-author link, `shelf_who` set if it was empty, and status unchanged.
- Given a person author plus a mapped house-author on one book, when migrate runs, then the person remains and the house becomes `publisher`.

## Spec Change Log

## Design Notes

Cleanup aliases (match reconstructed `first middle last`, case-insensitive, collapse punctuation/brackets) → canonical name:

- `* missionary college *` / `* (regd *` / `ludhiana` with `sikh` → `Sikh Missionary College`
- `harper` + `publish` / `collins` → `HarperCollins`
- `international` + `greeting` → `International Greetings`
- `theosophical` / last=`House` + `publishing` → `Theosophical Publishing House`
- `alligator` + `ltd` → `Alligator Products`
- `autumn` + `publishing` → `Autumn Publishing`
- `reader` + `digest` → `Reader's Digest`
- `dharam` + `parchar` → `Dharam Parchar Centre`
- `sikh` + `supreme` + `council` → `Sikh Supreme Council`
- `sikh` + `wom` + `socie` → `Sikh Women's Society`

Do not map `Unknown Author`, `ji`-only leftovers, or real surnames (Singh, Pai). `get_or_create_publisher` uses `func.lower(Publisher.name) == name.lower()`.

## Verification

**Commands:**
- `.venv/bin/python -m pytest tests/test_authors_and_publishers.py tests/test_shelf_key.py -q` -- expected: all pass
- `cd frontend && npm test` -- expected: existing utils still pass

**Manual checks (if no CLI):**
- Add Book: publisher field under authors; save house-only title; card/detail show the house; Classify who shows the house.
- Detail edit: change and clear publisher; person+house book keeps both.

## Suggested Review Order

**Cleanup mapping**

- Alias table and migrate: unlink house-authors, fill who only when no people remain
  [`publisher_cleanup.py:30`](../../../../../app/services/publisher_cleanup.py#L30)

- Do not overwrite a publisher the family already set
  [`publisher_cleanup.py:110`](../../../../../app/services/publisher_cleanup.py#L110)

- Startup hook after the old author-string migrate
  [`database.py:180`](../../../../../app/database.py#L180)

**Write API**

- Case-insensitive reuse keeps the first stored spelling
  [`book_service.py:82`](../../../../../app/services/book_service.py#L82)

**UI**

- Optional Publisher on Add Book; omit empty on create
  [`AddBookDialog.vue:94`](../../../../../frontend/src/components/AddBookDialog.vue#L94)

- Detail shows the house; empty edit field clears it
  [`BookDetailDialog.vue:179`](../../../../../frontend/src/components/BookDetailDialog.vue#L179)

- Classify who falls through to publisher when there is no person
  [`ClassifySuggestDialog.vue:188`](../../../../../frontend/src/components/ClassifySuggestDialog.vue#L188)

**Tests**

- Reuse, clear, college variants, keep existing publisher
  [`test_authors_and_publishers.py:149`](../../../../../tests/test_authors_and_publishers.py#L149)
