# SPDX-FileCopyrightText: 2026 Kartoza (Pty) Ltd <info@kartoza.com>
# SPDX-License-Identifier: GPL-3.0-or-later

"""Style definitions for Kartoza World vector tile layers.

Contains the base URLs, tile endpoint, and the complete catalogue of
map styles served by world.kartoza.com, including background colours
used to create the land-fill raster layer beneath each style.
"""

import os

BASE_URL = "https://world.kartoza.com"
TILE_URL = f"{BASE_URL}/services/planet/tiles/{{z}}/{{x}}/{{y}}.pbf"
BACKGROUND_TIF = os.path.join(os.path.dirname(__file__), "data", "background.tif")

# Each entry is a tuple of (slug, display_name, background_color).
# The slug is used to construct the style JSON URL.
# A slug of None means no style (unstyled / raw tiles).
# The background_color is the MapBox GL background layer colour.
STYLES = [
    (None, "Unstyled", "#ffffff"),
    ("classic", "Classic", "#e8e0d8"),
    ("neon", "Neon", "#0a0a18"),
    ("muted", "Muted", "#f5f5f3"),
    ("african", "African", "#c8a878"),
    ("psychedelic", "Psychedelic", "#ff6ec7"),
    ("sketch", "Sketch", "#d8cfc0"),
    ("kartoza", "Kartoza", "#f0ede8"),
    ("blueprint", "Blueprint", "#1a3a5c"),
    ("grayscale", "Grayscale", "#e8e8e8"),
    ("panopoly", "Panopoly", "#fde8d8"),
    ("ye-olde", "Ye Olde", "#e8dcc8"),
    ("scifi", "Sci-Fi", "#0a0a1a"),
    ("biologic", "Biologic", "#faf8f0"),
    ("sketch2", "Sketch 2", "#f5ede0"),
    ("noir", "Noir", "#000000"),
    ("pointillist", "Pointillist", "#faf9f5"),
    ("places", "Places", "#000000"),
    ("infrared", "Infrared", "#0a0000"),
    ("matrix", "Matrix", "#000a00"),
    ("hazard", "Hazard", "#0a0a00"),
    ("beach-ball", "Beach Ball", "#fff176"),
]


def style_url(slug: str) -> str:
    """Build the full URL for a MapBox GL style JSON.

    Args:
        slug: The lowercase, hyphenated style identifier
            (e.g. ``"ye-olde"``).

    Returns:
        The absolute URL to the style JSON file on world.kartoza.com.
    """
    return f"{BASE_URL}/styles/{slug}.json"
