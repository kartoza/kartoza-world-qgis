# SPDX-FileCopyrightText: 2026 Kartoza (Pty) Ltd <info@kartoza.com>
# SPDX-License-Identifier: GPL-3.0-or-later

"""Tests for the Kartoza World styles module."""

import re

from kartoza_world.styles import BASE_URL, STYLES, TILE_URL, style_url


def test_styles_count():
    """Verify that all 22 styles are defined (21 styled + 1 unstyled)."""
    assert len(STYLES) == 22


def test_style_url_format():
    """Verify that style URLs point to world.kartoza.com and end with .json."""
    for slug, _, _bg in STYLES:
        if slug is None:
            continue
        url = style_url(slug)
        assert url.startswith(BASE_URL)
        assert url.endswith(f"{slug}.json")


def test_tile_url_has_placeholders():
    """Verify that the tile URL contains z/x/y placeholders."""
    assert "{z}" in TILE_URL
    assert "{x}" in TILE_URL
    assert "{y}" in TILE_URL


def test_style_slugs_are_lowercase():
    """Verify that all style slugs are lowercase."""
    for slug, _, _bg in STYLES:
        if slug is None:
            continue
        assert slug == slug.lower()


def test_no_duplicate_slugs():
    """Verify that all non-None style slugs are unique."""
    slugs = [s for s, _, _bg in STYLES if s is not None]
    assert len(slugs) == len(set(slugs))


def test_no_duplicate_names():
    """Verify that all display names are unique."""
    names = [n for _, n, _bg in STYLES]
    assert len(names) == len(set(names))


def test_base_url_is_https():
    """Verify that the base URL uses HTTPS."""
    assert BASE_URL.startswith("https://")


def test_tile_url_uses_pbf():
    """Verify that vector tiles use the PBF format."""
    assert TILE_URL.endswith(".pbf")


def test_all_styles_have_valid_hex_colors():
    """Verify that all background colors are valid hex strings."""
    hex_pattern = re.compile(r"^#[0-9a-fA-F]{6}$")
    for _, name, bg_color in STYLES:
        assert hex_pattern.match(bg_color), (
            f"Style '{name}' has invalid background color: {bg_color}"
        )
