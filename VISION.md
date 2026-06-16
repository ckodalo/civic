# VISION.md

## 1. Project Overview

This project is a **civic exposure platform** designed to ensure that important real-world incidents reported by citizens are **immediately visible, hard to ignore, and not buried by algorithmic noise**.

Unlike traditional social media platforms where posts compete for attention and quickly disappear in feeds, this system prioritizes **structured visibility and persistence of civic reports**.

The core idea is:

> If something important happens, it should stay visible long enough for the right people to see it.

---

## 2. Core Idea

Modern social platforms optimize for engagement, not importance.

This creates a problem:
- Critical civic reports get drowned out by entertainment content
- Visibility depends on likes, shares, or algorithmic ranking
- Important information decays quickly in feeds

This platform reverses that dynamic by making **importance and structure—not engagement—the driver of visibility**.

---

## 3. Primary Goal

Ensure that every civic report:
- is clearly surfaced
- remains visible for an appropriate duration
- is not suppressed by unrelated content
- is easy to discover by location and category

---

## 4. Key Principle: Anti-Noise Design

The system is built on a strict principle:

> Civic truth should not compete with entertainment for attention.

This means:
- No engagement-based ranking (likes, comments as ranking signals)
- No infinite algorithmic feeds designed for addictive scrolling
- No content dilution through unrelated posts

Instead, visibility is structured and intentional.

---

## 5. Target Users

- Citizens reporting incidents
- Journalists seeking field reports
- NGOs and civic response organizations
- Local communities monitoring their environment

---

## 6. Core Features (High Level)

### 6.1 Report Submission
Users submit structured incident reports:
- location
- category (e.g., safety, infrastructure, public service issue)
- severity level
- timestamp
- optional media

---

### 6.2 Visibility-Centered Feed (Core Feature)

Instead of a social feed, the system uses a **prioritized exposure stream**:

- Reports are displayed based on:
  - recency
  - severity
  - geographic relevance

Key idea:
> Important reports stay surfaced longer; less important ones decay predictably.

---

### 6.3 Geographic Surfacing
- Reports are anchored to locations
- Users see what is happening around them first
- Map-first interface is central

---

### 6.4 Persistence Window
- Reports do not disappear quickly
- Each report has a visibility lifespan
- Lifespan depends on severity and category

---

## 7. Non-Goals

- No engagement-based ranking (likes, shares, comments)
- No entertainment-driven feed optimization
- No influencer or follower mechanics
- No algorithmic content recommendation optimized for “watch time”

---

## 8. System Philosophy

The system is built around three principles:

### 1. Visibility over virality
What matters should stay visible.

### 2. Structure over noise
Information is stored and displayed in structured form, not free-form social posts.

### 3. Geographic truth anchoring
Reality is local — the system reflects physical location first.

---

## 9. Long-Term Vision

Over time, this system becomes:
- A civic visibility layer for cities
- A real-time map of public conditions
- A counterbalance to attention-driven social media
- A tool for accountability in public systems

---

## 10. Technical Direction (initial assumption)

- Backend: FastAPI
- Database: PostgreSQL (with geospatial support like PostGIS)
- Frontend: React / Next.js
- Map layer: Leaflet or Mapbox
- Core data model: event-centric (not post-centric)