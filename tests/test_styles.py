# SPDX-FileCopyrightText: 2026 Kartoza (Pty) Ltd <info@kartoza.com>
# SPDX-License-Identifier: GPL-3.0-or-later

"""Tests for the Kartoza World styles module."""

from kartoza_world.styles import BASE_URL, STYLES, TILE_URL, style_url


def test_styles_count():
    """Verify that all 21 styles are defined."""
    assert len(STYLES) == 21


def test_style_url_format():
    """Verify that style URLs point to world.kartoza.com and end with .json."""
    for slug, _ in STYLES:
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
    for slug, _ in STYLES:
        assert slug == slug.lower()


def test_no_duplicate_slugs():
    """Verify that all style slugs are unique."""
    slugs = [s for s, _ in STYLES]
    assert len(slugs) == len(set(slugs))


def test_no_duplicate_names():
    """Verify that all display names are unique."""
    names = [n for _, n in STYLES]
    assert len(names) == len(set(names))


def test_base_url_is_https():
    """Verify that the base URL uses HTTPS."""
    assert BASE_URL.startswith("https://")


def test_tile_url_uses_pbf():
    """Verify that vector tiles use the PBF format."""
    assert TILE_URL.endswith(".pbf")
