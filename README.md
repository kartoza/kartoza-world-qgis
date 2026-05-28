<!-- SPDX-FileCopyrightText: 2026 Kartoza (Pty) Ltd <info@kartoza.com> -->
<!-- SPDX-License-Identifier: GPL-3.0-or-later -->

<div align="center">

# Kartoza World QGIS Plugin

**21 stunning vector tile map styles from [world.kartoza.com](https://world.kartoza.com), one click away in QGIS.**

[![CI](https://github.com/kartoza/kartoza-world-qgis/actions/workflows/ci.yml/badge.svg)](https://github.com/kartoza/kartoza-world-qgis/actions/workflows/ci.yml)
[![Release](https://github.com/kartoza/kartoza-world-qgis/actions/workflows/release.yml/badge.svg)](https://github.com/kartoza/kartoza-world-qgis/actions/workflows/release.yml)
[![Documentation](https://github.com/kartoza/kartoza-world-qgis/actions/workflows/docs.yml/badge.svg)](https://kartoza.github.io/kartoza-world-qgis/)
[![REUSE](https://api.reuse.software/badge/github.com/kartoza/kartoza-world-qgis)](https://api.reuse.software/info/github.com/kartoza/kartoza-world-qgis)
[![License: GPL-3.0-or-later](https://img.shields.io/badge/License-GPL--3.0--or--later-blue.svg)](https://www.gnu.org/licenses/gpl-3.0)
[![GitHub release](https://img.shields.io/github/v/release/kartoza/kartoza-world-qgis)](https://github.com/kartoza/kartoza-world-qgis/releases)
[![QGIS](https://img.shields.io/badge/QGIS-%E2%89%A53.28-green.svg)](https://qgis.org)

</div>

---

## Overview

The Kartoza World QGIS Plugin brings the full collection of beautifully
curated vector tile map styles from [world.kartoza.com](https://world.kartoza.com)
directly into your QGIS projects. No configuration needed -- just click and map.

Each style is fetched as a MapBox GL style JSON and applied to a
`QgsVectorTileLayer` with full renderer and labeling support. All network
requests are asynchronous, so your QGIS interface stays responsive.

## Style Gallery

<table>
<tr>
<td align="center"><strong>Classic</strong></td>
<td align="center"><strong>Neon</strong></td>
<td align="center"><strong>Muted</strong></td>
<td align="center"><strong>African</strong></td>
</tr>
<tr>
<td align="center"><strong>Psychedelic</strong></td>
<td align="center"><strong>Sketch</strong></td>
<td align="center"><strong>Kartoza</strong></td>
<td align="center"><strong>Blueprint</strong></td>
</tr>
<tr>
<td align="center"><strong>Grayscale</strong></td>
<td align="center"><strong>Panopoly</strong></td>
<td align="center"><strong>Ye Olde</strong></td>
<td align="center"><strong>Sci-Fi</strong></td>
</tr>
<tr>
<td align="center"><strong>Biologic</strong></td>
<td align="center"><strong>Sketch 2</strong></td>
<td align="center"><strong>Noir</strong></td>
<td align="center"><strong>Pointillist</strong></td>
</tr>
<tr>
<td align="center"><strong>Places</strong></td>
<td align="center"><strong>Infrared</strong></td>
<td align="center"><strong>Matrix</strong></td>
<td align="center"><strong>Hazard</strong></td>
</tr>
<tr>
<td align="center" colspan="4"><strong>Beach Ball</strong></td>
</tr>
</table>

Preview all styles interactively at [world.kartoza.com](https://world.kartoza.com).

## Installation

### From QGIS Plugin Manager

1. Open QGIS (3.28+)
2. **Plugins** > **Manage and Install Plugins**
3. Search for **"Kartoza World"**
4. Click **Install Plugin**

### From GitHub Release

1. Download the latest `.zip` from [Releases](https://github.com/kartoza/kartoza-world-qgis/releases)
2. **Plugins** > **Manage and Install Plugins** > **Install from ZIP**
3. Select the downloaded file

### Development Install

```bash
nix develop
nix run .#install
```

## Usage

After installation, a **Kartoza World** menu appears in the QGIS menu bar.

| Action | What it does |
|--------|-------------|
| **Add All Styles** | Loads all 21 styles as separate vector tile layers |
| **Add {Style}** | Loads a single style as a vector tile layer |

Toggle layer visibility in the Layers panel to switch between basemap styles.

## Documentation

Full documentation is available at [kartoza.github.io/kartoza-world-qgis](https://kartoza.github.io/kartoza-world-qgis/):

- [User Guide](https://kartoza.github.io/kartoza-world-qgis/user-guide/) -- Installation and usage
- [Administrator Guide](https://kartoza.github.io/kartoza-world-qgis/admin-guide/) -- Deployment and network requirements
- [Developer Guide](https://kartoza.github.io/kartoza-world-qgis/developer-guide/) -- Development setup and architecture
- [Contributing Guide](https://kartoza.github.io/kartoza-world-qgis/contributing/) -- How to contribute

## Development

```bash
# Enter the reproducible development environment
nix develop

# Install pre-commit hooks
pre-commit install

# Available commands
nix run .#test       # Run test suite
nix run .#lint       # Run all linters
nix run .#format     # Auto-format code
nix run .#package    # Build plugin ZIP
nix run .#install    # Install to local QGIS
nix run .#docs       # Build documentation
```

## Security

- Static analysis via [Bandit](https://bandit.readthedocs.io/) and [Bearer](https://bearer.com/)
- CVE scanning via [Trivy](https://trivy.dev/)
- SBOM generation via [Syft](https://github.com/anchore/syft)
- License audit and [REUSE](https://reuse.software/) compliance
- See [SECURITY.md](SECURITY.md) for vulnerability reporting

## Data Sources & Attribution

- Vector tiles: [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors
- Tile schema: [OpenMapTiles](https://openmaptiles.org/)
- Icons: [Maki](https://labs.mapbox.com/maki-icons/) & [Temaki](https://ideditor.github.io/temaki/) (CC0)
- Natural boundaries: [Natural Earth](https://www.naturalearthdata.com/)

## License

This project is licensed under the [GPL-3.0-or-later](LICENSE).
All files are [REUSE](https://reuse.software/) compliant.

## Support

- [Documentation](https://kartoza.github.io/kartoza-world-qgis/)
- [Bug Reports](https://github.com/kartoza/kartoza-world-qgis/issues)
- [Feature Requests](https://github.com/kartoza/kartoza-world-qgis/issues/new?template=feature_request.md)
- Commercial support: [kartoza.com](https://kartoza.com)

---

<div align="center">

Made with love by [Kartoza](https://kartoza.com) | [Donate!](https://github.com/sponsors/kartoza) | [GitHub](https://github.com/kartoza/kartoza-world-qgis)

</div>
