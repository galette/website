---
title: "Galette 2.0"
seo_title: "Galette 2.0: free your association management"
slug: "galette-2-0"
layout: "version"
description: "What Galette 2.0 brings, free membership management software: what is new for members, managers, administrators and developers."
number: "2."
slogan: "Free your association management"
intro: "Galette is free membership management software for associations: member records, fees, emails, cards and documents."
more_page: "why"
more_link: "Why Galette?"
try_url: "https://nightly.galette.eu/"
try_link: "Try 2.0"
compare:
  before: "2.0/classic.webp"
  after: "2.0/biscuit.webp"
  before_alt: "Members list of the current development version"
  after_alt: "The same list with the Biscuit theme, actions menu open on the first row"
  before_label: "Classic"
  after_label: "Biscuit"
  label: "Compare the current theme and the Biscuit theme"
  hint: "Drag to compare"
---
{{< band id="audiences" title="What changes for you?" text="To each their own part: choose yours." list="feat audiences" >}}
{{< audience art="everyone" to="everyone" title="For everyone" link="See what changes for everyone" >}}
A new theme, light or dark, a shorter menu and faster pages.
{{< /audience >}}
{{< audience art="members" to="members" title="Members" link="See the members side" >}}
A better protected account, which also opens other sites, a page for the family and a mobile application.
{{< /audience >}}
{{< audience art="management" to="management" title="Management" link="See the management side" >}}
Roles designed by the association, families with several parents, and fees that are easier to follow.
{{< /audience >}}
{{< audience art="administration" to="administration" title="Administration" link="See the administration side" >}}
An assistant to get started, encrypted secrets and an emergency tab.
{{< /audience >}}
{{< audience art="development" to="development" title="Development" link="See the development side" >}}
An API, webhooks, login with Galette and plugins with more freedom.
{{< /audience >}}
{{< audience art="hood" to="under-the-hood" title="Under the hood" link="Open the hood" >}}
For geeks: the engine has been largely rebuilt too.
{{< /audience >}}
{{< /band >}}

<nav class="sections" aria-label="Sections of the page">
<a class="up" href="#audiences" aria-label="Back to the choice"><img src="{{< asset "biscuit.svg" >}}" alt="" width="440" height="432"></a>
<div class="row"><a href="#everyone">Everyone</a><a href="#members">Members</a><a href="#management">Management</a><a href="#administration">Administration</a><a href="#development">Development</a><a href="#under-the-hood">Under the hood</a><i aria-hidden="true"></i><a href="#payment">Payment</a><a href="#later">Later</a><a href="#upgrade">Upgrade</a></div>
</nav>

<section class="band yellow" id="everyone"><div class="in">
<div class="hd"><h2>For everyone {{< status ok >}}</h2>
<p>A new look, and pages that are easier to find your way in.</p></div>
<div id="biscuit">
<ul class="feats key">
{{< change title="Biscuit, the new theme" >}}The yellow and black of the Galette websites come into the application, with a real dark mode. The administrator chooses the theme and its colors, with a preview.{{< /change >}}
{{< change title="A shorter menu" >}}Collapsible sections, and a search (/ or Ctrl+K) that also finds tabs and forms. A site map lists every page.{{< /change >}}
</ul>
</div>
{{< others >}}
{{< change title="Light or dark, like the device" >}}Galette follows the setting of the computer or the phone, until each person chooses.{{< /change >}}
{{< change title="Actions with a name" >}}In lists, the actions of each row are gathered in a menu, with a label.{{< /change >}}
{{< change title="Faster" >}}Pages are displayed faster, lists above all.{{< /change >}}
{{< change title="More accessible" >}}Screen readers and keyboard are better supported. Text size, animations and contrasts follow the settings of the device.{{< /change >}}
{{< change title="Empty pages that help" >}}A list with nothing in it yet tells what to do next, and error pages lead back home, with the drawings of Galette.{{< /change >}}
{{< /others >}}
</div></section>

