---
title: "Galette 2.0"
seo_title: "Galette 2.0 : libérez la gestion de votre association"
slug: "galette-2-0"
layout: "version"
description: "Ce qu'apporte Galette 2.0, logiciel libre de gestion d'adhérents : les nouveautés pour les adhérents, les gestionnaires, les administrateurs et les développeurs."
number: "2."
slogan: "Libérez la gestion de votre association"
intro: "Galette est un logiciel libre de gestion d'adhérents pour les associations : fiches des membres, cotisations, courriels, cartes et documents."
more_page: "why"
more_link: "Pourquoi Galette ?"
try_url: "https://nightly.galette.eu/"
try_link: "Essayer la 2.0"
compare:
  before: "2.0/classic.webp"
  after: "2.0/biscuit.webp"
  before_alt: "Liste des adhérents de la version de développement actuelle"
  after_alt: "La même liste avec le thème Biscuit, menu d’actions ouvert sur la première ligne"
  before_label: "Classique"
  after_label: "Biscuit"
  label: "Comparer le thème actuel et le thème Biscuit"
  hint: "Faites glisser pour comparer"
---
{{< band id="publics" title="Et pour vous, ça change quoi ?" text="Chacun sa partie : choisissez la vôtre." list="feat audiences" >}}
{{< audience art="everyone" to="tous" title="Pour tout le monde" link="Voir ce qui change pour tous" >}}
Un nouveau thème, clair ou sombre, un menu plus court et des pages plus rapides.
{{< /audience >}}
{{< audience art="members" to="adherents" title="Adhérents" link="Voir côté adhérents" >}}
Un compte mieux protégé, qui ouvre aussi les autres sites, une page pour la famille et une application mobile.
{{< /audience >}}
{{< audience art="management" to="gestion" title="Gestion" link="Voir côté gestion" >}}
Des rôles composés par l'association, des familles à plusieurs parents et des cotisations plus simples à suivre.
{{< /audience >}}
{{< audience art="administration" to="administration" title="Administration" link="Voir côté administration" >}}
Un assistant pour démarrer, des secrets chiffrés et un onglet d'urgence.
{{< /audience >}}
{{< audience art="development" to="developpement" title="Développement" link="Voir côté développement" >}}
Une API, des webhooks, la connexion avec Galette et des plugins plus libres.
{{< /audience >}}
{{< audience art="hood" to="sous-le-capot" title="Sous le capot" link="Soulever le capot" >}}
Pour les geeks : le moteur aussi a été largement refait.
{{< /audience >}}
{{< /band >}}

<nav class="sections" aria-label="Sections de la page">
<a class="up" href="#publics" aria-label="Revenir au choix"><img src="{{< asset "biscuit.svg" >}}" alt="" width="440" height="432"></a>
<div class="row"><a href="#tous">Pour tous</a><a href="#adherents">Adhérents</a><a href="#gestion">Gestion</a><a href="#administration">Administration</a><a href="#developpement">Développement</a><a href="#sous-le-capot">Sous le capot</a><i aria-hidden="true"></i><a href="#paiement">Paiement</a><a href="#plus-tard">Plus tard</a><a href="#mettre-a-jour">Mettre à jour</a></div>
</nav>

<section class="band yellow" id="tous"><div class="in">
<div class="hd"><h2>Pour tout le monde {{< status ok >}}</h2>
<p>Une nouvelle apparence, et des pages où l'on se repère mieux.</p></div>
<div id="biscuit">
<ul class="feats key">
{{< change title="Biscuit, le nouveau thème" >}}Le jaune et le noir des sites de Galette arrivent dans l'application, avec un vrai mode sombre. L'administrateur choisit le thème et ses couleurs, avec un aperçu.{{< /change >}}
{{< change title="Un menu plus court" >}}Des sections repliables, et une recherche (/ ou Ctrl+K) qui trouve aussi les onglets et les formulaires. Un plan du site liste toutes les pages.{{< /change >}}
</ul>
</div>
{{< others >}}
{{< change title="Clair ou sombre, comme l'appareil" >}}Galette suit le réglage de l'ordinateur ou du téléphone, jusqu'à ce que chacun choisisse.{{< /change >}}
{{< change title="Des actions qui portent leur nom" >}}Dans les listes, les actions de chaque ligne sont réunies dans un menu, avec un libellé.{{< /change >}}
{{< change title="Plus rapide" >}}Les pages s'affichent plus vite, surtout les listes.{{< /change >}}
{{< change title="Plus accessible" >}}Les lecteurs d'écran et le clavier sont mieux pris en charge. La taille du texte, les animations et les contrastes suivent les réglages de l'appareil.{{< /change >}}
{{< change title="Des pages vides qui aident" >}}Une liste encore vide dit quoi faire ensuite, et les pages d'erreur ramènent à l'accueil, avec les dessins de Galette.{{< /change >}}
{{< /others >}}
</div></section>

