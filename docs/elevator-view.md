<!-- SPDX-FileCopyrightText: 2026 Kartoza (Pty) Ltd <info@kartoza.com> -->
<!-- SPDX-License-Identifier: GPL-3.0-or-later -->

# Elevator View

## The Problem

GIS professionals and cartographers need beautiful basemaps. Setting up vector
tile connections in QGIS requires knowing tile URLs, fetching style JSONs, and
manually configuring layers. This is tedious and error-prone.

## The Solution

The Kartoza World QGIS Plugin provides one-click access to 21 professionally
designed vector tile map styles from [world.kartoza.com](https://world.kartoza.com).
Install the plugin, click a menu item, and you have a fully-styled basemap.

## How It Works

```mermaid
sequenceDiagram
    participant U as User
    participant P as Plugin
    participant W as world.kartoza.com

    U->>P: Click "Add Classic"
    P->>W: GET /styles/classic.json
    W-->>P: MapBox GL Style JSON
    P->>P: Resolve relative URLs
    P->>P: Convert to QGIS renderer
    P->>U: Styled vector tile layer
```

## Key Numbers

| Metric | Value |
|--------|-------|
| **Styles available** | 21 |
| **Minimum QGIS version** | 3.28 |
| **External dependencies** | 0 |
| **Tile zoom range** | 0--14 |
| **Data source** | OpenStreetMap |

## Technology Stack

| Component | Technology |
|-----------|-----------|
| Tiles | OpenMapTiles vector tiles (PBF) |
| Styles | MapBox GL JSON |
| Rendering | QgsMapBoxGlStyleConverter |
| Layers | QgsVectorTileLayer |
| Networking | QgsNetworkAccessManager (async) |

## Who Is It For?

- **Cartographers** who want beautiful basemaps without configuration
- **GIS analysts** who need quick contextual backgrounds for their data
- **Educators** demonstrating vector tile capabilities in QGIS
- **Anyone** who appreciates good map design

## License

GPL-3.0-or-later. Free as in freedom, free as in beer.

---

Made with love by [Kartoza](https://kartoza.com) |
[Donate!](https://github.com/sponsors/kartoza) |
[GitHub](https://github.com/kartoza/kartoza-world-qgis)
