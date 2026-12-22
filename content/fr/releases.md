---
title: "Versions de Galette"
slug: "versions"
layout: "releases"
description: "Télécharger Galette, logiciel libre de gestion des adhérents : la version stable, prête à installer, et toutes les versions précédentes avec leur annonce et leur signature."
---
## Docker et YunoHost {#docker}

Galette existe aussi sous forme d'[image Docker](https://hub.docker.com/r/galette/galette), avec une sélection de plugins officiels ; la base de données est à prévoir à part. Galette est également dans le catalogue de [YunoHost](https://apps.yunohost.org/app/galette). La version proposée peut être un peu en retard sur la version stable : vérifiez-la avant d'installer.

Tout est expliqué dans {{< doclink path="installation/other_methods.html" >}}la documentation{{< /doclink >}}.

## Plugins {#plugins}

Les archives des plugins sont sur la page des [versions des plugins]({{< relref "plugin-releases.md" >}}), rangées par version de Galette. Pour savoir ce que fait chacun, voyez la [page des plugins]({{< relref "plugins.md" >}}).

## Version de développement {#nightly}

La [version nightly](https://galette.eu/download/galette-dev.tar.bz2) est construite chaque nuit, pour tester ce qui arrive. Ne l'utilisez pas en production.

## Vérifier une archive {#verify}

Les archives jusqu'à la 1.3.5 sont accompagnées de leur signature, sauf quelques anciennes. À partir de la 1.3.6, la vérification se fait avec l'outil en ligne de commande de GitHub :

```
gh attestation verify galette-X.Y.Z.tar.bz2 --repo galette/galette
```
