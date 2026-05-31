# SPDX-FileCopyrightText: 2026 Kartoza (Pty) Ltd <info@kartoza.com>
# SPDX-License-Identifier: GPL-3.0-or-later

"""Tests for Kartoza World plugin constants and connection logic.

These tests avoid importing qgis modules so they can run outside QGIS.
"""

import os

from kartoza_world.styles import BACKGROUND_TIF, STYLES, TILE_URL, style_url

CONNECTION_PREFIX = "qgis/connections-vector-tile"
CONNECTION_GROUP = "Kartoza World"


def test_connection_names_are_unique():
    """Verify that generated connection names are all unique."""
    names = [f"{CONNECTION_GROUP} - {name}" for _, name, _bg in STYLES]
    assert len(names) == len(set(names))


def test_all_styled_entries_have_style_urls():
    """Verify that every styled entry produces a valid style URL."""
    for slug, _, _bg in STYLES:
        if slug is None:
            continue
        url = style_url(slug)
        assert url.startswith("https://")
        assert slug in url


def test_unstyled_entry_exists():
    """Verify that an unstyled entry with None slug exists."""
    unstyled = [(s, n) for s, n, _bg in STYLES if s is None]
    assert len(unstyled) == 1
    assert unstyled[0][1] == "Unstyled"


def test_tile_url_is_absolute():
    """Verify the tile URL is absolute HTTPS."""
    assert TILE_URL.startswith("https://")


def test_connection_key_format():
    """Verify the QSettings key format for each connection."""
    for _, display_name, _bg in STYLES:
        name = f"{CONNECTION_GROUP} - {display_name}"
        key = f"{CONNECTION_PREFIX}/{name}/url"
        assert "qgis/connections-vector-tile/Kartoza World" in key


def test_background_tif_exists():
    """Verify that the background raster file exists."""
    assert os.path.isfile(BACKGROUND_TIF)