<section class="band" id="adherents"><div class="in two">
<div><h2>Pour les adhérents {{< status ok >}}</h2>
<p class="lead">Un compte mieux protégé, qui peut aussi servir ailleurs.</p>
<ul class="feats key one">
{{< change title="Un seul compte pour les sites de l'association" >}}Se connecter à Nextcloud, WordPress et d'autres avec son compte Galette. Expérimental, à activer par l'administrateur.{{< /change >}}
{{< change title="Double authentification pour tous" >}}Chaque membre peut l'activer depuis son compte. Par défaut, personne n'y est obligé.{{< /change >}}
{{< change title="Carte des membres" >}}Chacun place sa position, avec la précision choisie par l'association. Plus besoin de plugin.{{< /change >}}
{{< change title="Ma famille" >}}Une page réunit les fiches de ses enfants, avec l'état de leurs cotisations. Un parent peut y inviter un autre membre à devenir parent à son tour.{{< /change >}}
</ul></div>
<div><div class="phones"><div class="phone"><img src="{{< asset "2.0/mobile-dark.webp" >}}" alt="Profil d'un adhérent dans l'application, en sombre" width="640" height="1250" loading="lazy"></div><div class="phone"><img src="{{< asset "2.0/mobile-light.webp" >}}" alt="Le même profil, en clair" width="640" height="1250" loading="lazy"></div></div>
<p class="app">Application mobile {{< status run >}}<br>Chaque adhérent retrouve sa carte et ses informations. Captures de la version en développement.</p></div>
</div>
<div class="in">
{{< others >}}
{{< change title="Adresse vérifiée" >}}Un code confirme l'adresse électronique, à l'inscription en ligne et quand un membre la change.{{< /change >}}
{{< change title="Mailings à relire" >}}Ceux que l'association rend publics se retrouvent sur une page, pièces jointes comprises.{{< /change >}}
{{< change title="Accès sous contrôle" >}}Chaque membre voit les sites reliés à son compte, et peut les déconnecter.{{< /change >}}
{{< change title="Mots de passe plus sûrs" >}}Les mots de passe faibles ou courants sont refusés, et chacun voit en combien de temps le sien serait deviné.{{< /change >}}
{{< /others >}}
</div></section>

