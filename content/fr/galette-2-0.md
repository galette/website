---
title: "Galette 2.0"
seo_title: "Galette 2.0 : libérez la gestion de votre association"
slug: "galette-2-0"
layout: "version"
description: "Ce qu'apporte Galette 2.0, logiciel libre de gestion d'adhérents : des accès composés par l'association, le nouveau thème Biscuit, une API, un assistant de démarrage et bien plus."
number: "2."
slogan: "Libérez la gestion de votre association"
intro: "Galette est un logiciel libre de gestion d'adhérents pour les associations : fiches des membres, cotisations, courriels, cartes et documents."
more_page: "why"
more_link: "Pourquoi Galette ?"
compare:
  before: "2.0/classic.webp"
  after: "2.0/biscuit.webp"
  before_alt: "Liste des adhérents de la version de développement actuelle"
  after_alt: "La même liste avec le thème Biscuit, menu d’actions ouvert sur la première ligne"
  before_label: "Classique"
  after_label: "Biscuit"
  label: "Comparer le thème actuel et le thème Biscuit"
  hint: "Faites glisser : la version classique à gauche, Biscuit à droite"
  status: "run"
---
<section class="pils" aria-label="Les grands changements"><div class="pil"><div><b>Des accès</b><span>composés par l'association</span></div><div><b>Biscuit</b><span>un nouveau thème, clair et sombre</span></div><div><b>Ouverte</b><span>API, interconnexions de sites</span></div><div><b>Un assistant</b><span>pour bien démarrer</span></div></div></section>
<nav class="sections" aria-label="Sections de la page">
<a href="#biscuit">Thème</a><a href="#roles">Rôles</a><a href="#demarrer">Démarrer</a><a href="#adherents">Adhérents</a><a href="#ouvert">Autres outils</a><a href="#paiement">Paiement</a><a href="#securite">Sécurité</a><a href="#plugins">Plugins</a><a href="#plus-tard">Plus tard</a><a href="#mettre-a-jour">Mettre à jour</a>
</nav>

<section class="band grey" aria-label="Galette, toujours"><div class="in figs">
<div><a href="{{< relref "why" >}}#free"><strong>Libre</strong></a><span>Code ouvert, sous licence GPL.</span></div>
<div><a href="{{< relref "why" >}}#free"><strong>Gratuite</strong></a><span>Ni abonnement, ni limites.</span></div>
<div><a href="{{< relref "why" >}}#data"><strong>Chez vous</strong></a><span>Les données restent à l'association.</span></div>
<div><a href="{{< relref "plugins" >}}"><strong>Extensible</strong></a><span>Des plugins pour aller plus loin.</span></div>
</div></section>

<section class="band" id="biscuit"><div class="in two">
<div><h2>Biscuit, le nouveau thème {{< status run >}}</h2>
<p class="lead">Le jaune et le noir des sites de Galette arrivent dans l'application, avec un vrai mode sombre.</p></div>
<ul class="feats one">
{{< change title="Choisi par l'administrateur" >}}Un thème pour toute l'instance, proposé aussi à l'installation.{{< /change >}}
{{< change title="Biscuit pour les nouvelles instances" >}}Une instance mise à jour garde le thème actuel, qu'on change quand on veut.{{< /change >}}
{{< change title="Mode sombre natif" >}}Dessiné avec le thème, au lieu d'être calculé à partir des pages claires.{{< /change >}}
{{< change title="Un menu plus court" status="ok" >}}Entrées regroupées en sections repliables, et une recherche (/ ou Ctrl+K) qui trouve aussi les onglets et les formulaires.{{< /change >}}
</ul>
</div></section>

