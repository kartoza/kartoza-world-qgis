<!-- SPDX-FileCopyrightText: 2026 Kartoza (Pty) Ltd <info@kartoza.com> -->
<!-- SPDX-License-Identifier: GPL-3.0-or-later -->

# Administrator Guide

## Network Requirements

The plugin requires outbound HTTPS access to `world.kartoza.com` on port 443.

### Endpoints Accessed

| Endpoint | Purpose |
|----------|---------|
| `https://world.kartoza.com/styles/{name}.json` | Style definitions (fetched on demand) |
| `https://world.kartoza.com/services/planet/tiles/{z}/{x}/{y}.pbf` | Vector tiles |
| `https://world.kartoza.com/fonts/{fontstack}/{range}.pbf` | Font glyphs for labels |
| `https://world.kartoza.com/sprites/icons` | Map icon sprite sheets |

### Bandwidth Considerations

- Style JSON files are small (~50--100 KB each)
- Vector tiles are loaded on demand as the user pans and zooms
- Tile sizes vary from ~1 KB (ocean) to ~200 KB (dense urban areas)
- QGIS caches tiles locally, reducing repeat bandwidth

## Proxy Configuration

The plugin uses QGIS's built-in `QgsNetworkAccessManager`, so proxy settings
configured in **Settings** > **Options** > **Network** are respected
automatically.

For system-wide proxy configuration, set the standard environment variables:

```bash
export HTTPS_PROXY=http://proxy.example.com:8080
export NO_PROXY=localhost,127.0.0.1
```

## Bulk Deployment

### Manual Deployment

Copy the `kartoza_world/` directory to the QGIS plugins folder on each
workstation:

| OS | Plugins Path |
|----|-------------|
| Linux | `~/.local/share/QGIS/QGIS3/profiles/default/python/plugins/` |
| macOS | `~/Library/Application Support/QGIS/QGIS3/profiles/default/python/plugins/` |
| Windows | `%APPDATA%\QGIS\QGIS3\profiles\default\python\plugins\` |

### Automated Deployment

Use configuration management tools (Ansible, Puppet, etc.) to distribute
the `kartoza_world/` directory to the appropriate path.

### QGIS Custom Plugin Repository

You can host the plugin ZIP on an internal server and configure QGIS to
use it as a custom plugin repository. See the
[QGIS documentation](https://docs.qgis.org/latest/en/docs/pyqgis_developer_cookbook/plugins/plugins.html#publishing-your-plugin)
for details.

## Offline Usage

The plugin requires internet access to fetch styles and tiles. For air-gapped
environments, consider:

1. Pre-loading styles and caching tiles using QGIS tile download tools
2. Hosting a mirror of the tile service on your internal network

---

Made with love by [Kartoza](https://kartoza.com) |
[Donate!](https://github.com/sponsors/kartoza) |
[GitHub](https://github.com/kartoza/kartoza-world-qgis)
