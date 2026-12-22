# Galette website

## Free your association management! / Libérez la gestion de votre association !

The sources of [Galette website](https://galette.eu), which is built on the top of [Hugo](https://gohugo.io/).

All contents (pages, posts, translations, and so on are licensed under the terms of the CC BY-SA 4.0 (see LICENSE.contents file)
All source code is licensed under the terms of the GLPv3 or later (see LICENSE file).

## Roadmap page

The roadmap page (`content/en/roadmap.md`, `layouts/_default/roadmap.html`) is rendered from `data/roadmap.json`, which `bin/fetch_roadmap.py` builds from the [Galette Roadmap project](https://github.com/orgs/galette/projects/5) and, for the next maintenance release, from `galette/docs/CHANGES` on its maintenance branch.

The deploy workflow refreshes it before each build, the daily one included, with the `ROADMAP_TOKEN` secret: a fine-grained token owned by the galette organization, with the read-only "Projects" organization permission. The data is published with the site (`roadmap/roadmap.json`): when the project cannot be read, the data of the last deployment is used, or the committed `data/roadmap.json` when it is more recent.

To refresh it locally: `ROADMAP_TOKEN=$(gh auth token) python3 bin/fetch_roadmap.py`.

## Releases page

The releases page (`content/en/releases.md`, `layouts/_default/releases.html`) is rendered from `data/releases.json`, which `bin/fetch_releases.py` builds from the [releases of Galette on GitHub](https://github.com/galette/galette/releases), before each deployment. A release is linked to its announcement by the version in the slug of the post, which must have the `release` tag.

The dates in the committed `data/releases.json` are kept: those of the releases up to 1.2.1 are not the ones of GitHub, where they were imported later.