<section class="band" id="members"><div class="in two">
<div><h2>For members {{< status ok >}}</h2>
<p class="lead">A better protected account, which can also be used elsewhere.</p>
<ul class="feats key one">
{{< change title="One account for the sites of the association" >}}Log in to Nextcloud, WordPress and others with a Galette account. Experimental, to be turned on by the administrator.{{< /change >}}
{{< change title="Two-factor authentication for all" >}}Each member can turn it on from their account. By default, nobody has to.{{< /change >}}
{{< change title="Members map" >}}Everyone places their position, with the precision chosen by the association. No plugin needed anymore.{{< /change >}}
{{< change title="My family" >}}One page gathers the records of their children, with the state of their fees. From there, a parent can invite another member to become a parent too.{{< /change >}}
</ul></div>
<div><div class="phones"><div class="phone"><img src="{{< asset "2.0/mobile-dark.webp" >}}" alt="A member's profile in the application, dark" width="640" height="1250" loading="lazy"></div><div class="phone"><img src="{{< asset "2.0/mobile-light.webp" >}}" alt="The same profile, light" width="640" height="1250" loading="lazy"></div></div>
<p class="app">Mobile application {{< status run >}}<br>Each member finds their card and their information. Screenshots of the version in development.</p></div>
</div>
<div class="in">
{{< others >}}
{{< change title="Verified address" >}}A code confirms the email address, on online sign-up and when a member changes it.{{< /change >}}
{{< change title="Mailings to read again" >}}Those the association makes public are listed on a page, attachments included.{{< /change >}}
{{< change title="Access under control" >}}Each member sees the sites linked to their account, and can disconnect them.{{< /change >}}
{{< change title="Safer passwords" >}}Weak or common passwords are refused, and members see how long it would take to guess theirs.{{< /change >}}
{{< /others >}}
</div></section>

<section class="band grey" id="management"><div class="in">
<div class="hd"><h2>To manage the association {{< status ok >}}</h2>
<p>Board, secretaries, treasurers, group managers: everyone gets the rights they need, and fees are easier to follow.</p></div>
<div class="sub" id="roles"><h3>Roles instead of access levels</h3>
<p>A few fixed levels and a series of switches in the preferences used to decide everything. Each association now designs its own roles and gives them to whoever it wants, for the whole of Galette or for a few groups.</p></div>
<div class="pair">
<div class="col"><h3>The roles of the association</h3><img class="shot" src="{{< asset "2.0/dev-roles.webp" >}}" alt="The list of roles: system roles and roles created by the association, with their permissions and their members" width="1000" height="700" loading="lazy">
<ul><li>System roles, given from the members' data</li><li>Roles created by the association, inheriting from another one</li></ul></div>
<div class="col"><h3>The Treasury role</h3><img class="shot" src="{{< asset "2.0/dev-role-edit.webp" >}}" alt="The Treasury role, its permissions by area and the members who have it" width="1000" height="700" loading="lazy">
<ul><li>A role given for a group never goes beyond that group</li><li>Given or removed from the member's record</li></ul></div>
</div>
<ul class="feats key">
{{< change title="Contributions import" >}}From a CSV file, members being found by identifier, number, email or name.{{< /change >}}
{{< change title="Fees and donations apart" >}}Each contribution type is one or the other, and the list can be filtered on either.{{< /change >}}
{{< change title="Public mailings" >}}One by one, when written or later, former ones included. Neither the sender nor the recipients are shown.{{< /change >}}
{{< change title="Groups list reworked" >}}Members count and managers at a glance, a search, groups that fold, and several people added at once.{{< /change >}}
{{< change title="Several parents per member" >}}Attached from the child's record, or from a parent's. Without an email or postal address, the child is reached through all their parents.{{< /change >}}
{{< change title="Rights for each parent" >}}Change the child's record, or only see it: managers choose, parent by parent.{{< /change >}}
</ul>
{{< others >}}
{{< change title="Currency of the association" >}}Amounts are shown with it, in the format of each person's language.{{< /change >}}
{{< change title="Search by period" >}}Members of a past period, or those who have been members for at least a year, and their number by period in the charts.{{< /change >}}
{{< change title="Late renewal" >}}A fee paid a few months after the due date can extend the previous membership.{{< /change >}}
{{< change title="Same names reported" >}}When adding, renaming and importing, Galette warns about a member with the same name.{{< /change >}}
{{< change title="Forms that forget nothing" >}}After an error, everything that was entered comes back. Only files have to be chosen again.{{< /change >}}
{{< change title="Email texts" >}}A customized text can be compared with the original one, and go back to it.{{< /change >}}
{{< change title="Recipients of a mailing" >}}A search by name or address, in the preview before sending.{{< /change >}}
{{< change title="Multiple choices" >}}Dynamic fields with repeatable choices are filled in from a single list.{{< /change >}}
{{< /others >}}
</div></section>

