---
title: "Galette releases"
slug: "releases"
layout: "releases"
description: "Download Galette, free membership management software: the stable version, ready to install, and every former release with its announcement and its signature."
---
## Docker and YunoHost {#docker}

Galette also comes as a [Docker image](https://hub.docker.com/r/galette/galette), with a selection of official plugins; the database has to be provided separately. Galette is in the catalog of [YunoHost](https://apps.yunohost.org/app/galette) as well. The version they offer may be a little behind the stable one: check it before installing.

Everything is explained in {{< doclink path="installation/other_methods.html" >}}the documentation{{< /doclink >}}.

## Plugins {#plugins}

The archives of the plugins are on the [plugin releases]({{< relref "plugin-releases.md" >}}) page, sorted by version of Galette. To know what each of them does, see the [plugins page]({{< relref "plugins.md" >}}).

## Development version {#nightly}

The [nightly build](https://galette.eu/download/galette-dev.tar.bz2) is made every night, to test what is coming. Do not use it in production.

## Verify an archive {#verify}

Archives up to 1.3.5 come with their signature, except for a few old ones. From 1.3.6 on, they are verified with the GitHub command line tool:

```
gh attestation verify galette-X.Y.Z.tar.bz2 --repo galette/galette
```