<section class="band grey" id="gestion"><div class="in">
<div class="hd"><h2>Pour gérer l'association {{< status ok >}}</h2>
<p>Bureau, secrétariat, trésorerie, responsables de groupe : à chacun les droits qu'il lui faut, et des cotisations plus simples à suivre.</p></div>
<div class="sub" id="roles"><h3>Des rôles à la place des niveaux d'accès</h3>
<p>Quelques niveaux figés et une série d'interrupteurs dans les préférences décidaient de tout. Chaque association compose maintenant ses rôles et les donne à qui elle veut, pour tout Galette ou pour quelques groupes.</p></div>
<div class="pair">
<div class="col"><h3>Les rôles de l'association</h3><img class="shot" src="{{< asset "2.0/dev-roles.webp" >}}" alt="La liste des rôles : rôles système et rôles créés par l'association, avec leurs permissions et leurs adhérents" width="1000" height="700" loading="lazy">
<ul><li>Des rôles système, donnés d'après les données des adhérents</li><li>Des rôles créés par l'association, qui héritent d'un autre</li></ul></div>
<div class="col"><h3>Le rôle Trésorerie</h3><img class="shot" src="{{< asset "2.0/dev-role-edit.webp" >}}" alt="Le rôle Trésorerie, ses permissions par domaine et les adhérents qui l'ont" width="1000" height="700" loading="lazy">
<ul><li>Un rôle accordé pour un groupe ne déborde jamais de ce groupe</li><li>Donné ou retiré depuis la fiche du membre</li></ul></div>
</div>
<ul class="feats key">
{{< change title="Import des contributions" >}}Depuis un fichier CSV, les membres étant retrouvés par identifiant, numéro, courriel ou nom.{{< /change >}}
{{< change title="Cotisations et dons séparés" >}}Chaque type de contribution est l'un ou l'autre, et la liste se filtre sur les uns ou les autres.{{< /change >}}
{{< change title="Mailings publics" >}}Un par un, à l'écriture ou plus tard, anciens compris. Ni l'expéditeur ni les destinataires ne sont montrés.{{< /change >}}
{{< change title="Liste des groupes refaite" >}}Nombre de membres et responsables visibles, recherche, groupes repliables, et plusieurs personnes ajoutées en une fois.{{< /change >}}
{{< change title="Plusieurs parents par membre" >}}Rattachés depuis la fiche de l'enfant ou celle d'un parent. Sans courriel ni adresse, l'enfant est joint par tous ses parents.{{< /change >}}
{{< change title="Des droits pour chaque parent" >}}Modifier la fiche de l'enfant, ou seulement la voir : les gestionnaires choisissent, parent par parent.{{< /change >}}
</ul>
{{< others >}}
{{< change title="Devise de l'association" >}}Les montants s'affichent avec elle, dans le format de la langue de chacun.{{< /change >}}
{{< change title="Recherche par période" >}}Les membres d'une période passée, ou ceux qui adhèrent depuis au moins un an, et leur nombre par période dans les graphiques.{{< /change >}}
{{< change title="Renouvellement en retard" >}}Une cotisation payée quelques mois après l'échéance peut prolonger l'adhésion précédente.{{< /change >}}
{{< change title="Homonymes signalés" >}}À l'ajout, au changement de nom et à l'import, Galette prévient d'un membre au même nom.{{< /change >}}
{{< change title="Formulaires qui n'oublient rien" >}}Après une erreur, tout ce qui a été saisi revient. Seuls les fichiers sont à choisir de nouveau.{{< /change >}}
{{< change title="Textes des courriels" >}}Un texte personnalisé se compare à celui d'origine, et on peut y revenir.{{< /change >}}
{{< change title="Destinataires d'un mailing" >}}Une recherche par nom ou par adresse, dans l'aperçu avant l'envoi.{{< /change >}}
{{< change title="Choix multiples" >}}Les champs dynamiques à choix répétables se remplissent dans une seule liste.{{< /change >}}
{{< /others >}}
</div></section>

<section class="band yellow" id="administration"><div class="in two" id="demarrer">
<div><h2>Pour installer et administrer {{< status ok >}}</h2>
<p class="lead">Une installation guidée, des secrets protégés, et de quoi réagir en cas d'urgence.</p>
<ul class="feats key one">
{{< change title="Une nouvelle instance se règle pas à pas" >}}Un assistant accueille l'administrateur : association, courriels avec un envoi d'essai, adhésions, cotisations, pages publiques et apparence. Chaque étape peut être passée, et l'assistant relancé.{{< /change >}}
</ul></div>
<figure class="win"><div class="win-bar" aria-hidden="true"><i></i><i></i><i></i><span>mon-asso.fr/galette</span></div><img src="{{< asset "2.0/dev-fl-fees.webp" >}}" alt="L'assistant Configurer Galette avec Biscuit, à l'étape des cotisations : les trois premières étapes sont cochées" width="1280" height="800" loading="lazy"></figure>
</div>
<div class="in" id="securite">
<ul class="feats key">
{{< change title="Secrets chiffrés" >}}Le mot de passe SMTP et les autres secrets sont chiffrés, ou fournis par l'environnement du serveur.{{< /change >}}
{{< change title="Onglet d'urgence" >}}Déconnecter tout le monde, ou révoquer tous les accès à l'API, quand un compte est compromis.{{< /change >}}
{{< change title="Une mise à jour en un clic" >}}Une seule page met à jour Galette, puis ses plugins, et donne le résultat de chacun. Aussi en console, avec <code>bin/console update</code>.{{< /change >}}
</ul>
{{< others >}}
{{< change title="Installateur revu" >}}Lisible aussi sur téléphone, avec deux étapes de moins. En cas d'échec, il dit ce qui n'a pas marché et pourquoi.{{< /change >}}
{{< change title="Caches" >}}Les consulter et les vider depuis la configuration avancée, ou en console.{{< /change >}}
{{< change title="Fichiers filtrés" >}}Documents et pièces jointes limités à une liste d'extensions, réglable.{{< /change >}}
{{< change title="Second facteur suspendu" >}}Une commande le met en pause quelques heures, si l'horloge du serveur a dérivé par exemple.{{< /change >}}
{{< change title="Navigateurs à jour" >}}Plus besoin de vider leur cache après une mise à jour.{{< /change >}}
{{< /others >}}
</div></section>

