---
type: migration
title: Move Pothi Parivaar's v6 planning files into the v7 ticket tree
status: done
created: 2026-12-22
---

# Migration plan: Pothi Parivaar, BMAD v6 to v7

**Status: approved by the user on 2026-12-22**, with every proposed answer accepted.

- Branch: `chore/bmad-v7`
- Backup: `.v6-v7-migration-backup-20261222-1059/` holds `_bmad/` and all of `_bmad-output/`, checked against the originals. Git ignores it.
- `_bmad/` in that backup was copied after the v7 skills were installed but before the v6 clean-up. The original v6 state is also in git, at the parent of commit `67185d9`.

## Result

One initiative, three epics and ten stories, plus five finished standalone builds.

```
_bmad-output/
  initiative-pothi-parivaar/
    initiative-pothi-parivaar.md
    brief-pothi-parivaar-2026-08-20/
    prd-pothi-parivaar-2026-08-20/
    architecture-pothi-parivaar-2026-08-20/
    deferred-work.md
    tickets/
      tickets.toml
      epic-structured-authors-and-optional-publishers/   5 stories: 4 done, 1 to do
      epic-lcc-shelf-key/                                4 stories: 4 done
      epic-generic-reader-roles/                         1 story: to do
    archive-v6/
  backlog/                                               5 finished standalone builds
  archive/                                               empty (.gitkeep)
  migration-v6-v7/
  problem-solution-2026-09-12.md                         stays
```

## Decisions to confirm

| # | Question | Proposed answer | Why |
|---|---|---|---|
| 1 | Is all the planning content in `planning-artifacts/`, `implementation-artifacts/` and `specs/`? | Yes, plus `problem-solution-2026-09-12.md` | Nothing else was found |
| 2 | Will the work span other repositories, or should planning have its own git history? | No | Single repo |
| 3 | Epic 1 is described twice: in `epics-structured-authors.md` and in `specs/spec-structured-authors/`. Merge them? | Yes, one epic. Requirements come from the spec, which calls itself the canonical contract | Same three stories, same ids |
| 4 | Stories 1.4 (honorifics) and 1.5 (publisher write and clean-up) have finished build records but are not on the board or in the epics file. Add them? | Yes, as done stories 4 and 5 of epic 1 | Both records say `done` |
| 5 | Where does the catalog language filter go? It has no story number. | Epic 2, as done story 4 | Its record says it completes story 2.2's language grouping |
| 6 | Where do the other five unnumbered builds go? | `backlog/`, as done stories with their plans | They belong to no epic |
| 7 | Epic 2 is `in-progress`, but all its stories are done. Close it? | No, keep `in-progress` | Shelf-key follow-ups are still in `deferred-work.md` |
| 8 | Fold the unstarted 3.1 stub into its ticket and archive the file? | Yes | BMAD's default; its open questions are kept |
| 9 | No v6 file maps epics to PRD requirements. Use the mapping below? | Yes | It is my reading, so please check it |

### Proposed epic to PRD mapping (decision 9)

| Epic | PRD requirements |
|---|---|
| 1 Structured authors | FR-1 create and edit, FR-2 search, FR-6 ISBN autofill, FR-12 Hermes search |
| 2 LCC shelf key | FR-2 filter, FR-3 detail and location display |
| 3 Generic reader roles | FR-9 reader profiles |

FR-4, 5, 7, 8, 10, 11, 13 and 14 belong to no epic. They will be listed on the initiative without an epic. Some were delivered by the standalone builds; FR-8 and FR-13 have entries in `deferred-work.md`.

## Documents

Each folder moves whole and keeps its name. Its main file is renamed to match.

| From | To, under `initiative-pothi-parivaar/` | Main file |
|---|---|---|
| `planning-artifacts/briefs/brief-pothi-parivaar-2026-08-20/` | `brief-pothi-parivaar-2026-08-20/` | `brief.md` |
| `planning-artifacts/prds/prd-pothi-parivaar-2026-08-20/` | `prd-pothi-parivaar-2026-08-20/` | `prd.md` |
| `planning-artifacts/architecture/architecture-pothi-parivaar-2026-08-20/` | `architecture-pothi-parivaar-2026-08-20/` | `ARCHITECTURE-SPINE.md` |
| `implementation-artifacts/deferred-work.md` | `deferred-work.md` | itself |

## Stories

Records are in `implementation-artifacts/` and become `story-<slug>-plan.md` beside their epic's `tickets.toml`.

