# SPDX-FileCopyrightText: 2026 Kartoza (Pty) Ltd <info@kartoza.com>
# SPDX-License-Identifier: GPL-3.0-or-later

"""Main plugin class for the Kartoza World QGIS plugin.

Manages the plugin lifecycle (menu creation, teardown) and handles
asynchronous fetching and application of MapBox GL vector tile styles.
"""

import json

from qgis.core import (
    Qgis,
    QgsApplication,
    QgsDataSourceUri,
    QgsMapBoxGlStyleConverter,
    QgsProject,
    QgsVectorTileLayer,
)
from qgis.PyQt.QtCore import QUrl
from qgis.PyQt.QtNetwork import QNetworkReply, QNetworkRequest
from qgis.PyQt.QtWidgets import QAction, QMenu

from .styles import BASE_URL, STYLES, TILE_URL, style_url


class KartozaWorldPlugin:
    """QGIS plugin that adds Kartoza World vector tile map styles.

    Provides a top-level menu with one entry per style. Clicking an
    entry fetches the MapBox GL style JSON asynchronously and adds a
    fully-styled ``QgsVectorTileLayer`` to the current project.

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
        """Create the Kartoza World menu and populate it with style entries."""
        self.menu = QMenu("&Kartoza World", self.iface.mainWindow())
        menu_bar = self.iface.mainWindow().menuBar()
        menu_bar.addMenu(self.menu)

        add_all_action = QAction("Add All Styles", self.iface.mainWindow())
        add_all_action.triggered.connect(self._add_all_styles)
        self.menu.addAction(add_all_action)
        self.actions.append(add_all_action)

        self.menu.addSeparator()

        for slug, display_name in STYLES:
            action = QAction(
                f"Add {display_name}", self.iface.mainWindow()
            )
            action.setData(slug)
            action.triggered.connect(
                lambda checked, s=slug, n=display_name: self._add_style(s, n)
            )
            self.menu.addAction(action)
            self.actions.append(action)

    def unload(self):
        """Remove the plugin menu and clean up all resources."""
        if self.menu:
            menu_bar = self.iface.mainWindow().menuBar()
            menu_bar.removeAction(self.menu.menuAction())
        self.actions.clear()
        self.menu = None

    def _add_all_styles(self):
        """Add every Kartoza World style as a separate vector tile layer."""
        for slug, display_name in STYLES:
            self._add_style(slug, display_name)

    def _add_style(self, slug: str, display_name: str):
        """Fetch a style JSON from world.kartoza.com and add it as a layer.

        The network request is asynchronous; the layer is created in
        :meth:`_on_style_fetched` when the response arrives.

        Args:
            slug: The style identifier (e.g. ``"classic"``).
            display_name: The human-readable style name (e.g. ``"Classic"``).
        """
        url = style_url(slug)
        nam = QgsApplication.instance().networkAccessManager()
        request = QNetworkRequest(QUrl(url))
        reply = nam.get(request)
        reply.finished.connect(
            lambda r=reply, s=slug, n=display_name: self._on_style_fetched(
                r, s, n
            )
        )

    def _on_style_fetched(
        self, reply: QNetworkReply, slug: str, display_name: str
    ):
        """Process a fetched style JSON and create the vector tile layer.

        Args:
            reply: The completed ``QNetworkReply`` containing the style JSON.
            slug: The style identifier.
            display_name: The human-readable style name.
        """
        if reply.error() != QNetworkReply.NoError:
            self.iface.messageBar().pushMessage(
                "Kartoza World",
                f"Failed to fetch style '{display_name}': {reply.errorString()}",
                level=Qgis.Warning,
                duration=5,
            )
            reply.deleteLater()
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
            return

        reply.deleteLater()

        # Resolve relative URLs in the style JSON
        style_json = self._resolve_style_urls(style_json)

        ds = QgsDataSourceUri()
        ds.setParam("type", "xyz")
        ds.setParam("url", TILE_URL)
        ds.setParam("zmin", "0")
        ds.setParam("zmax", "14")

        layer = QgsVectorTileLayer(
            ds.encodedUri().data().decode(),
            f"Kartoza World - {display_name}",
        )

        if not layer.isValid():
            self.iface.messageBar().pushMessage(
                "Kartoza World",
                f"Layer '{display_name}' is not valid",
                level=Qgis.Warning,
                duration=5,
            )
            return

        # Convert MapBox GL style to QGIS renderer and labeling
        converter = QgsMapBoxGlStyleConverter()
        result = converter.convert(style_json)

        if converter.renderer():
            layer.setRenderer(converter.renderer().clone())
        if converter.labeling():
            layer.setLabeling(converter.labeling().clone())

        if result != QgsMapBoxGlStyleConverter.Success:
            self.iface.messageBar().pushMessage(
                "Kartoza World",
                f"Style conversion had warnings for '{display_name}'",
                level=Qgis.Info,
                duration=3,
            )

        QgsProject.instance().addMapLayer(layer)
        self.iface.messageBar().pushMessage(
            "Kartoza World",
            f"Added '{display_name}' style",
            level=Qgis.Success,
            duration=3,
        )

    @staticmethod
    def _resolve_style_urls(style_json: dict) -> dict:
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
