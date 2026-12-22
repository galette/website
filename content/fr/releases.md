---
title: "Versions de Galette"
slug: "versions"
layout: "releases"
description: "Télécharger Galette, logiciel libre de gestion des adhérents : la version stable, prête à installer, et toutes les versions précédentes avec leur annonce et leur signature."
---
## Plugins {#plugins}

Choisissez la version du plugin prévue pour votre version de Galette : elles sont toutes dans les [téléchargements des plugins](https://galette.eu/download/plugins/).

## Version de développement {#nightly}

La [version nightly](https://galette.eu/download/galette-dev.tar.bz2) est construite chaque nuit, pour tester ce qui arrive. Ne l'utilisez pas en production.

## Vérifier une archive {#verify}

Les archives jusqu'à la 1.3.5 sont accompagnées de leur signature, sauf quelques anciennes. À partir de la 1.3.6, la vérification se fait avec l'outil en ligne de commande de GitHub :

```
gh attestation verify galette-X.Y.Z.tar.bz2 --repo galette/galette
```
