---
title: "Signaler un bogue ou proposer une idée"
slug: "bogue-ou-idee"
description: "Comment signaler un bogue de Galette ou proposer une évolution : où aller, quel compte utiliser, et quoi indiquer pour que votre retour soit traité rapidement."
---
<p class="lead">Un bogue et une idée ne se déposent pas au même endroit. Dans les deux cas, cinq minutes suffisent.</p>

{{< cards class="two-cols" >}}
{{< card icon="bug" title="Signaler un bogue" anchor="bogue" meta="Une erreur, un comportement anormal" url="https://github.com/galette/galette/issues/new/choose" button="Ouvrir le formulaire" >}}
Sur GitHub, avec un formulaire guidé. Un compte Google suffit pour s'y connecter.
{{< /card >}}
{{< card icon="idea" title="Proposer une idée" anchor="idee" meta="Une fonctionnalité qui vous manque" url="https://ideas.galette.eu" button="Proposer ou voter" >}}
Sur le site des idées, avec un compte Google, Facebook ou une simple adresse de courriel.
{{< /card >}}
{{< /cards >}}

Vous ne savez pas si c'est un bogue ? [Posez la question](https://github.com/orgs/galette/discussions/categories/q-a) : on vous dira quoi en faire.

## Signaler un bogue {#bogue}

Les bogues sont suivis sur GitHub, là où Galette est développé : chaque correction y est reliée à son signalement, et vous êtes prévenu quand elle est disponible.

{{< steps >}}
1. **Connectez-vous à GitHub.** Pas de compte ? Sur la [page de connexion](https://github.com/login), choisissez « Continue with Google » : le compte est créé avec celui de votre association, sans nouveau mot de passe. Vous pouvez aussi en créer un avec une adresse de courriel.
2. **Vérifiez que le bogue n'est pas déjà connu** en cherchant quelques mots dans les [signalements existants](https://github.com/galette/galette/issues). S'il y est, ajoutez-y vos précisions plutôt que d'en ouvrir un nouveau.
3. **Ouvrez le [formulaire de signalement](https://github.com/galette/galette/issues/new/choose)** et choisissez « Signaler un bogue ».
4. **Remplissez-le**, en français ou en anglais. La version de Galette est obligatoire : elle est affichée en bas de chaque page. Décrivez ensuite ce que vous avez fait, étape par étape, ce que vous attendiez et ce qui s'est passé.
{{< /steps >}}

Ce qui aide vraiment :

* le message d'erreur exact, ou une capture d'écran ;
* le contenu du dossier `galette/data/logs` au moment du problème ;
* savoir si le problème se reproduit sur [la démo](https://demo.galette.eu/).

Retirez les données personnelles de vos adhérents avant d'envoyer une capture ou un fichier : tout ce qui est publié sur GitHub est public.

### Une faille de sécurité ?

Ne la publiez pas. Utilisez le [signalement privé](https://github.com/galette/galette/security/advisories/new) : seuls les mainteneurs le verront.

## Proposer une idée {#idee}

Les idées se déposent sur [ideas.galette.eu](https://ideas.galette.eu), sans compte GitHub : connectez-vous avec Google, Facebook, ou recevez un lien par courriel.

{{< steps >}}
1. **Cherchez d'abord** si l'idée existe déjà. Si oui, **votez pour elle** : les votes servent à choisir ce qui sera développé en priorité.
2. **Sinon, proposez-la.** Décrivez le besoin de votre association plutôt qu'une solution : « nous devons relancer les familles en une seule fois » en dit plus que « ajouter un bouton ».
3. **Suivez-la.** Vous êtes prévenu quand l'idée est planifiée, en cours de développement, puis disponible dans une version de Galette.
{{< /steps >}}

Chaque idée est reliée à une fiche de suivi sur GitHub, où le développement s'organise ; vous n'avez pas besoin d'y aller. Ce qui est prévu pour les prochaines versions est visible sur la [feuille de route]({{< relref "roadmap" >}}).

## Et les anciens tickets ?

Jusqu'en 2026, bogues et évolutions étaient suivis sur un autre outil. Ces tickets restent consultables sur [bugs.galette.eu](https://bugs.galette.eu), en lecture seule.
