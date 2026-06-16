# ARCHITECTURE.md

## 1. System Overview

This system is a **civic exposure platform** designed around one core requirement:

> Civic reports must remain visible, structured, and geographically meaningful without being drowned out by algorithmic feeds or engagement-driven ranking.

The architecture prioritizes:
- deterministic visibility rules
- low-noise data structures
- strong geographic anchoring
- simplicity in the initial MVP

The system is built as a **modular web application with a clean separation between ingestion, storage, ranking logic, and presentation**.

---

## 2. High-Level Architecture

The system is composed of four main layers:

### 2.1 Client Layer (Frontend)
Responsible for:
- submitting reports
- viewing civic reports
- map-based exploration
- filtering by category, severity, and location

Tech assumption:
- React / Next.js
- Map visualization (Leaflet or Mapbox)

---

### 2.2 API Layer (Backend)
Responsible for:
- receiving and validating reports
- serving report data to clients
- enforcing visibility rules
- handling authentication (basic in MVP)

Tech:
- FastAPI (Python)

Core principle:
> The backend is not “social logic heavy” — it is rules-driven and predictable.

---

### 2.3 Data Layer (Database)
Responsible for:
- storing civic reports
- storing users (minimal in MVP)
- storing geospatial data
- tracking report lifecycle / visibility windows

Tech:
- PostgreSQL
- PostGIS extension for geospatial queries

---

### 2.4 Visibility Engine (Core Logic Layer)
This is the most important part of the system.

It determines:
- what is shown
- where it is shown
- how long it remains visible

It is NOT a machine learning ranking system in v1.

Instead it uses deterministic rules:

#### Inputs:
- timestamp
- location distance from user
- severity level
- category type
- report age

#### Output:
- visibility score (simple computed value)
- display priority bucket
- expiration / decay state

Core philosophy:

> Visibility is a function of relevance and time, not engagement.

---

## 3. Core Data Model

### 3.1 Report

```text
Report
- id (UUID)
- title (optional short label)
- description (text)
- category (enum: safety, infrastructure, health, governance, other)
- severity (1–5 scale)
- location (lat, long)
- created_at (timestamp)
- expires_at (timestamp)
- media_url (optional)
- status (active | archived | flagged)