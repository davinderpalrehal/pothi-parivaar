# Problem Solving Session: Unique shelf keys and non-person contributors

**Date:** 2026-09-12
**Problem Solver:** Davinderpal
**Problem Category:** Catalog identity — physical shelf ordering + contributor model

---

## 🎯 PROBLEM DEFINITION

### Initial Problem Statement

Shelf keys have a number of duplicates. Some books do not have human authors; they only have publishing institutions that do not have a first name and last name. We need a better way to handle both.

### Refined Problem Statement

The catalog cannot reliably identify a physical copy on the shelf, and it cannot honestly record who (or what) is responsible for a work.

Two failures share one catalog:

1. **Shelf identity.** The current LCC-class + short Cutter key is not unique. Measured on production (46 books), about half of titles share a stored or computed key. The key is meant to order and find books; collision means the badge does not point to one place.

2. **Contributor identity.** The author record is person-shaped (required first name, last name, optional middle). Publishing houses, institutes, and similar bodies have a single organization name. Forcing them into first/last either invents a person or stores a house as a fake author. Those records then become Cutter input, so institutional works inherit person-name collisions and pollute the author list.

The gap: today, two different books can share a key, and a house-only work cannot be saved as itself. Desired (refined 2026-09-12): the **physical shelf is subject-first**. Same topic sits together. Within a topic, language is the next block (e.g. English, then Hindi, then Punjabi). Author or institution is only a **tie-break**, then publication year. The key must encode that order and still be unique. A house-only work is credited as an organization, not a fake person.

**Note:** Epic 2 had locked Language → Subject → Author. The household’s intended walk-the-shelf order is **Subject → Language → Author/institution → Date**. That is a deliberate override of the August lock, recorded here as the new desired state.

This is worth solving now because a later language-first re-key will persist whatever contributor and uniqueness rules exist at migration time. Cleaning after that is a second rewrite of the collection.

### Problem Context

- Family catalog (Pothi Parivaar), FastAPI + Vue, SQLite, suggest-then-confirm classification.
- Epic 2 stories 2.1–2.3 shipped (badge, language capture, domain LCC map). Collision-proof Cutter, language-first key ordering, and catalog cleanup are deferred.
- Epic 2 locked decisions (still unimplemented): Language → Subject → Author; store components not one opaque string; uniqueness against the shelflist at assign time by widening the work mark; cleanup of non-person authors before re-key.
- Structured-authors SPEC already allows zero authors and optional first-class publishers (single org name). Publisher write UI and migrating ~8 mis-typed author rows are deferred.
- Collection characteristics that make the current Cutter fail: many Singhs, repeated short surnames, empty `genres_tags` (historically defaulted to PN), series volumes, at least one duplicated ISBN record.
- Classification must not require ISBN.

### Success Criteria

- Walking a shelf, books on one **subject** are adjacent; within that run, **language** blocks appear in a chosen order; **author/institution** then **year** only separate titles that already share subject + language.
- A household member can take a shelf-key badge and find **one** intended book (or a clearly marked extra copy of the same work), not a cluster of unrelated titles.
- A book with only a publishing institution can be saved **without** a first/last author; the organization is stored as an organization.
- Person authors keep first/middle/last (and honorifics); identity reuse stays “same name parts → same record” for people, “same org name → same record” for houses.
- Existing mis-filed house/honorific author rows are corrected **before** any mass re-key.
- Uniqueness is a property of the **shelflist at assign time**, not hope that a richer hash never collides.
- Suggest-then-confirm remains: the system proposes, a human confirms; no silent overwrite of keys or languages.

---

## 🔍 DIAGNOSIS AND ROOT CAUSE ANALYSIS

### Problem Boundaries (Is/Is Not)

**What IS the problem**
- Two or more *different works* can share the same stored or suggested shelf key (class + Cutter).
- `suggest_classification` never consults the shelflist, so nothing can refuse or widen a collision.
- Cutter is derived from a person-shaped name (or raw title if there is no author). Houses forced into Author get Cutters as if they were surnames (`Greetings`, institute names).
- The add/edit author row expects first + last. An organization has neither.
- Existing catalog rows already contain non-person “authors” (measured: ids 3, 17, 19, 24, 27, 31, 32, 33) and one duplicated book (ISBN 9788122314755, ids 9 and 35).

**What is NOT the problem**
- Missing shelf-key *display* — the badge exists (story 2.1).
- Missing language *storage* — the column and per-book edit exist (story 2.2). Language-first *ordering* is later work, not today’s collision.
- Empty genres / PN-heavy classes as the *only* cause — the class map (2.3) improved subject letters; remaining collisions are Cutter + no uniqueness + dirty contributors.
- Search/Hermes “can’t find a book by title” — keyword search is a different surface.
- Needing a first name invented from a short form (`D. Carnegie`) — already a stated non-goal.
- Requiring ISBN or an external authority file to classify.

**Where it DOES occur**
- On confirm of a suggested key (Classify dialog → book update).
- On the catalog card badge when two cards show the same call number.
- On add/edit when the only responsible party is a publishing house, magazine imprint, or similar.
- In Cutter input whenever the first linked “author” is not a person.
- In production data already classified under the old heuristic.

