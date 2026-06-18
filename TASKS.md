# TASKS.md

## Phase 0: Project Setup

- Initialize FastAPI backend project
- Create base folder structure:
  - app/
  - app/api/
  - app/models/
  - app/services/
  - app/db/
  - app/core/
  - app/media/

- Set up virtual environment and requirements.txt
- Add PostgreSQL connection (SQLAlchemy or async equivalent)
- Add .env configuration support

---

## Phase 1: Core Data Model (Incident System)

### 1.1 IncidentPost model

Create database table:

IncidentPost:
- id (UUID)
- user_id (optional for MVP)
- title (optional)
- description (text, required)
- category (enum: safety, infrastructure, health, governance, other)
- severity (integer 1–5)
- latitude (float)
- longitude (float)
- created_at (timestamp)
- expires_at (timestamp)
- status (active | archived | flagged)

---

### 1.2 Media model

Create separate table for media attachments:

Media:
- id (UUID)
- incident_id (foreign key → IncidentPost)
- file_url (string)
- media_type (image | video)
- created_at (timestamp)

---

### 1.3 Database setup

- Configure PostgreSQL connection
- Add ORM models
- Add migration system (Alembic or equivalent)

---

## Phase 2: Incident Creation System (Core Feature)

### 2.1 Create Incident Endpoint

- Implement POST /incidents
- Accept:
  - description
  - category
  - severity
  - latitude
  - longitude
  - optional title

- Validate input data
- Store IncidentPost in database
- Auto-generate:
  - created_at
  - expires_at based on severity rules

---

### 2.2 Severity-based expiry rules

Implement logic:
- Severity 5 → 72 hours visibility
- Severity 4 → 48 hours
- Severity 3 → 36 hours
- Severity 2 → 24 hours
- Severity 1 → 12 hours

---

## Phase 3: Media Upload System

### 3.1 File upload endpoint

- Implement POST /media/upload
- Accept:
  - image files
  - video files

- Store files in:
  - local storage (MVP phase)

- Return:
  - file_url
  - media_type

---

### 3.2 Link media to incidents

- Allow associating uploaded media with incident:
  - POST /incidents/{id}/media

- Store mapping in Media table

---

### 3.3 Media validation

- Restrict file types:
  - images: jpg, png, webp
  - videos: mp4, webm

- Enforce file size limits

---

## Phase 4: Incident Retrieval System (Geo-aware)

### 4.1 Basic feed endpoint

- Implement GET /incidents
- Support query params:
  - latitude
  - longitude
  - radius

- Return incidents sorted by:
  - severity
  - recency
  - proximity (basic scoring initially)

---

### 4.2 Map query optimization

- Prepare for PostGIS integration
- Ensure geospatial indexing strategy is defined

---

## Phase 5: Visibility Engine (Rule-based)

### 5.1 Visibility scoring function

Implement deterministic scoring:

- severity weight
- time decay factor
- distance factor

No engagement-based signals allowed.

---

### 5.2 Feed endpoint (structured exposure)

- Implement GET /feed
- Return:
  - ordered incidents
  - grouped by severity
  - filtered by geography

---

## Phase 6: Health + System Integrity

- Implement GET /health endpoint
- Add global error handling middleware
- Add request validation layer
- Ensure consistent API response format

---

## Phase 7: Constraints Enforcement (Critical)

- Ensure system does NOT include:
  - likes
  - comments
  - shares
  - follower graph
  - engagement-based ranking

- Enforce:
  > visibility is based only on time, severity, and geography

---

## Phase 8: Frontend Readiness (API Contract Layer)

- Ensure all endpoints return clean JSON
- Standardize response structure:
  - success
  - data
  - error (if any)

- Add pagination support for feeds

---

## FINAL RULE

- Build strictly in order of phases
- Do not implement future phases early
- Keep system event-driven (incident-centric, not social-centric)