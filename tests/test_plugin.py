# SPDX-FileCopyrightText: 2026 Kartoza (Pty) Ltd <info@kartoza.com>
# SPDX-License-Identifier: GPL-3.0-or-later

"""Tests for the Kartoza World plugin URL resolution logic."""

from kartoza_world.plugin import KartozaWorldPlugin
from kartoza_world.styles import BASE_URL


def test_resolve_style_urls_sources():
    """Verify that relative tile URLs are resolved to absolute."""
    style = {
        "sources": {
            "planet": {
                "tiles": ["/services/planet/tiles/{z}/{x}/{y}.pbf"],
            }
        }
    }
    resolved = KartozaWorldPlugin._resolve_style_urls(style)
    assert resolved["sources"]["planet"]["tiles"][0] == (
        f"{BASE_URL}/services/planet/tiles/{{z}}/{{x}}/{{y}}.pbf"
    )


def test_resolve_style_urls_glyphs():
    """Verify that relative glyph URLs are resolved to absolute."""
    style = {"glyphs": "/fonts/{fontstack}/{range}.pbf"}
    resolved = KartozaWorldPlugin._resolve_style_urls(style)
    assert resolved["glyphs"] == f"{BASE_URL}/fonts/{{fontstack}}/{{range}}.pbf"


def test_resolve_style_urls_sprite():
    """Verify that relative sprite URLs are resolved to absolute."""
    style = {"sprite": "/sprites/icons"}
    resolved = KartozaWorldPlugin._resolve_style_urls(style)
    assert resolved["sprite"] == f"{BASE_URL}/sprites/icons"


def test_resolve_style_urls_absolute_unchanged():
    """Verify that already-absolute URLs are not modified."""
    style = {
        "sources": {
            "test": {
                "tiles": ["https://example.com/tiles/{z}/{x}/{y}.pbf"],
            }
        },
        "glyphs": "https://example.com/fonts/{fontstack}/{range}.pbf",
        "sprite": "https://example.com/sprites/icons",
    }
    resolved = KartozaWorldPlugin._resolve_style_urls(style)
    assert (
        resolved["sources"]["test"]["tiles"][0]
        == "https://example.com/tiles/{z}/{x}/{y}.pbf"
    )
    assert (
        resolved["glyphs"]
        == "https://example.com/fonts/{fontstack}/{range}.pbf"
    )
    assert resolved["sprite"] == "https://example.com/sprites/icons"


def test_resolve_style_urls_empty_dict():
    """Verify that an empty style dict is handled gracefully."""
    resolved = KartozaWorldPlugin._resolve_style_urls({})
    assert resolved == {}


def test_resolve_style_urls_source_url_field():
    """Verify that a relative 'url' field in sources is resolved."""
    style = {
        "sources": {
            "test": {
                "url": "/services/test/tilejson.json",
            }
        }
    }
    resolved = KartozaWorldPlugin._resolve_style_urls(style)
    assert (
        resolved["sources"]["test"]["url"]
        == f"{BASE_URL}/services/test/tilejson.json"
    )
