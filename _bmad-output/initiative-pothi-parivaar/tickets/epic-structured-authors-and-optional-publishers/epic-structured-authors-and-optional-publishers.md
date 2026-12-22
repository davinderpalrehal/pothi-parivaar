---
type: epic
title: Structured Authors and Optional Publishers
parent: initiative-pothi-parivaar
covers: ["R1", "R2", "R6", "R12"]
sources:
  - _bmad-output/initiative-pothi-parivaar/archive-v6/SPEC.md
  - _bmad-output/initiative-pothi-parivaar/prd-pothi-parivaar-2026-08-20/prd-pothi-parivaar-2026-08-20.md
companions:
  - _bmad-output/initiative-pothi-parivaar/tickets/epic-structured-authors-and-optional-publishers/name-rules.md
  - _bmad-output/initiative-pothi-parivaar/tickets/epic-structured-authors-and-optional-publishers/honorifics.md
  - _bmad-output/initiative-pothi-parivaar/tickets/epic-structured-authors-and-optional-publishers/publishers.md
  - _bmad-output/initiative-pothi-parivaar/tickets/epic-structured-authors-and-optional-publishers/brownfield.md
status: in-progress
risk: low
---

# Structured Authors and Optional Publishers

## Description

The family is already cataloging books. Some titles have more than one author; some (magazines) have a publishing house and no author. Saving a short form (`D. Carnegie`) as the only name throws away the full name, so display style cannot change later and authors and publishers cannot be found as their own records. Honorifics are part of how this library names people: `Dr. Davinder Singh` must read as `Dr. D. Singh`, and `Bhai Sahib Bhai Vir Singh ji` as `BHB V. Singh`, not `D. Singh` / `B. ji`. New titles appear in daily use, so recognition cannot wait on a code change.

## Outcome

Family members can record full author names and optional publishers once, and see and search them in the short form the family uses.

## Requirements

- R1 (CAP-1): A family member can record each author as first name, last name, and optional middle name so the full name survives later display changes. Success: An author with first and last is stored and read back; middle may be omitted; a mononym stores first name and last name as a single space.
- R2 (CAP-2): A family member can attach zero or more authors to a book, in a chosen order. Success: A magazine with no authors saves; a book with two authors stores both in that order; removing one leaves the other.
- R3 (CAP-3): The catalog can show a derived short form from stored name parts, including recognized honorifics, without using that short form as the only stored name. Success: Dale Carnegie displays as `D. Carnegie` while first=`Dale` and last=`Carnegie` remain. `Dr. Davinder Singh` (parts first=`Dr.`, middle=`Davinder`, last=`Singh`) displays as `Dr. D. Singh`. `Bhai Sahib Bhai Vir Singh ji` displays as `BHB V. Singh`. Plato / Madonna / Cher display as those names, not `P.` / `M.` / `C.`. Changing the display rule or the honorific list does not require retyping names.
- R4 (CAP-4): A family member or Hermes can still find a book by author text after names are structured. Success: Keyword search and locate match first name, last name, middle name, the derived short form (including mononym full first name), recognized title tokens, and title abbreviations (`Dr.`, `BHB`).
- R5 (CAP-5): ISBN lookup can prefill structured authors that stay editable before save. Success: Open Library author strings are split per `name-rules.md`; lookup does not persist a book; the user can change every name part before save.
- R6 (CAP-6): Authors exist as their own records so a name can be found and reused across books, including by a later author search. Success: Two books that share one author point at the same author record; that record is queryable by first, middle, and last name.
- R7 (CAP-7): Existing catalog rows keep their authors after a one-time conversion of the stored author string. Success: A one-time script applies `name-rules.md` to every existing `Book.author` value; afterward books no longer depend on that string as the source of truth.
- R8 (CAP-8): Publishers exist as their own records so a book may optionally name a publishing house, especially when it has no author. Success: A book saves with no publisher; a book can link to one publisher; two books that share a publisher name point at the same publisher record.
- R9 (CAP-9): A household member can maintain the recognized honorific list so new titles are recognized without a code change. Success: Adding `Bhai Sahib Bhai` / prefix / `BHB` makes the next card for a matching reconstructed name show `BHB V. Singh`; disabling or deleting that row stops that recognition; stored first/middle/last do not change.

## Constraints