| v6 | v7 entry | Status | Build record |
|---|---|---|---|
| 1.1 Author publisher persistence | epic 1, id 1 | done | `1-1-author-publisher-persistence.md` is the plan. The older copy, `stories/1-author-publisher-persistence.md`, goes under "Prior builds" and is archived |
| 1.2 Author add edit UI | epic 1, id 2, after 1 | done | `spec-1-2-author-add-edit-ui.md` |
| 1.3 ISBN author name split | epic 1, id 3, after 1 | to do | none. The code confirms it is not built |
| 1.4 Author honorifics | epic 1, id 4 | done | `spec-1-4-author-honorifics.md` |
| 1.5 Publisher write and clean-up | epic 1, id 5 | done | `spec-1-5-publisher-write-and-cleanup.md` |
| 2.1 LCC Cutter shelf-key badge | epic 2, id 1 | done | `spec-2-1-lcc-cutter-shelf-key.md`. The older stub `2-1-lcc-cutter-shelf-key.md` goes under "Prior builds" and is archived |
| 2.2 Shelf-key language grouping | epic 2, id 2 | done | `spec-2-2-book-language-capture.md`. It was narrowed to capturing language, so the title becomes "Book language capture"; the old key stays in `v6_key` |
| 2.3 LCC class map | epic 2, id 3 | done | `spec-2-3-lcc-class-map.md` |
| Catalog language filter | epic 2, id 4 | done | `spec-catalog-language-filter.md` |
| 3.1 Generic reader roles | epic 3, id 1 | to do | Stub folded into the entry and archived. The code still has the old age labels |

Every finished record has a baseline commit that exists in git, so all of them are kept as `baseline_revision`.

Standalone builds going to `backlog/`, all done: `scaffold-fullstack-project`, `catalog-and-dual-ingestion`, `reader-profiles-and-progress`, `fr-7-8-13-locations-formats-recommend`, `add-book-page`.

## Epic contents

- **Epic 1**, in progress: CAP-1 to CAP-9 become R1 to R9. The spec's constraints, non-goals and assumptions are carried over. `name-rules.md`, `honorifics.md`, `publishers.md` and `brownfield.md` move beside it, and the spec's `.memlog.md` becomes the epic's log.
- **Epic 2**, in progress: requirements come from the epic text and mapping above. `analysis-2-2-shelf-key-collisions.md` moves beside it. A note records that the 2026-09-12 session changed the shelf order to Subject, Language, Author, replacing the earlier language-first decision.
- **Epic 3**, to do: requirements come from the epic text and stub.
- The retrospective for epic 1 was optional and never done, so nothing moves.

I will show you each epic's "Done when" lines before the tree is committed, because v6 has no agreed wording for them.

## Archived unchanged

To `initiative-pothi-parivaar/archive-v6/`: `sprint-status.yaml`, `epics-structured-authors.md`, `epics-sprint-backlog.md`, `epic-1-context.md`, `epic-2-context.md`, `SPEC.md`, `stories.yaml`, and the three older story files named above.

## Left in place

- `problem-solution-2026-09-12.md`: not a type the migration recognises. Epic 2 will link to it.

## Links

- Links between planning files are updated to the new locations.
- Some planning files use absolute paths under `/Users/davinderpalrehal/Projects/pothi-parivaar/`. That folder is now under `personal/`, so they were already broken. Those pointing at files that move will become working relative links.
- Many build records link to code with `../../app/...`. They move to deeper folders, so each link will be recalculated.
- **Yours to update:** `app/services/classification_service.py:12` mentions `spec-2-1-lcc-cutter-shelf-key.md` in a comment. The migration never edits code.

## Settings

- `active_initiative = "initiative-pothi-parivaar"` goes in `_bmad/custom/config.user.toml`. That file is personal and not committed, so it must also be set in the main checkout after merging.
- No other settings change. The Test Architect output path is outside the folders being moved.

## Order of work

1. Commit this approved plan.
2. Move the documents. Commit.
3. Write the ticket tree and move the build records. Commit.
4. Convert the structured-authors spec into epic 1. Commit.
5. Place the standalone builds and deferred work. Commit.
6. Update links. Commit.
7. Set the active initiative, remove empty folders, run every check below, and record the results here. Commit.

Moves use `git mv` so history follows. Nothing is deleted or pushed.

## Checks

- [x] Every v6 file is in the initiative, `backlog/` or `archive/`, or listed as left in place.
- [x] Document folders keep their names and all their files.
- [x] `tickets.py status` exits 0 and shows 10 epic stories: 8 done, 2 to do. The board had 7 (5 done, 2 to do); stories 1.4, 1.5 and the language filter are the 3 added.
- [x] Each finished story has one plan with status `done` and its baseline commit.
- [x] Every `covers` id points at a real requirement.
- [x] Every planning link resolves, except ones already broken in v6, which are listed.
- [x] `tickets.py next` offers 1.3 or 3.1.
- [x] The active initiative is set.
- [x] The backup is complete and not in any commit.

## Results (2026-12-22)

All checks above passed. The user confirmed the epics' "Done when" lines on 2026-12-22, unchanged.

- All 39 v6 files are accounted for. Archived files, logs and the backup match the originals exactly. Other moved files changed only in their settings block and links; three plans gained an added section at the end.
- `tickets.py next` offers 1.3 to start, and 3.1 to refine first because its label list has open questions.
- No planning link was broken by the move, and none remained broken from v6.
- `tickets.py trace` exits 0 but is not "clean": eight PRD requirements have no epic (decision 9), and finished v6 plans do not cite the new requirement ids.
- `status` lists `archive-v6/1-author-publisher-persistence.md` as an unadopted run. It is the archived earlier copy of story 1.1 and needs no action.
- Backend tests: 207 pass, 1 fails, the same as before the migration.
- The work was done in one pass, so the ticket tree, spec, standalone builds and links will be one commit instead of the four planned.
- bmad-loop still needs `[stories] source = "tickets"` and its hooks before it can run here.
