#!/usr/bin/env python3
#
# This file is part of Galette.
#
# Galette is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# Galette is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with Galette. If not, see https://www.gnu.org/licenses/
"""
Build data/plugin_releases.json for the plugin releases page, from the releases of
the plugins listed in data/plugins.json, in the galette-plugins organization.

As for Galette, only the archives made for the users are kept. The version of
Galette a release is made for comes from the _define.php file of its tag. It is
only read for the releases that are not in the committed file yet, whose dates are
kept too: most of the releases before 2026-10 were imported to GitHub later.

See fetch_releases.py for what happens when GitHub cannot be read.
"""

import json
import os
import re
from pathlib import Path

from fetch_releases import fetch, update, warn
from fetch_roadmap import http

DATA = Path(__file__).resolve().parent.parent / "data"
OUTPUT = DATA / "plugin_releases.json"
DEFINE = "https://raw.githubusercontent.com/galette-plugins/plugin-{}/{}/_define.php"
# Published by layouts/_default/plugin-releases.html on each deployment
FALLBACK_URL = os.environ.get(
    "PLUGIN_RELEASES_FALLBACK_URL", "https://galette.eu/site/plugin-releases/plugin_releases.json"
)


def galette_version(define):
    """Version of Galette a plugin is made for: its compver, by name, or the second version given"""
    named = re.search(r"compver:\s*['\"](\d[\d.]*)['\"]", define)
    if named:
        return named[1]
    versions = re.findall(r"^\s*['\"](\d[\d.]*)['\"]", define, re.MULTILINE)
    if len(versions) < 2:
        raise ValueError("no version of Galette in _define.php")
    return versions[1]


def build(plugin, releases, known):
    """Stable releases of a plugin that have an archive, latest version first"""
    kept = []
    for release in releases:
        version = release["tag_name"]
        # The beginning of the name varies: plugin-oauth2, galette-plugin-legal-notices
        archive = next((asset for asset in release["assets"] if asset["name"].endswith(f"-{version}.tar.bz2")), None)
        if release["draft"] or release["prerelease"] or not re.fullmatch(r"\d+(\.\d+)+", version) or not archive:
            continue
        former = known.get((plugin, version))
        try:
            galette = former["galette"] if former else galette_version(http(DEFINE.format(plugin, version)))
        except Exception as e:
            warn(f"{plugin} {version} is left out ({e})")
            continue
        kept.append({
            "plugin": plugin,
            "version": version,
            "galette": galette,
            "series": ".".join(galette.split(".")[:2]),
            "date": former["date"] if former else release["published_at"][:10],
            "url": archive["browser_download_url"],
            "size": archive["size"],
        })
    return sorted(kept, key=lambda r: [int(n) for n in r["version"].split(".")], reverse=True)


def main():
    plugins = [plugin["id"] for plugin in json.loads((DATA / "plugins.json").read_text())]

    def read(committed):
        known = {(r["plugin"], r["version"]): r for r in committed}
        data = []
        for plugin in plugins:
            releases = fetch(f"galette-plugins/plugin-{plugin}", os.environ.get("GITHUB_TOKEN"))
            data += build(plugin, releases, known)
        if not data:
            raise ValueError("no release with an archive")
        return data

    update(OUTPUT, FALLBACK_URL, read)


if __name__ == "__main__":
    main()
