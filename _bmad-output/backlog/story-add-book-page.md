---
type: story
title: "Add Book as a full page"
after: []
refined: true
hitl: false
risk: low
---

# Add Book as a full page

## Description

Add Book is a `v-dialog` (`max-width="650"`, not scrollable). On small screens the form is clipped and cannot be scrolled to ISBN lookup, authors, location, or Save.

Add Book is always a normal app view (same shell as Catalog / Honorifics). Remove the add-book dialog on all screen sizes. Book detail/edit stays a dialog.

## Requirements

- Given any screen size, when Add Book is opened, then the user gets a scrolling page in the app shell, not a modal overlay.
- Given a successful Save to Library, when persist completes, then Catalog is shown and book lists refresh.
- Given a successful Save & Add Next, when persist completes, then the user remains on Add Book with an empty form.
- Given Book Detail, when a catalog book is opened, then edit/view is still `BookDetailDialog`.

## Notes

- Decision: a standalone v6 build with no epic, already done when it was migrated on 2026-12-22.
