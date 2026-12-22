---
type: story
title: "Scaffold Full-Stack Project (Backend + Frontend + DB Structure)"
after: []
refined: true
hitl: false
risk: low
---

# Scaffold Full-Stack Project (Backend + Frontend + DB Structure)

## Description

Pothi Parivaar currently has planning documents and architecture specifications, but lacks the core runnable full-stack codebase, database layer, API endpoints, frontend application scaffold, and Hermes skill integration.

Scaffold the complete Layered Modular Monolith structure: FastAPI backend with SQLite (WAL mode) and SQLModel models, API routers for books, readers, locations, isbn, and hermes, a Vue 3 + Vuetify 3 frontend with Vite proxy, the standalone Hermes skill stub, and backend test suites.

## Requirements

- Given a fresh environment with installed dependencies, when `pytest tests/` is run, then all backend tests pass successfully.
- Given the FastAPI backend running on port 8000, when `GET /api/health` is requested, then a 200 response with JSON `{"status": "ok", "app": "pothi-parivaar"}` is returned.
- Given the SQLite database initialized, when a book is created via `POST /api/v1/books`, then the record is saved to `data/pothi.db` and retrieved via `GET /api/v1/books`.
- Given the frontend project, when `npm run build` is executed, then Vite builds static production assets without errors.
- Given `hermes_skill/pothi_skill.py`, when imported and called, then it interacts cleanly with the API client functions.

## Notes

- Decision: a standalone v6 build with no epic, already done when it was migrated on 2026-12-22.