<section class="band yellow" id="administration"><div class="in two" id="getting-started">
<div><h2>To install and administer {{< status ok >}}</h2>
<p class="lead">A guided setup, protected secrets, and the means to react in an emergency.</p>
<ul class="feats key one">
{{< change title="A new instance is set up step by step" >}}An assistant welcomes the administrator: association, emails with a test message, memberships, fees, public pages and appearance. Each step can be skipped, and the assistant started again.{{< /change >}}
</ul></div>
<figure class="win"><div class="win-bar" aria-hidden="true"><i></i><i></i><i></i><span>my-association.org/galette</span></div><img src="{{< asset "2.0/dev-fl-fees.webp" >}}" alt="The Set up Galette assistant with Biscuit, at the fees step: the first three steps are checked" width="1280" height="800" loading="lazy"></figure>
</div>
<div class="in" id="security">
<ul class="feats key">
{{< change title="Encrypted secrets" >}}The SMTP password and the other secrets are encrypted, or provided by the server's environment.{{< /change >}}
{{< change title="Emergency tab" >}}Log everyone out, or revoke all access to the API, when an account is compromised.{{< /change >}}
{{< change title="An upgrade in one click" >}}A single page upgrades Galette, then its plugins, and gives the result of each. From the console too, with <code>bin/console update</code>.{{< /change >}}
</ul>
{{< others >}}
{{< change title="Installer reworked" >}}Readable on phones too, with two fewer steps. When something fails, it tells what and why.{{< /change >}}
{{< change title="Caches" >}}Inspect and clear them from the advanced configuration, or from the console.{{< /change >}}
{{< change title="Filtered files" >}}Documents and attachments limited to a list of extensions, which can be changed.{{< /change >}}
{{< change title="Second factor on hold" >}}A command suspends it for a few hours, when the server clock has drifted for example.{{< /change >}}
{{< change title="Up-to-date browsers" >}}No need to empty their cache after an upgrade anymore.{{< /change >}}
{{< /others >}}
</div></section>

<section class="band" id="development"><div class="in" id="open">
<div class="hd"><h2>To develop and connect other tools {{< status ok >}}</h2>
<p>The API, webhooks and logging in with Galette are experimental. Off by default, they are turned on from the security settings.</p></div>
<ul class="feats key">
{{< change title="REST API" >}}Read members, contributions, transactions and groups, within the rights of each person. Personal tokens or OAuth&nbsp;2, OpenAPI description and explorer.{{< /change >}}
{{< change title="Webhooks" >}}An external service is notified when a member, a contribution, a transaction or a group changes. Signed requests and a deliveries log.{{< /change >}}
{{< change title="OpenID Connect" >}}Galette becomes an identity provider, without a configuration file to edit. Applications of the OAuth2 plugin can be imported.{{< /change >}}
</ul>
</div>
<div class="in" id="plugins">
<div class="sub"><h3>Plugins follow</h3>
<p>The official plugins move to their version for Galette 2.0.</p></div>
<ul class="feats">
{{< change title="Like the core" >}}A plugin can have its own rights, emails, commands, scheduled tasks, dynamic fields and positions on the map.{{< /change >}}
{{< change title="Simpler declaration" >}}A <code>PluginDefinition</code> object describes the plugin, and <code>#[Route]</code> attributes its pages.{{< /change >}}
{{< change title="Layered themes" >}}A theme only holds the templates it changes, and shares its colors as CSS variables.{{< /change >}}
{{< change title="ObjectsLend 3.0" status="ok" >}}Catalog, bookings, calendar, email reminders, QR codes.{{< /change >}}
{{< change title="Events 3.0" status="ok" >}}Bookings and public pages reworked for the new version.{{< /change >}}
</ul>
</div></section>