<section class="band" id="roles" style="padding-top:0"><div class="in">
<div class="hd"><h2>Des rôles à la place des niveaux d'accès {{< status ok >}}</h2>
<p>Quelques niveaux figés et une série d'interrupteurs dans les préférences décidaient de tout. Chaque association compose maintenant ses rôles et les donne à qui elle veut, pour tout Galette ou pour quelques groupes.</p></div>
<div class="pair">
<div class="col"><h3>Les rôles de l'association</h3><img class="shot" src="{{< asset "2.0/dev-roles.webp" >}}" alt="La liste des rôles : rôles système et rôles créés par l'association, avec leurs permissions et leurs adhérents" width="1000" height="700" loading="lazy">
<ul><li>Des rôles système, donnés d'après les données des adhérents</li><li>Des rôles créés par l'association, qui héritent d'un autre</li></ul></div>
<div class="col"><h3>Le rôle Trésorerie</h3><img class="shot" src="{{< asset "2.0/dev-role-edit.webp" >}}" alt="Le rôle Trésorerie, ses permissions par domaine et les adhérents qui l'ont" width="1000" height="700" loading="lazy">
<ul><li>Un rôle accordé pour un groupe ne déborde jamais de ce groupe</li><li>Donné ou retiré depuis la fiche du membre</li></ul></div>
</div></div></section>

<section class="band yellow" id="demarrer"><div class="in two">
<div><h2>Une nouvelle instance se règle pas à pas {{< status ok >}}</h2>
<p class="lead">Un assistant accueille l'administrateur après l'installation : association, courriels avec un envoi d'essai, adhésions, cotisations et pages publiques. Chaque étape peut être passée, et l'assistant relancé depuis la configuration.</p>
<p class="lead">La devise de l'association se choisit là aussi. Les montants s'affichent avec elle, dans le format de la langue de chacun.</p></div>
<figure class="win"><div class="win-bar" aria-hidden="true"><i></i><i></i><i></i><span>mon-asso.fr/galette</span></div><img src="{{< asset "2.0/dev-fl-fees.webp" >}}" alt="L'assistant Configurer Galette avec Biscuit, à l'étape des cotisations : les trois premières étapes sont cochées" width="1280" height="800" loading="lazy"></figure>
</div></section>

<section class="band" id="adherents"><div class="in">
<div class="hd"><h2>Pour suivre les adhérents</h2></div>
<ul class="feats">
{{< change title="Adresses vérifiées" status="ok" >}}Un membre qui change d'adresse la confirme avec un code reçu sur la nouvelle. Les inscriptions en ligne aussi.{{< /change >}}
{{< change title="Doublons signalés" status="ok" >}}À l'ajout, au changement de nom et à l'import, Galette prévient d'un membre au même nom.{{< /change >}}
{{< change title="Carte des adhérents" status="ok" >}}L'ancien plugin Maps entre dans Galette : chaque membre place sa position, avec la précision choisie par l'association.{{< /change >}}
{{< change title="Import des contributions" status="ok" >}}Depuis un fichier CSV, les membres étant retrouvés par identifiant, numéro, courriel ou nom.{{< /change >}}
{{< change title="Recherche par période" status="ok" >}}Les membres d'une période passée, ou ceux qui adhèrent depuis au moins un an, et leur nombre par période dans les graphiques.{{< /change >}}
{{< change title="Renouvellement en retard" status="ok" >}}Une cotisation payée quelques mois après l'échéance peut prolonger l'adhésion précédente plutôt que de repartir de la date du paiement.{{< /change >}}
{{< change title="Cotisations et dons séparés" status="ok" >}}Chaque type de contribution est l'un ou l'autre, et la liste se filtre sur les uns ou les autres.{{< /change >}}
{{< change title="Formulaires qui n'oublient rien" status="ok" >}}Après une erreur, tout ce qui a été saisi revient, groupes, rôles et choix de notification compris.{{< /change >}}
</ul>
</div></section>

<section class="band grey" id="ouvert"><div class="in two">
<div><h2>Galette parle aux autres outils de l'association</h2>
<p class="lead">Tout est désactivé par défaut et s'allume depuis les paramètres de sécurité.</p>
<ul class="feats one">
{{< change title="API REST" status="run" >}}Lire les membres, contributions, transactions et groupes, avec des jetons personnels, dans les droits de leur titulaire.{{< /change >}}
{{< change title="Se connecter avec son compte Galette" status="run" >}}Nextcloud, WordPress et les autres sites de l'association, deuxième facteur compris, sans fichier de configuration à éditer (OpenID Connect).{{< /change >}}
{{< change title="Webhooks" status="ok" >}}Un service externe est prévenu quand un membre, une contribution, une transaction ou un groupe change.{{< /change >}}
</ul></div>
<div><div class="phones"><div class="phone"><img src="{{< asset "2.0/mobile-dark.webp" >}}" alt="Profil d'un adhérent dans l'application, en sombre" loading="lazy"></div><div class="phone"><img src="{{< asset "2.0/mobile-light.webp" >}}" alt="Le même profil, en clair" loading="lazy"></div></div>
<p class="app">Application mobile {{< status run >}}<br>Chaque adhérent retrouve sa carte et ses informations. Captures de la version en développement.</p></div>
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

