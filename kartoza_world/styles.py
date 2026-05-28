# SPDX-FileCopyrightText: 2026 Kartoza (Pty) Ltd <info@kartoza.com>
# SPDX-License-Identifier: GPL-3.0-or-later

"""Style definitions for Kartoza World vector tile layers.

Contains the base URLs, tile endpoint, and the complete catalogue of
21 map styles served by world.kartoza.com.
"""

BASE_URL = "https://world.kartoza.com"
TILE_URL = f"{BASE_URL}/services/planet/tiles/{{z}}/{{x}}/{{y}}.pbf"

# Each entry is a tuple of (slug, display_name).
# The slug is used to construct the style JSON URL.
STYLES = [
    ("classic", "Classic"),
    ("neon", "Neon"),
    ("muted", "Muted"),
    ("african", "African"),
    ("psychedelic", "Psychedelic"),
    ("sketch", "Sketch"),
    ("kartoza", "Kartoza"),
    ("blueprint", "Blueprint"),
    ("grayscale", "Grayscale"),
    ("panopoly", "Panopoly"),
    ("ye-olde", "Ye Olde"),
    ("sci-fi", "Sci-Fi"),
    ("biologic", "Biologic"),
    ("sketch-2", "Sketch 2"),
    ("noir", "Noir"),
    ("pointillist", "Pointillist"),
    ("places", "Places"),
    ("infrared", "Infrared"),
    ("matrix", "Matrix"),
    ("hazard", "Hazard"),
    ("beach-ball", "Beach Ball"),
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
