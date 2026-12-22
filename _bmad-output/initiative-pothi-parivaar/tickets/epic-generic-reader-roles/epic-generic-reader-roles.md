---
type: epic
title: Generic reader roles
parent: initiative-pothi-parivaar
covers: ["R9"]
sources:
  - _bmad-output/initiative-pothi-parivaar/archive-v6/epics-sprint-backlog.md
  - _bmad-output/initiative-pothi-parivaar/archive-v6/3-1-generic-reader-roles.md
  - _bmad-output/initiative-pothi-parivaar/prd-pothi-parivaar-2026-08-20/prd-pothi-parivaar-2026-08-20.md
companions: []
risk: low
---

# Generic reader roles

## Description

Replace family-specific, age-in-label reader roles with generic life-stage labels (no years in the UI).

## Outcome

Any family member can be added as a reader with a label that stays true as they grow.

## Requirements

- R1 (parent R9): The system provides a lightweight list of named Family Readers (e.g., Davinderpal, Daughter 1 [10yo], Child 2 [7yo], Wife). Any reader can be assigned as the active reader of a book with one tap.
- R2 (v6 Epic 3): Reader roles are generic life-stage labels that never mention years.

## Constraints

- Stored values stay stable; only the titles people see are labels.

## Done when

- Add Reader offers only generic life-stage labels, and no reader label in the app mentions an age or a family position.
- Every existing reader keeps their history and shows a matching new label.

## Boundaries

- Non-goal: birthdates for each reader.
- Non-goal: age-appropriate recommendations from Hermes (R13, deferred).

## References

- parent — _bmad-output/initiative-pothi-parivaar/initiative-pothi-parivaar.md, Requirements

## Notes

- Open question: the label list is a starting point to confirm: Infant, Child, Pre-teen, Teen, Adult.
- Open question: `child-10` could become Pre-teen or Child.