<section class="band" id="securite"><div class="in">
<div class="hd"><h2>Plus sûr, sans rien imposer</h2></div>
<ul class="feats">
{{< change title="Double authentification pour tous" status="ok" >}}Chaque membre peut l'activer depuis son compte, personne n'y est obligé.{{< /change >}}
{{< change title="Secrets chiffrés" status="ok" >}}Le mot de passe SMTP et les autres secrets sont chiffrés, ou fournis par l'environnement du serveur.{{< /change >}}
{{< change title="Onglet d'urgence" status="ok" >}}Déconnecter tout le monde, ou révoquer tous les accès à l'API, quand un compte est compromis.{{< /change >}}
{{< change title="Fichiers filtrés" status="ok" >}}Documents et pièces jointes limités à une liste d'extensions, réglable.{{< /change >}}
{{< change title="Plus accessible" status="ok" >}}Les lecteurs d'écran annoncent plus de champs, de groupes de champs et l'état du menu.{{< /change >}}
{{< change title="Plus rapide" status="ok" >}}Une connexion par requête, et beaucoup moins de requêtes par liste.{{< /change >}}
</ul>
</div></section>

<section class="band grey" id="plugins"><div class="in">
<div class="hd"><h2>Les plugins suivent</h2>
<p>Les plugins officiels passent à leur version pour Galette 2.0. Ils déclarent leurs propres droits, courriels, commandes et champs dynamiques, comme le cœur.</p></div>
<ul class="feats">
{{< change title="ObjectsLend 3.0" status="ok" >}}Catalogue, réservations, calendrier, rappels par courriel, QR codes.{{< /change >}}
{{< change title="Events 3.0" status="run" >}}Réservations et pages publiques reprises pour la nouvelle version.{{< /change >}}
{{< change title="Installation simplifiée" status="run" >}}Une confirmation suffit, et toutes les bases de plugins se mettent à jour d'un coup.{{< /change >}}
{{< change title="Réglages au même endroit" status="ok" >}}Les réglages des plugins rejoignent le menu de configuration.{{< /change >}}
</ul>
</div></section>

<section class="band" id="plus-tard"><div class="in">
<div class="hd"><h2>Des idées pour plus tard {{< status idea >}}</h2>
<p>Pas encore décidées. Les votes sur <a href="https://ideas.galette.eu">ideas.galette.eu</a> comptent.</p></div>
<ul class="feats">
{{< change title="Vérifier une adhésion par QR code" >}}À l'entrée d'un événement, un scan dit si la personne est à jour.{{< /change >}}
{{< change title="Plusieurs parents par membre" >}}Des familles où chaque parent a ses droits sur la fiche de l'enfant.{{< /change >}}
{{< change title="Recherches partagées" >}}Une recherche sauvegardée visible des autres gestionnaires.{{< /change >}}
</ul>
</div></section>

{{< band id="mettre-a-jour" title="Passer en 2.0" color="grey" list="facts" text="Une version majeure, qui se met à jour comme les autres. Rien n'est à ressaisir." >}}
{{< fact title="Depuis votre version" >}}
La mise à jour part de la 1.3, comme de versions bien plus anciennes, jusqu'à la 0.63.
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

{{< closing id="avis" title="Galette 2.0 se prépare maintenant" url="https://ideas.galette.eu" button="Donner son avis" page="roadmap" link="Feuille de route" >}}
Proposez vos idées et votez pour celles des autres : dites-nous ce qui compte pour votre association.
{{< /closing >}}