<section class="band" id="developpement"><div class="in" id="ouvert">
<div class="hd"><h2>Pour développer et relier d'autres outils {{< status ok >}}</h2>
<p>L'API, les webhooks et la connexion avec Galette sont expérimentaux. Désactivés par défaut, ils s'allument depuis les paramètres de sécurité.</p></div>
<ul class="feats key">
{{< change title="API REST" >}}Lire les membres, contributions, transactions et groupes, dans les droits de chacun. Jetons personnels ou OAuth&nbsp;2, description OpenAPI et explorateur.{{< /change >}}
{{< change title="Webhooks" >}}Un service externe est prévenu quand un membre, une contribution, une transaction ou un groupe change. Requêtes signées et journal des envois.{{< /change >}}
{{< change title="OpenID Connect" >}}Galette devient fournisseur d'identité, sans fichier de configuration à éditer. Les applications du plugin OAuth2 peuvent être importées.{{< /change >}}
</ul>
</div>
<div class="in" id="plugins">
<div class="sub"><h3>Les plugins suivent</h3>
<p>Les plugins officiels passent à leur version pour Galette 2.0.</p></div>
<ul class="feats">
{{< change title="Comme le cœur" >}}Un plugin peut avoir ses propres droits, courriels, commandes, tâches planifiées, champs dynamiques et positions sur la carte.{{< /change >}}
{{< change title="Déclaration simplifiée" >}}Un objet <code>PluginDefinition</code> décrit le plugin, et des attributs <code>#[Route]</code> ses pages.{{< /change >}}
{{< change title="Thèmes en couches" >}}Un thème ne reprend que les gabarits qu'il change, et partage ses couleurs en variables CSS.{{< /change >}}
{{< change title="ObjectsLend 3.0" status="ok" >}}Catalogue, réservations, calendrier, rappels par courriel, QR codes.{{< /change >}}
{{< change title="Events 3.0" status="ok" >}}Réservations et pages publiques reprises pour la nouvelle version.{{< /change >}}
</ul>
</div></section>

<section class="band grey" id="sous-le-capot"><div class="in">
<div class="hd"><h2>Sous le capot {{< status ok >}}</h2>
<p>Pour les geeks : le moteur aussi a été largement refait. Si vous utilisez Galette, vous n'avez rien à faire : c'est juste pour le plaisir.</p></div>
<ul class="feats key">
{{< change title="Fini les globales" >}}Plus aucun <code>global $zdb</code> dans les classes : services et injection de dépendances, avec un conteneur déclaratif.{{< /change >}}
{{< change title="Doctrine DBAL" >}}La connexion à la base passe par lui. Les requêtes Laminas marchent toujours, et les transactions imbriquées ont leurs savepoints.{{< /change >}}
{{< change title="Rôles et permissions" >}}Un vrai RBAC remplace les niveaux d'accès, vérifiable en PHP comme en Twig.{{< /change >}}
{{< change title="Content Security Policy" >}}Une politique complète, appliquée par défaut, avec un nonce par requête.{{< /change >}}
{{< change title="Des routes en attributs" >}}Déclarées sur les contrôleurs avec <code>#[Route]</code>, et nulle part ailleurs.{{< /change >}}
{{< change title="PDF" >}}tc-lib-pdf prend la suite de TCPDF.{{< /change >}}
</ul>
{{< others >}}
{{< change title="Moins de requêtes SQL" >}}Une connexion par requête HTTP, et plus de requête pour chaque ligne des listes.{{< /change >}}
{{< change title="Une base décrite une seule fois" >}}Les tables et leurs changements s'écrivent en PHP, et non plus en double, pour MySQL et pour PostgreSQL.{{< /change >}}
{{< change title="Bien plus de tests" >}}PHPUnit, Playwright, et la suite de conformité OpenID Connect en intégration continue.{{< /change >}}
{{< change title="Analyse statique" >}}PHPStan passe au niveau 8, et ESLint surveille le JavaScript.{{< /change >}}
{{< change title="Une seule tâche cron" >}}Rappels, mailings, webhooks et tâches des plugins.{{< /change >}}
{{< change title="Barre de débogage" >}}Pour le super administrateur, en mode debug.{{< /change >}}
{{< change title="Documentation" >}}Un guide de développement, un guide des plugins complété, et une documentation du code refaite.{{< /change >}}
{{< /others >}}
</div></section>

