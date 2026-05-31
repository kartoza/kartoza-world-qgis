# SPDX-FileCopyrightText: 2026 Kartoza (Pty) Ltd <info@kartoza.com>
# SPDX-License-Identifier: GPL-3.0-or-later

"""Main plugin class for the Kartoza World QGIS plugin.

Registers Kartoza World vector tile styles as browser connections and
provides menu actions to add layers with theme-matched background rasters.
"""

import json

from qgis.core import (
    Qgis,
    QgsDataSourceUri,
    QgsMapBoxGlStyleConverter,
    QgsNetworkAccessManager,
    QgsProject,
    QgsRasterLayer,
    QgsVectorTileLayer,
)
from qgis.PyQt.QtCore import QSettings, QUrl
from qgis.PyQt.QtGui import QColor
from qgis.PyQt.QtNetwork import QNetworkReply, QNetworkRequest
from qgis.PyQt.QtWidgets import QAction, QMenu

from .styles import BACKGROUND_TIF, STYLES, TILE_URL, style_url

CONNECTION_PREFIX = "qgis/connections-vector-tile"
CONNECTION_GROUP = "Kartoza World"


class KartozaWorldPlugin:
    """QGIS plugin that registers Kartoza World vector tile connections.

    On load, registers all styles as vector tile connections in QSettings
    so they appear in the QGIS Browser panel under "Vector Tiles". Also
    provides menu actions to add layers with a background raster that
    matches each style's theme colour.

    Attributes:
        iface: The QGIS interface instance.
        menu: The plugin's top-level ``QMenu``, or ``None`` when unloaded.
        actions: List of ``QAction`` instances owned by the plugin.
    """

    def __init__(self, iface):
        """Initialise the plugin.

        Args:
            iface: A ``QgisInterface`` instance providing access to the
                QGIS application interface.
        """
        self.iface = iface
        self.menu = None
        self.actions = []

    def initGui(self):
        """Register vector tile connections and create the plugin menu."""
        self._register_connections()

        self.menu = QMenu("&Kartoza World", self.iface.mainWindow())
        menu_bar = self.iface.mainWindow().menuBar()
        menu_bar.addMenu(self.menu)

        # Style actions with background raster
        for slug, display_name, bg_color in STYLES:
            action = QAction(
                f"Add {display_name}", self.iface.mainWindow()
            )
            action.triggered.connect(
                lambda checked, s=slug, n=display_name, c=bg_color: (
                    self._add_style_with_background(s, n, c)
                )
            )
            self.menu.addAction(action)
            self.actions.append(action)

        self.menu.addSeparator()

        # Utility actions
        refresh_action = QAction(
            "Refresh Connections", self.iface.mainWindow()
        )
        refresh_action.triggered.connect(self._refresh_connections)
        self.menu.addAction(refresh_action)
        self.actions.append(refresh_action)

        remove_action = QAction(
            "Remove All Connections", self.iface.mainWindow()
        )
        remove_action.triggered.connect(self._remove_connections)
        self.menu.addAction(remove_action)
        self.actions.append(remove_action)

    def unload(self):
        """Remove the plugin menu and clean up resources.

        Connections are intentionally left in place so they persist
        even when the plugin is temporarily disabled.
        """
        if self.menu:
            menu_bar = self.iface.mainWindow().menuBar()
            menu_bar.removeAction(self.menu.menuAction())
        self.actions.clear()
        self.menu = None

    def _add_style_with_background(
        self, slug, display_name, bg_color
    ):
        """Add a vector tile layer with a background raster underneath.

        Creates a 1-pixel global raster coloured to match the style's
        background, then fetches the MapBox GL style JSON asynchronously
        and adds the styled vector tile layer on top.

        Args:
            slug: The style slug, or ``None`` for unstyled.
            display_name: The human-readable style name.
            bg_color: The hex colour string for the background.
        """
        project = QgsProject.instance()

        # Add background raster
        bg_layer = QgsRasterLayer(
            BACKGROUND_TIF,
            f"Kartoza World - {display_name} (background)",
        )
        if bg_layer.isValid():
            self._apply_solid_color(bg_layer, bg_color)
            project.addMapLayer(bg_layer)

        # Build the vector tile layer
        ds = QgsDataSourceUri()
        ds.setParam("type", "xyz")
        ds.setParam("url", TILE_URL)
        ds.setParam("zmin", "0")
        ds.setParam("zmax", "14")

        vt_layer = QgsVectorTileLayer(
            ds.encodedUri().data().decode(),
            f"Kartoza World - {display_name}",
        )

        if not vt_layer.isValid():
            self.iface.messageBar().pushMessage(
                "Kartoza World",
                f"Failed to create layer '{display_name}'",
                level=Qgis.Warning,
                duration=5,
            )
            return

        if slug is None:
            # Unstyled: just add the raw layer
            project.addMapLayer(vt_layer)
            self.iface.messageBar().pushMessage(
                "Kartoza World",
                f"Added '{display_name}' (unstyled) with background",
                level=Qgis.Success,
                duration=3,
            )
            return

        # Fetch style JSON asynchronously, then apply and add
        url = style_url(slug)
        nam = QgsNetworkAccessManager.instance()
        request = QNetworkRequest(QUrl(url))
        reply = nam.get(request)
        reply.finished.connect(
            lambda r=reply, layer=vt_layer, name=display_name: (
                self._on_style_fetched(r, layer, name)
            )
        )

    def _on_style_fetched(self, reply, layer, display_name):
        """Apply fetched MapBox GL style to the vector tile layer.

        Args:
            reply: The completed ``QNetworkReply`` with style JSON.
            layer: The ``QgsVectorTileLayer`` to style.
            display_name: The human-readable style name.
        """
        if reply.error() != QNetworkReply.NetworkError.NoError:
            self.iface.messageBar().pushMessage(
                "Kartoza World",
                f"Failed to fetch style '{display_name}': "
                f"{reply.errorString()}",
                level=Qgis.Warning,
                duration=5,
            )
            reply.deleteLater()
            # Still add the layer unstyled
            QgsProject.instance().addMapLayer(layer)
            return

        try:
            data = bytes(reply.readAll())
            style_json = json.loads(data.decode("utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError) as e:
            self.iface.messageBar().pushMessage(
                "Kartoza World",
                f"Failed to parse style '{display_name}': {e}",
                level=Qgis.Warning,
                duration=5,
            )
            reply.deleteLater()
            QgsProject.instance().addMapLayer(layer)
            return

        reply.deleteLater()

        # Resolve relative URLs to absolute
        style_json = self._resolve_style_urls(style_json)

        # Convert and apply the MapBox GL style
        converter = QgsMapBoxGlStyleConverter()
        result = converter.convert(style_json)

        if converter.renderer():
            layer.setRenderer(converter.renderer().clone())
        if converter.labeling():
            layer.setLabeling(converter.labeling().clone())

        if result != QgsMapBoxGlStyleConverter.Success:
            self.iface.messageBar().pushMessage(
                "Kartoza World",
                f"Style warnings for '{display_name}'",
                level=Qgis.Info,
                duration=3,
            )

        QgsProject.instance().addMapLayer(layer)
        self.iface.messageBar().pushMessage(
            "Kartoza World",
            f"Added '{display_name}' with background",
            level=Qgis.Success,
            duration=3,
        )

    @staticmethod
    def _resolve_style_urls(style_json):
        """Resolve relative URLs in a MapBox GL style JSON to absolute URLs.

        Prepends ``BASE_URL`` to any relative paths found in ``sources``,
        ``glyphs``, and ``sprite`` fields.

        Args:
            style_json: The parsed MapBox GL style dictionary with
                potentially relative URLs.

        Returns:
            The same dictionary with all relative URLs resolved to
            absolute ``https://world.kartoza.com/...`` URLs.
        """
        from .styles import BASE_URL

        if "sources" in style_json:
            for source in style_json["sources"].values():
                if "tiles" in source:
                    source["tiles"] = [
                        f"{BASE_URL}{t}" if t.startswith("/") else t
                        for t in source["tiles"]
                    ]
                if "url" in source and source["url"].startswith("/"):
                    source["url"] = f"{BASE_URL}{source['url']}"

        if "glyphs" in style_json and style_json["glyphs"].startswith("/"):
            style_json["glyphs"] = f"{BASE_URL}{style_json['glyphs']}"

        if "sprite" in style_json and style_json["sprite"].startswith("/"):
            style_json["sprite"] = f"{BASE_URL}{style_json['sprite']}"

        return style_json

    @staticmethod
    def _apply_solid_color(layer, hex_color):
        """Apply a solid colour to a single-band raster layer.

        Uses a paletted renderer with one entry mapping pixel value 1
        to the given colour.

        Args:
            layer: A ``QgsRasterLayer`` to style.
            hex_color: A hex colour string (e.g. ``"#e8e0d8"``).
        """
        from qgis.core import (
            QgsColorRampShader,
            QgsPalettedRasterRenderer,
            QgsRasterShader,
        )

        color = QColor(hex_color)
        classes = [
            QgsPalettedRasterRenderer.Class(1, color, "background"),
        ]
        renderer = QgsPalettedRasterRenderer(
            layer.dataProvider(), 1, classes
        )
        layer.setRenderer(renderer)

    def _register_connections(self):
        """Register all Kartoza World styles as vector tile connections.

        Writes connection details to QSettings so they appear in the
        QGIS Browser panel under "Vector Tiles".
        """
        settings = QSettings()
        count = 0

        for slug, display_name, _bg in STYLES:
            name = f"{CONNECTION_GROUP} - {display_name}"
            key = f"{CONNECTION_PREFIX}/{name}"

            # Only register if not already present (respect user changes)
            if settings.value(f"{key}/url") is not None:
                continue

            settings.setValue(f"{key}/url", TILE_URL)
            settings.setValue(f"{key}/zmin", 0)
            settings.setValue(f"{key}/zmax", 14)
            if slug is not None:
                settings.setValue(f"{key}/styleUrl", style_url(slug))
            else:
                settings.setValue(f"{key}/styleUrl", "")
            settings.setValue(f"{key}/authcfg", "")
            settings.setValue(f"{key}/referer", "")
            count += 1

        if count > 0:
            self.iface.messageBar().pushMessage(
                "Kartoza World",
                f"Registered {count} vector tile connections. "
                "Refresh the Browser panel to see them under Vector Tiles.",
                level=Qgis.Success,
                duration=5,
            )

    def _refresh_connections(self):
        """Re-register all connections, overwriting any existing ones."""
        settings = QSettings()

        for slug, display_name, _bg in STYLES:
            name = f"{CONNECTION_GROUP} - {display_name}"
            key = f"{CONNECTION_PREFIX}/{name}"
            settings.setValue(f"{key}/url", TILE_URL)
            settings.setValue(f"{key}/zmin", 0)
            settings.setValue(f"{key}/zmax", 14)
            if slug is not None:
                settings.setValue(f"{key}/styleUrl", style_url(slug))
            else:
                settings.setValue(f"{key}/styleUrl", "")
            settings.setValue(f"{key}/authcfg", "")
            settings.setValue(f"{key}/referer", "")

        self.iface.messageBar().pushMessage(
            "Kartoza World",
            f"Refreshed all {len(STYLES)} vector tile connections. "
            "Refresh the Browser panel to see updates.",
            level=Qgis.Success,
            duration=3,
        )

    def _remove_connections(self):
        """Remove all Kartoza World connections from QSettings."""
        settings = QSettings()

        for _, display_name, _bg in STYLES:
            name = f"{CONNECTION_GROUP} - {display_name}"
            settings.remove(f"{CONNECTION_PREFIX}/{name}")

        self.iface.messageBar().pushMessage(
            "Kartoza World",
            "Removed all Kartoza World connections. "
            "Refresh the Browser panel to see changes.",
            level=Qgis.Info,
            duration=3,
        )
