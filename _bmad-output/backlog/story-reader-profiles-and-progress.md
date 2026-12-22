---
type: story
title: "Reader Profiles & Reading Progress Tracking (FR-7, FR-8: Readers, Reading Sessions, Milestones, Page progress)"
after: []
refined: true
hitl: false
risk: low
---

# Reader Profiles & Reading Progress Tracking (FR-7, FR-8: Readers, Reading Sessions, Milestones, Page progress)

## Description

Family members currently have only basic placeholder reader actions with browser prompts, lacking comprehensive reader profile customization (age group, roles), active reading session summaries, interactive page progress dialogs, completion history logs, and dedicated reader statistics.

Implement full reader profile lifecycle management (CRUD with age group/role and avatars), an aggregated family reading activity endpoint (`GET /api/v1/readers/activity`), reader reading statistics and history, smooth interactive Vuetify 3 dialogs for updating page progress and finishing books with celebrations, and seamless "Start Reading" integration across the book catalog and reader views.

## Requirements

- Given an existing book and reader, when a reading session is created and updated to `status: finished`, then the book's `read_count` increments by 1 and the completion is visible in reader stats.
- Given active reading sessions across multiple family members, when `GET /api/v1/readers/activity` is called, then all active reading sessions return with populated reader and book details in one response.
- Given the web frontend, when a family member updates their current page or finishes a book, the UI updates smoothly without browser `prompt`/`confirm` alerts and shows celebratory feedback.
- Given `pytest tests/`, all backend tests pass cleanly.

## Notes

- Decision: a standalone v6 build with no epic, already done when it was migrated on 2026-12-22.
