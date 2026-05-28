# SPDX-FileCopyrightText: 2026 Kartoza (Pty) Ltd <info@kartoza.com>
# SPDX-License-Identifier: GPL-3.0-or-later

"""Kartoza World QGIS Plugin.

Provides vector tile map styles from world.kartoza.com as QGIS layers.
"""


def classFactory(iface):  # noqa: N802
    """Create and return the plugin instance.

    This is the standard QGIS plugin entry point called by the
    QGIS plugin loader.

    Args:
        iface: A ``QgisInterface`` instance providing access to the
            QGIS application interface.

    Returns:
        A ``KartozaWorldPlugin`` instance.
    """
    from .plugin import KartozaWorldPlugin

    return KartozaWorldPlugin(iface)