**Where it DOES NOT occur**
- Books that already have a distinct class + distinct Cutter and a real person author (the ~50% that do *not* collide).
- Location chips (room/unit/shelf occupancy) — those are physical placement, not call numbers.
- Honorific *display* (`BHB V. Singh`) — that path is shipped; the leftover issue is houses mis-typed as people, not titles on people.
- Reader profiles / progress.

**When it DOES happen**
- At classification time (suggestion is a pure function of title/genres/authors).
- At data entry for house-only works.
- After ISBN/manual add when Open Library (or a human) puts an org string into author fields.
- Before any re-key: stale stored keys already diverge from what today’s code would suggest (e.g. the old `PN A28` cluster).

**When it DOES NOT happen**
- When two rows are the *same* work (true duplicate ISBN) — that is catalog hygiene, not a Cutter failure.
- When series volumes differ only by part (`ELUCIDATION` III vs V) — uniqueness *policy* is missing, but the algorithm is not “wrong” about the names.
- When a mononym person is stored as first + last=` ` — that is an allowed person shape, not an institution.

**Who IS affected**
- Whoever shelves or retrieves by the badge.
- Whoever catalogs a magazine, report, or house-published title.
- Downstream: any language-first re-key job (will persist today’s wrong contributor → wrong Cutter).

**Who is NOT affected**
- Readers who only browse by title/cover and never use the key.
- People-only titles with uncommon surnames (they already get unique-enough Cutters by chance).

**Pattern**
Collisions concentrate where (a) surnames share a Cutter bucket (Singh/Sing, short names), (b) the same person has several works with no work mark, (c) the “author” is not a person, or (d) two catalog rows are actually the same book. The contributor-model failure is the same pattern as (c): the system has only one noun (“author”) for two kinds of thing.

**Policy locked for this session (user continued without override):** extra *copies* of the same work may share a key; *series volumes* must differ in the key (part designation).

### Root Cause Analysis

Methods: Five Whys (two chains), Pareto on the measured 46-book set, Systems Thinking.

**Chain A — Why do different works share a shelf key?**

1. Why do two cards show the same badge? The stored `lcc_call_number` (class + Cutter) is identical.
2. Why is the Cutter identical? The heuristic maps many different strings into the same 1-letter + 2-digit slot (vowels collapsed, repeats dropped), and there is no work mark or year.
3. Why doesn’t a second book get a different slot? `suggest_classification` is a pure function of *this* book. It never reads the shelflist.
4. Why was that acceptable? The first story optimized for a small mapping table and a suggest-then-confirm MVP; uniqueness was deferred as “real Cutter tables,” not a defect.
5. **Root (process):** Uniqueness was treated as an algorithm-entropy problem instead of a **shelflist authority** problem. Even a richer Cutter still collides (prototype: 9% left — true duplicates + series parts). The root we must address is **no assign-time uniqueness + no work/part discriminator**, not “pick a smarter hash.”

**Chain B — Why do institutions break cataloging and then the key?**

1. Why can’t a house-only book be entered cleanly? The author row requires first + last.
2. Why do houses end up in Author? There is only a person-shaped noun in the write UI; publisher records exist in the SPEC but not as a first-class field on add/edit (deferred).
3. Why does that hurt the shelf key? Cutter prefers the first linked author string; an org name is treated as a surname.
4. Why weren’t they migrated? ISBN/author migration was forbidden from creating publishers; cleanup of eight known rows is deferred until before re-key.
5. **Root (model):** The running system still has **one contributor type in the write path** (person). The contract already admits a second type (publisher / zero authors). The root is **unimplemented contributor polymorphism**, not “institutions need first names.”

**Pareto (from 2026-08-31 production snapshot)**

| Cluster | What it is | Share of pain |
|---|---|---|
| Same Cutter bucket / no work mark | Singh/Sing, Pai×3, Watson×3, same-author multi-work | Largest slice of the 50% collide set |
| Class uninformative (historical PN) | Empty genres; now partly mitigated by 2.3 map | Was 93% PN; not the remaining uniqueness root |
| Org-as-author | 8 records | Small count, high poison for Cutter + re-key |
| True duplicate ISBN | ids 9 & 35 | Hygiene, not algorithm |
| Series same title stem | ELUCIDATION parts | Needs part mark, not more surname digits |

Vital few to fix: **shelflist uniqueness + work/part mark**, then **org vs person on write + cleanup**. Class-map and language-first ordering help *order* and *subject*, not identity.

### Contributing Factors

- Cutter table: 8 digit buckets, all vowels → 2, immediate-repeat dedupe.
- No leading-article strip on title-based Cutter (zero-author books).
- Diacritics stripped rather than folded (deferred robustness).
- Suggest dialog can pick which of several authors feeds the Cutter — no path for “Cutter from publisher.”
- Open Library / humans put org strings in author.
- Honorifics and houses mixed in the same “bad author” cleanup list — different repairs (peel vs migrate to publisher).
- Stored keys already stale vs current suggestion (hand edits, old algorithm).
- Tests encode purity of `suggest_classification`; uniqueness requires a session (known breaking change).