<section class="band yellow" id="paiement"><div class="in two">
<div><h2>Le paiement en ligne entre dans Galette {{< status plan >}}</h2>
<p class="lead">Aujourd'hui, chaque plugin de paiement fait tout lui-même. Galette portera les paiements, et Stripe, HelloAsso et PayPal deviendront des connecteurs.<br>D'autres connecteurs pourront être ajoutés facilement dans le futur&nbsp;!</p></div>
<ul class="feats one">
{{< change title="Payer en une fois" >}}Sur la page du prestataire, puis retour dans Galette, où la contribution est créée.{{< /change >}}
{{< change title="Pour les visiteurs aussi" >}}Un don sans compte, par exemple.{{< /change >}}
{{< change title="Un seul suivi" >}}Tous les paiements au même endroit, quel que soit le prestataire.{{< /change >}}
</ul>
</div>
<p class="in compat">Les plugins <a href="https://galette-plugins.github.io/plugin-stripe/fr/">Stripe</a> et <a href="https://galette-plugins.github.io/plugin-helloasso/fr/">HelloAsso</a> restent pleinement compatibles avec Galette&nbsp;2.0&nbsp;!</p>
</section>

<section class="band" id="plus-tard"><div class="in">
<div class="hd"><h2>Des idées pour plus tard {{< status idea >}}</h2>
<p>Pas encore décidées. Les votes sur <a href="https://ideas.galette.eu">ideas.galette.eu</a> comptent : proposez vos idées et votez pour celles des autres.</p></div>
<ul class="feats">
{{< change title="Vérifier une adhésion par QR code" >}}À l'entrée d'un événement, un scan dit si la personne est à jour.{{< /change >}}
{{< change title="Recherches partagées" >}}Une recherche sauvegardée visible des autres gestionnaires.{{< /change >}}
{{< change title="Numéros d'adhérent automatiques" >}}Avec un format au choix de l'association.{{< /change >}}
{{< change title="Réserver du matériel pour un événement" >}}Tentes ou sono, sans double réservation.{{< /change >}}
</ul>
<p class="go"><a class="btn" href="https://ideas.galette.eu">Donner son avis</a><a class="btn alt" href="{{< relref "roadmap" >}}">Feuille de route</a></p>
</div></section>

{{< band id="mettre-a-jour" title="Passer en 2.0" color="yellow" list="facts" text="Une version majeure, qui se met à jour comme les autres. Rien n'est à ressaisir." >}}
{{< fact title="Depuis votre version" >}}
La mise à jour part de la 1.3, comme de versions bien plus anciennes, jusqu'à la 0.70. Avant la 0.70, il faut d'abord passer par la 1.3.
{{< /fact >}}
{{< fact title="Chacun garde ses droits" >}}
Ce que les membres et les responsables de groupe pouvaient faire devient des rôles, déjà attribués. À ajuster ensuite si besoin.
{{< /fact >}}
{{< fact title="Votre apparence ne change pas" >}}
Une instance mise à jour reste sur le thème actuel, et passe à Biscuit quand vous le décidez.
{{< /fact >}}
{{< fact title="Une devise à choisir" >}}
Galette la demande après la mise à jour, pour afficher les montants.
{{< /fact >}}
{{< /band >}}
