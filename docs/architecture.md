<!-- SPDX-FileCopyrightText: 2026 Kartoza (Pty) Ltd <info@kartoza.com> -->
<!-- SPDX-License-Identifier: GPL-3.0-or-later -->

# Architecture

## Component Diagram

```mermaid
graph TD
    subgraph QGIS
        A[Menu Bar] --> B[Kartoza World Menu]
        B --> C[QAction per style]
        C --> D[KartozaWorldPlugin._add_style]
        D --> E[QgsNetworkAccessManager]
        E --> F[_on_style_fetched callback]
        F --> G[QgsMapBoxGlStyleConverter]
        G --> H[QgsVectorTileLayer]
        H --> I[QgsProject.addMapLayer]
    end

    subgraph world.kartoza.com
        J[/styles/slug.json]
        K[/services/planet/tiles/z/x/y.pbf]
        L[/fonts/fontstack/range.pbf]
        M[/sprites/icons]
    end

    E -.->|GET| J
    H -.->|tile requests| K
    H -.->|glyph requests| L
    H -.->|sprite requests| M
```

## Sequence Diagram

```mermaid
sequenceDiagram
    participant User
    participant Menu as Kartoza World Menu
    participant Plugin as KartozaWorldPlugin
    participant NAM as QgsNetworkAccessManager
    participant Server as world.kartoza.com
    participant Converter as QgsMapBoxGlStyleConverter
    participant Project as QgsProject

    User->>Menu: Click "Add Classic"
    Menu->>Plugin: triggered signal
    Plugin->>NAM: GET /styles/classic.json
    NAM->>Server: HTTPS request
    Server-->>NAM: Style JSON response
    NAM-->>Plugin: finished signal
    Plugin->>Plugin: _resolve_style_urls()
    Plugin->>Plugin: Create QgsVectorTileLayer
    Plugin->>Converter: convert(style_json)
    Converter-->>Plugin: renderer + labeling
    Plugin->>Plugin: layer.setRenderer()
    Plugin->>Plugin: layer.setLabeling()
    Plugin->>Project: addMapLayer(layer)
    Project-->>User: Layer visible on map
```

## Module Responsibilities

### `__init__.py`

Entry point. Exports `classFactory()` which QGIS calls to instantiate the
plugin.

### `styles.py`

Pure data module. Contains:

- `BASE_URL` -- the world.kartoza.com origin
- `TILE_URL` -- the vector tile endpoint with `{z}/{x}/{y}` placeholders
- `STYLES` -- list of 21 `(slug, display_name)` tuples
- `style_url()` -- helper to build a style JSON URL from a slug

### `plugin.py`

The `KartozaWorldPlugin` class handles:

1. **`initGui()`** -- Creates the menu with one action per style
2. **`unload()`** -- Removes the menu and cleans up
3. **`_add_style()`** -- Initiates async fetch of a style JSON
4. **`_on_style_fetched()`** -- Processes the response, creates and styles
   the layer
5. **`_resolve_style_urls()`** -- Converts relative URLs in the style JSON
   to absolute URLs

## Design Decisions

### Async Network Requests

All style fetches use `QgsNetworkAccessManager.get()` with a `finished`
signal callback. This prevents the QGIS UI from freezing during network
requests.

### Style JSON Resolution

The style JSONs from world.kartoza.com use relative URLs (`/services/...`,
`/fonts/...`, `/sprites/...`). These must be resolved to absolute URLs
before QGIS can use them.

### No External Dependencies

The plugin uses only QGIS and Qt APIs. No pip packages are required at
runtime, making installation simple and reliable.

### No Local State

The plugin doesn't store any configuration or state. Each style is fetched
fresh from the server. This keeps the plugin simple and ensures users
always get the latest styles.

---

Made with love by [Kartoza](https://kartoza.com) |
[Donate!](https://github.com/sponsors/kartoza) |
[GitHub](https://github.com/kartoza/kartoza-world-qgis)