- First name is required on every author. Last name is required and may be a single space (mononym). Middle name is optional.
- A book may have zero authors.
- Author order on the book is the display and save order.
- Titles stay inside first/middle/last. No title columns in this work. Identity remains same first+middle+last.
- Short form is derived from the reconstructed token sequence (first + middle tokens + last), after peeling the persisted honorific list, and is never the only copy of the name. Mononym display is the remaining first name as-is (plus any prefix abbreviations).
- Honorific recognition is persisted editable data, seeded from `honorifics.md`. Match longest token sequence first, case-insensitive, optional trailing period. Prefixes peel from the front; suffixes from the end. Empty abbreviation omits that honorific on the card.
- Do not re-run the CAP-7 author-string migration for honorifics. Changing the honorific list does not rewrite stored name parts.
- No login/role gate on the honorific editor in this work.
- Author is its own record; books link to authors. Same first+middle+last reuses one author.
- Publisher is its own record; attaching one to a book is optional. Rules in `publishers.md`.
- ISBN prefill and the one-time author migration use the same split rules in `name-rules.md` and do not create publishers.
- Catalog cards, book detail, add/edit, Hermes locate/recommend, and keyword search must keep working against the new author model.

## Done when

- A book saves with no author, one author or several in a chosen order; a two-author card shows `D. Carnegie, J. Doe`.
- Names show in the family's short form: `Dr. D. Singh`, `BHB V. Singh`, `Cher`. A title added in the honorific editor shows on the next matching card without changing any stored name.
- Search and Hermes find a book by any part of an author's name, its short form or its title.
- Two books with the same author name parts share one author record; two with the same publisher name share one publisher record. A magazine saves with a publisher and no author.
- An ISBN lookup fills in the author fields split by the name rules, every field can be changed before saving, and the lookup creates no book or publisher.

## Boundaries

- Author or publisher biographies, photos, or authority-file IDs.
- Inventing a first name from an existing short form (`D. Carnegie` stays first=`D.`, last=`Carnegie`).
- A dedicated author-browse or publisher-browse UI in this work.
- Requiring a publisher on any book.
- A second rewrite of stored author rows when honorifics are added or this display rule ships.
- Seeding `Singh`, `Kaur`, or `Guru` as honorifics.
- Role-based admin authentication for the honorific editor.

## References

- parent — _bmad-output/initiative-pothi-parivaar/initiative-pothi-parivaar.md, Requirements
- name rules — _bmad-output/initiative-pothi-parivaar/tickets/epic-structured-authors-and-optional-publishers/name-rules.md
- honorifics — _bmad-output/initiative-pothi-parivaar/tickets/epic-structured-authors-and-optional-publishers/honorifics.md
- publishers — _bmad-output/initiative-pothi-parivaar/tickets/epic-structured-authors-and-optional-publishers/publishers.md
- existing behaviour — _bmad-output/initiative-pothi-parivaar/tickets/epic-structured-authors-and-optional-publishers/brownfield.md
- architecture — _bmad-output/initiative-pothi-parivaar/architecture-pothi-parivaar-2026-08-20/architecture-pothi-parivaar-2026-08-20.md

## Notes

- Assumption: Current derived form ignores leftover personal middle tokens: Dale B. Carnegie → `D. Carnegie`.
- Assumption: Multiple authors display as comma-separated short forms in listed order.
- Assumption: Create and edit require title; authors and publisher are optional.
- Assumption: Empty or missing `author` string on an existing book yields zero authors.
- Assumption: `"Unknown Author"` from ISBN is split as first=`Unknown`, last=`Author`.
- Assumption: A book links to at most one publisher at this stage.
- Assumption: A publisher is identified by a single organization name; same name reuses one record.
- Assumption: ISBN prefill and the author migration do not create or attach publishers.
- Assumption: ISBN/migration split stays comma-then-space; honorifics are recognized at display (and search against the derived form), not by rewriting parts.
- Assumption: Gyani and Giani share abbreviation `Gyani`. Dr/Doctor and Prof/Professor share `Dr.` / `Prof.`.
- Assumption: Bhai alone stays `Bhai` on the card. Sardar → `S.`. Sardarni → `Sdn.`. Bibi Sahib Bibi → `BSB`. Singh Sahib → `S.S.`. Bhai Sahib → `B.S.`.
- Assumption: The honorific editor may change after testing; storage stays name parts until a later spec update says otherwise.
- Decision: 2026-12-22, stories 4 and 5 were finished in v6 but were never on the sprint board. They were added from their build records.
