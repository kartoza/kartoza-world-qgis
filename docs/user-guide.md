<!-- SPDX-FileCopyrightText: 2026 Kartoza (Pty) Ltd <info@kartoza.com> -->
<!-- SPDX-License-Identifier: GPL-3.0-or-later -->

# User Guide

## Installation

### From QGIS Plugin Manager (Recommended)

1. Open QGIS (version 3.28 or later)
2. Navigate to **Plugins** > **Manage and Install Plugins**
3. Search for **"Kartoza World"**
4. Click **Install Plugin**
5. The **Kartoza World** menu appears in the menu bar

### From GitHub Release

1. Go to [Releases](https://github.com/kartoza/kartoza-world-qgis/releases)
2. Download the latest `kartoza-world-X.Y.Z.zip`
3. In QGIS: **Plugins** > **Manage and Install Plugins** > **Install from ZIP**
4. Select the downloaded file
5. Click **Install Plugin**

### Development Install

```bash
nix develop
nix run .#install
# Restart QGIS
```

## Usage

### Adding a Single Style

1. Click the **Kartoza World** menu in the QGIS menu bar
2. Select any style (e.g. **Add Classic**)
3. Wait briefly while the style is fetched from world.kartoza.com
4. The styled vector tile layer appears in your Layers panel

!!! tip
    The style is fetched asynchronously -- you can continue working in QGIS
    while it loads.

### Adding All Styles

1. Click **Kartoza World** > **Add All Styles**
2. All 21 styles are added as separate layers
3. Toggle visibility in the Layers panel to compare

### Switching Between Styles

Each style is a separate layer. Use the checkboxes in the Layers panel
to show/hide styles. Drag layers to reorder them.

!!! note
    Vector tile layers can use significant memory when all 21 are loaded.
    Consider removing styles you aren't using.

### Removing a Style

Right-click the layer in the Layers panel and select **Remove Layer**.

## Requirements

| Requirement | Details |
|-------------|---------|
| **QGIS version** | 3.28 or later |
| **Internet** | Required (tiles served from world.kartoza.com) |
| **Proxy** | Uses QGIS proxy settings automatically |

## Troubleshooting

### "Failed to fetch style" Error

- Check your internet connection
- Verify that `world.kartoza.com` is accessible
- Check QGIS proxy settings under **Settings** > **Options** > **Network**

### Layer Appears But Has No Styling

- The MapBox GL style conversion may have had warnings
- Check the QGIS message bar for details
- Some advanced style features may not be fully supported by QGIS

### Plugin Not Showing in Menu

- Ensure the plugin is enabled in **Plugins** > **Manage and Install Plugins**
- Check the **Installed** tab and enable **Kartoza World**

---

Made with love by [Kartoza](https://kartoza.com) |
[Donate!](https://github.com/sponsors/kartoza) |
[GitHub](https://github.com/kartoza/kartoza-world-qgis)
