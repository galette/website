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
Build data/releases.json for the releases page, from the releases of Galette on GitHub.

Only the archive made for the users (galette-X.Y.Z.tar.bz2) is kept: the "Source
code" ones GitHub adds to each release cannot be installed. No token is needed,
GITHUB_TOKEN only raises the limit of requests.

The date already known for a version is kept: releases up to 1.2.1 were all
imported to GitHub on 2026-09-03, their real dates are in the committed file.

When GitHub cannot be read, the data published with the site by the last
deployment is used if it holds more releases than the committed file. The script
always exits successfully, so that the site is still built and deployed.
"""

import json
import os
import re
import sys
from pathlib import Path

from fetch_roadmap import http

API = "https://api.github.com/repos/{}/releases?per_page=100&page={}"
OUTPUT = Path(__file__).resolve().parent.parent / "data" / "releases.json"
# Published by layouts/_default/releases.html on each deployment
FALLBACK_URL = os.environ.get("RELEASES_FALLBACK_URL", "https://galette.eu/site/releases/releases.json")


def warn(message):
    """Report a problem as a GitHub Actions warning, or on stderr"""
    print(f"::warning title=Releases::{message}", file=sys.stderr)


def fetch(repository, token):
    """Every release of a repository"""
    releases, page = [], 1
    while True:
        batch = json.loads(http(API.format(repository, page), token=token))
        releases += batch
        if len(batch) < 100:
            return releases
        page += 1


def build(releases, dates):
    """Stable releases that have an archive, latest version first"""
    kept = []
    for release in releases:
        version = release["tag_name"]
        assets = {asset["name"]: asset for asset in release["assets"]}
        archive = assets.get(f"galette-{version}.tar.bz2")
        if release["draft"] or release["prerelease"] or not re.fullmatch(r"\d+(\.\d+)+", version) or not archive:
            continue
        signature = assets.get(f"{archive['name']}.asc")
        kept.append({
            "version": version,
            "series": ".".join(version.split(".")[:2]),
            "date": dates.get(version, release["published_at"][:10]),
            "file": archive["name"],
            "url": archive["browser_download_url"],
            "size": archive["size"],
            "signature": signature["browser_download_url"] if signature else None,
        })
    if not kept:
        raise ValueError("no release with an archive")
    return sorted(kept, key=lambda r: [int(n) for n in r["version"].split(".")], reverse=True)


def update(output, fallback_url, read):
    """Write the data given by read(committed), or those of the last deployment, or keep the committed ones"""
    try:
        committed = json.loads(output.read_text())
    except (OSError, ValueError):
        committed = []
    try:
        data = read(committed)
    except Exception as e:
        reason = f"cannot read the releases ({e})"
        try:
            data = json.loads(http(fallback_url))
            if len(data) <= len(committed) or not all(r["version"] and r["url"] for r in data):
                raise ValueError("nothing newer")
        except Exception as f:
            warn(f"{reason}; deployed data not used ({f}), committed {output.name} is")
            return
        warn(f"{reason}; data of the last deployment is used")
    output.write_text(json.dumps(data, indent=2) + "\n")
    print(f"{output.name}: {len(data)} releases")


def main():
    def read(committed):
        return build(fetch("galette/galette", os.environ.get("GITHUB_TOKEN")), {r["version"]: r["date"] for r in committed})

    update(OUTPUT, FALLBACK_URL, read)


if __name__ == "__main__":
    main()
