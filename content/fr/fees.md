---
title: "Gestion des cotisations"
seo_title: "Logiciel de gestion des cotisations d'association, libre et gratuit"
slug: "gestion-des-cotisations"
description: "Gérez les cotisations de votre association avec Galette, logiciel libre et gratuit : échéances calculées, relances automatiques, dons, paiements fractionnés, reçus et factures en PDF."
layout: "landing"
art: "fees"
intro: "Qui est à jour de cotisation ? Qui faut-il relancer ? Combien les dons ont-ils rapporté cette année ? Galette répond sans tableur ni calcul de tête : chaque cotisation enregistrée met à jour la **date d'échéance** de l'adhérent, et tout le reste en découle."
---
{{< band id="types" title="Des cotisations à votre façon" list="facts pairs" text="Chaque association a ses règles, Galette s'y adapte." >}}
{{< fact title="Vos types de cotisation" >}}
Cotisation annuelle, tarif réduit, cotisation mensuelle ou trimestrielle, avec un montant proposé par défaut. {{< doclink path="usermanual/reference_lists.html" >}}Voir la configuration{{< /doclink >}}
{{< /fact >}}
{{< fact title="Dons" >}}
Les **dons** et autres contributions sont enregistrés sans prolonger l'adhésion.
{{< /fact >}}
{{< fact title="Votre période d'adhésion" >}}
Commune à tous (par exemple du 1<sup>er</sup> septembre au 31 août), ou une durée qui court à partir du paiement.
{{< /fact >}}
{{< fact title="Mois offerts et dispenses" >}}
Avec deux mois offerts, une cotisation payée en novembre vaut pour toute l'année suivante. Membres d'honneur ou bénévoles peuvent être **dispensés de cotisation**.
{{< /fact >}}
{{< /band >}}

{{< band id="state" title="Toujours savoir qui est à jour" color="yellow" list="facts three" >}}
{{< fact title="D'un coup d'œil" >}}
L'échéance est calculée automatiquement : la liste des adhérents montre qui est à jour, qui arrive à échéance et qui est en retard.
{{< /fact >}}
{{< fact title="Pour l'adhérent aussi" >}}
Chacun voit dans son espace le nombre de jours restants, ou son retard.
{{< /fact >}}
{{< fact title="Filtres et totaux" >}}
La liste des cotisations se filtre par date, par type ou par moyen de paiement, avec le total des montants trouvés.
{{< /fact >}}
{{< /band >}}

{{< band id="reminders" title="Des relances qui partent toutes seules" color="grey" list="facts three" >}}
{{< fact title="Au bon moment" >}}
Un **email** un mois puis sept jours avant l'échéance, puis un et deux mois après.
{{< /fact >}}
{{< fact title="Dans la bonne langue" >}}
Chaque relance est écrite dans la langue de son destinataire ; des étiquettes sont proposées pour les adhérents sans adresse email.
{{< /fact >}}
{{< fact title="À la main ou automatiques" >}}
Depuis le tableau de bord, ou avec une tâche planifiée sur votre serveur, en respectant les limites d'envoi de votre messagerie.
{{< /fact >}}
{{< /band >}}

{{< band id="payments" title="Paiements, transactions et reçus" list="facts pairs" >}}
{{< fact title="Transactions" >}}
Un paiement unique réparti sur plusieurs cotisations : le chèque d'une famille qui paie trois adhésions et un don, par exemple.
{{< /fact >}}
{{< fact title="Paiements échelonnés" >}}
Une cotisation répartie en plusieurs versements.
{{< /fact >}}
{{< fact title="Reçus et factures" >}}
En PDF, sur un modèle que vous personnalisez ; les adhérents les retrouvent dans leur espace. {{< doclink path="usermanual/contributions.html" >}}Voir le manuel{{< /doclink >}}
{{< /fact >}}
{{< fact title="Paiement en ligne" >}}
Avec les plugins [HelloAsso](https://galette-plugins.github.io/plugin-helloasso/) ou [Stripe](https://galette-plugins.github.io/plugin-stripe/) : la cotisation est enregistrée dès que le paiement est validé.
{{< /fact >}}
{{< /band >}}

{{< closing id="try" title="Fini les calculs de tête" url="https://demo.galette.eu/" button="Essayer la démo" page="/" anchor="start" link="Comment démarrer ?" >}}
La démo est ouverte à tout le monde, sans rien installer. Galette n'est pas un logiciel de comptabilité, mais les exports CSV permettent de reprendre ces données dans l'outil de votre trésorier : [Pourquoi Galette ?]({{< relref "why.md" >}}) explique ces choix.
{{< /closing >}}