<section class="band grey" id="under-the-hood"><div class="in">
<div class="hd"><h2>Under the hood {{< status ok >}}</h2>
<p>For geeks: the engine has been largely rebuilt too. If you use Galette, there is nothing for you to do: this is just for fun.</p></div>
<ul class="feats key">
{{< change title="No more globals" >}}Not a single <code>global $zdb</code> left in the classes: services and dependency injection, with a declarative container.{{< /change >}}
{{< change title="Doctrine DBAL" >}}The database connection goes through it. Laminas queries still work, and nested transactions have their savepoints.{{< /change >}}
{{< change title="Roles and permissions" >}}A real RBAC replaces access levels, checked from PHP as well as Twig.{{< /change >}}
{{< change title="Content Security Policy" >}}A complete policy, enforced by default, with a nonce per request.{{< /change >}}
{{< change title="Routes as attributes" >}}Declared on controllers with <code>#[Route]</code>, and nowhere else.{{< /change >}}
{{< change title="PDF" >}}tc-lib-pdf takes over from TCPDF.{{< /change >}}
</ul>
{{< others >}}
{{< change title="Fewer SQL queries" >}}One connection per HTTP request, and no more query for each row of the lists.{{< /change >}}
{{< change title="A database described once" >}}Tables and their changes are written in PHP, no longer twice, for MySQL and for PostgreSQL.{{< /change >}}
{{< change title="Many more tests" >}}PHPUnit, Playwright, and the OpenID Connect conformance suite in continuous integration.{{< /change >}}
{{< change title="Static analysis" >}}PHPStan moves to level 8, and ESLint watches over JavaScript.{{< /change >}}
{{< change title="A single cron job" >}}Reminders, mailings, webhooks and tasks of the plugins.{{< /change >}}
{{< change title="Debug bar" >}}For the super administrator, in debug mode.{{< /change >}}
{{< change title="Documentation" >}}A development guide, a more complete plugins guide, and code documentation done again.{{< /change >}}
{{< /others >}}
</div></section>

<section class="band yellow" id="payment"><div class="in two">
<div><h2>Online payment comes into Galette {{< status plan >}}</h2>
<p class="lead">Today, each payment plugin does everything on its own. Galette will handle payments, and Stripe, HelloAsso and PayPal will become connectors.<br>More connectors can easily be added in the future!</p></div>
<ul class="feats one">
{{< change title="Pay in one go" >}}On the provider's page, then back to Galette, where the contribution is created.{{< /change >}}
{{< change title="For visitors too" >}}A donation without an account, for example.{{< /change >}}
{{< change title="A single follow-up" >}}All payments in the same place, whatever the provider.{{< /change >}}
</ul>
</div>
<p class="in compat">The <a href="https://galette-plugins.github.io/plugin-stripe/">Stripe</a> and <a href="https://galette-plugins.github.io/plugin-helloasso/">HelloAsso</a> plugins remain fully compatible with Galette&nbsp;2.0!</p>
</section>

<section class="band" id="later"><div class="in">
<div class="hd"><h2>Ideas for later {{< status idea >}}</h2>
<p>Not decided yet. Votes on <a href="https://ideas.galette.eu">ideas.galette.eu</a> count: suggest your ideas and vote for others'.</p></div>
<ul class="feats">
{{< change title="Check a membership with a QR code" >}}At the entrance of an event, a scan tells whether the person is up to date.{{< /change >}}
{{< change title="Shared searches" >}}A saved search visible to the other managers.{{< /change >}}
{{< change title="Automatic member numbers" >}}In a format chosen by the association.{{< /change >}}
{{< change title="Book equipment for an event" >}}Tents or sound system, never booked twice.{{< /change >}}
</ul>
<p class="go"><a class="btn" href="https://ideas.galette.eu">Give your opinion</a><a class="btn alt" href="{{< relref "roadmap" >}}">Roadmap</a></p>
</div></section>

{{< band id="upgrade" title="Moving to 2.0" color="yellow" list="facts" text="A major version, which upgrades like the others. Nothing has to be entered again." >}}
{{< fact title="From your version" >}}
The upgrade starts from 1.3, as from much older versions, down to 0.70. Before 0.70, upgrade to 1.3 first.
{{< /fact >}}
{{< fact title="Everyone keeps their rights" >}}
What members and group managers could do becomes roles, already given. To be adjusted afterwards if needed.
{{< /fact >}}
{{< fact title="Your look does not change" >}}
An upgraded instance stays on the current theme, and moves to Biscuit when you decide.
{{< /fact >}}
{{< fact title="A currency to choose" >}}
Galette asks for it after the upgrade, to show amounts.
{{< /fact >}}
{{< /band >}}
