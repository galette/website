---
title: "Galette releases"
slug: "releases"
layout: "releases"
description: "Download Galette, free membership management software: the stable version, ready to install, and every former release with its announcement and its signature."
---
## Plugins {#plugins}

Pick the version of a plugin made for your version of Galette: they are all listed in the [plugins downloads](https://galette.eu/download/plugins/).

## Development version {#nightly}

The [nightly build](https://galette.eu/download/galette-dev.tar.bz2) is made every night, to test what is coming. Do not use it in production.

## Verify an archive {#verify}

Archives up to 1.3.5 come with their signature, except for a few old ones. From 1.3.6 on, they are verified with the GitHub command line tool:

```
gh attestation verify galette-X.Y.Z.tar.bz2 --repo galette/galette
```