### System Dynamics

- **Reinforcing loop:** Dirty authors → dirty Cutters → confirmed keys → re-key later freezes the dirt.
- **Reinforcing loop:** Pure suggest + human confirm + no uniqueness warning → humans accept collisions because the dialog looks authoritative.
- **Balancing loop (intended, unimplemented):** Assign against shelflist → widen work mark → unique key → badge becomes trustworthy → people keep using classify.
- **Delay:** Language-first key shape is waiting on Cutter + cleanup so the collection is not migrated twice. Delay is correct; it raises the cost of leaving roots unfixed.
- **Leverage points:** (1) uniqueness at assign, not more hash bits; (2) two contributor types on the write path before any re-key; (3) treat true duplicates and series as different policies (already locked).
- **Non-leverage:** Another default LCC letter; guessing language from script; inventing first names for orgs.

### Cataloging practice note (kids input, adults correct)

Common pattern: **many subjects (cheap to change) vs one shelf mark (expensive to change)**. Kids may assign a provisional/broad class or leave the book on an in-process shelf; an adult confirm (or a reread) upgrades or moves the mark and the physical copy. Accession/id never changes.

### Shelf-key shape preview (for household decision)

**Decision (2026-09-12):** Scheme **A** (LCC-ish class + optional topic mark) with provisional vs confirmed status. Sort: Subject → Language → Author/institution → Year. Kids may skip topic; adults confirm. Existing stored keys backfill to provisional.

### Live production query (2026-09-12, read-only on `hermes@100.79.172.22`)

Local `data/pothi.db` is a 3-book sandbox and was **not** used. Production: **86 books**, 70 authors, **0 publishers**, 76 book–author links. Every book has a stored class + Cutter. 46 have language. 14 books have zero authors. 39 have empty genres.

**Stored keys:** 55 distinct. **16 colliding keys cover 47 books (55%)**. 39 books are unique. 41/86 stored keys already disagree with what today’s suggest would emit.

**Suggested keys (prod `suggest_classification`, first author as primary when 2+):** 62 distinct. **13 colliding keys cover 37 books (43%)**.

| Suggested why (books in colliding clusters) | Count |
|---|---|
| Cutter bucket collapse (different strings → same 1+2 code) | 26 |
| Same author / same fake last, no work mark | 5 |
| Title Cutter, zero authors (series / similar stems) | 4 |
| Duplicate ISBN record 9788122314755 (ids 9 & 35) | 2 |

Largest stored clusters: **PN A28 ×8** (all zero-author; stale — suggest splits them), **PN S26 ×7** (Singh/Sing/Simpson + one title-less card). Largest *live* suggest cluster: **BL2017 S26 ×8** (Singh/Sing).

Institutional last names driving keys: Ludhiana / (Regd) / {REGD} LUDHIANA, Centre/COUNCIL, Publish (Harper Collins), Greetings/Greeting. Honorific leftover: last=`ji`/`JI` → **J20** for two different people. Mononym last=` ` → **PZ X00** for three colouring books (stored keys were already hand-widened X00/X01/X02).

Publisher table is empty; houses remain split across many Author rows (Sikh Missionary College alone is ids 22, 46, 47, 67–70). Flagged org-like author ids (heuristic): 3, 17, 19, 24, 31, 32, 33, 42, 47, 51, 66–70 — plus unflagged-but-same pattern: 22, 46, 50, 52, 54.

---

## 📊 ANALYSIS

### Force Field Analysis

**Driving Forces (Supporting Solution):**
_Pending Step 4_

**Restraining Forces (Blocking Solution):**
_Pending Step 4_

### Constraint Identification

_Pending Step 4_

### Key Insights

_Pending Step 4_

---

## 💡 SOLUTION GENERATION

### Methods Used

_Pending Step 5_

### Generated Solutions

_Pending Step 5_

### Creative Alternatives

_Pending Step 5_

---

## ⚖️ SOLUTION EVALUATION

### Evaluation Criteria

_Pending Step 6_

### Solution Analysis

_Pending Step 6_

### Recommended Solution

_Pending Step 6_

### Rationale

_Pending Step 6_

---

## 🚀 IMPLEMENTATION PLAN

### Implementation Approach

_Pending Step 7_

### Action Steps

_Pending Step 7_

### Timeline and Milestones

_Pending Step 7_ (no calendar estimates in this workflow)

### Resource Requirements

_Pending Step 7_

### Responsible Parties

_Pending Step 7_

---

## 📈 MONITORING AND VALIDATION

### Success Metrics

_Pending Step 8_

### Validation Plan

_Pending Step 8_

### Risk Mitigation

_Pending Step 8_

### Adjustment Triggers

_Pending Step 8_

---

## 📝 LESSONS LEARNED

### Key Learnings

_Pending optional Step 9_

### What Worked

_Pending optional Step 9_

### What to Avoid

_Pending optional Step 9_

---

_Generated using BMAD Creative Intelligence Suite - Problem Solving Workflow_
