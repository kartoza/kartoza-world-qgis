<!-- SPDX-FileCopyrightText: 2026 Kartoza (Pty) Ltd <info@kartoza.com> -->
<!-- SPDX-License-Identifier: GPL-3.0-or-later -->

# Kartoza World QGIS Plugin -- Specification

## Overview

A QGIS plugin that exposes the collection of vector tile map styles available
at world.kartoza.com as easily accessible layers within QGIS.

## Architecture

```mermaid
graph TD
    A[QGIS Menu Bar] --> B[Kartoza World Menu]
    B --> C[Add All Styles]
    B --> D[Add Individual Style]
    D --> E[Fetch Style JSON via QgsNetworkAccessManager]
    E --> F[Resolve Relative URLs]
    F --> G[Create QgsVectorTileLayer]
    G --> H[Convert MapBox GL Style via QgsMapBoxGlStyleConverter]
    H --> I[Add Layer to QgsProject]
```

## User Stories

### US-1: Add a single map style

**As a** QGIS user
**I want to** select a Kartoza World style from a menu
**So that** I get a styled vector tile basemap layer added to my project

**Acceptance Criteria:**

- Menu item exists for each of the 21 styles
- Clicking adds a vector tile layer with the correct styling
- Layer name includes the style name (format: "Kartoza World - {Name}")
- User sees a success message in the message bar
- Network request is asynchronous (UI remains responsive)

### US-2: Add all map styles

**As a** QGIS user
**I want to** add all styles at once
**So that** I can quickly compare different styles

**Acceptance Criteria:**

- "Add All Styles" menu item exists at the top of the menu
- All 21 styles are added as separate layers
- Each layer has correct styling applied

### US-3: Clean plugin lifecycle

**As a** QGIS user
**I want** the plugin to clean up after itself when unloaded
**So that** no orphaned menus remain

**Acceptance Criteria:**

- Menu is removed on plugin unload
- No memory leaks from dangling signal connections
- Plugin can be loaded and unloaded repeatedly without issues

### US-4: Error handling

**As a** QGIS user
**I want** clear feedback when something goes wrong
**So that** I can diagnose connectivity or compatibility issues

**Acceptance Criteria:**

- Network errors show a warning in the QGIS message bar
- JSON parse errors show a warning in the message bar
- Invalid layers show a warning in the message bar
- Partial style conversion still applies available renderer/labeling

## Functional Requirements

### FR-1: Style Source

- Base URL: `https://world.kartoza.com`
- Tile URL: `https://world.kartoza.com/services/planet/tiles/{z}/{x}/{y}.pbf`
- Style JSON: `https://world.kartoza.com/styles/{slug}.json`
- Glyph URL: `https://world.kartoza.com/fonts/{fontstack}/{range}.pbf`
- Sprite URL: `https://world.kartoza.com/sprites/icons`
- Zoom range: 0--14

### FR-2: Supported Styles (21 total)

classic, neon, muted, african, psychedelic, sketch, kartoza, blueprint,
grayscale, panopoly, ye-olde, sci-fi, biologic, sketch-2, noir, pointillist,
places, infrared, matrix, hazard, beach-ball

### FR-3: Style Application

- Style JSON is fetched asynchronously via QGIS network access manager
- Relative URLs in style JSON are resolved to absolute URLs
- MapBox GL style is converted using `QgsMapBoxGlStyleConverter`
- Both renderer and labeling are applied to the `QgsVectorTileLayer`

### FR-4: Error Handling

- Network errors: warning in message bar with error string
- JSON parse errors: warning in message bar with exception detail
- Invalid layers: warning in message bar
- Partial style conversion: info message, still applies what succeeds

## Technical Requirements

### TR-1: QGIS Compatibility

- Minimum QGIS version: 3.28
- Uses `QgsVectorTileLayer` (available since QGIS 3.14)
- Uses `QgsMapBoxGlStyleConverter` (available since QGIS 3.16)

### TR-2: Dependencies

- No external Python dependencies beyond QGIS/Qt
- Network access to world.kartoza.com required at runtime

### TR-3: Async Operations

- All network requests use `QgsNetworkAccessManager.get()`
- Responses handled via Qt signal/slot (`QNetworkReply.finished`)
- UI remains responsive during style fetch

### TR-4: Code Quality

- Google-style docstrings on all public interfaces
- SPDX license headers on all source files (REUSE compliant)
- PEP 8 enforced by ruff/black
- Security scanned by bandit and Bearer
- Pre-commit hooks for all checks

### TR-5: CI/CD Pipeline

- Lint and format checks (ruff, black, isort, codespell, pydocstyle)
- Unit tests (pytest)
- REUSE license compliance
- Security analysis (bandit, Bearer, Trivy CVE scan)
- SBOM generation (Syft)
- License audit
- Plugin ZIP artifact (7-day retention for PRs, permanent for releases)
- Documentation published to GitHub Pages

### TR-6: Project Governance

- Main branch protection (require PR reviews, passing CI)
- wimpysworld/tailor integration for community health files
- Issue templates (bug report, feature request)
- PR template with checklist
- Contributing guide, Code of Conduct, Security Policy

## Version

- Current: 0.1.0
