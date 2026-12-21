---
title: "Galette 2.0"
seo_title: "Galette 2.0: free your association management"
slug: "galette-2-0"
layout: "version"
description: "What Galette 2.0 brings, free membership management software: access designed by the association, the new Biscuit theme, an API, a setup assistant and much more."
number: "2."
slogan: "Free your association management"
intro: "Galette is free membership management software for associations: member records, fees, emails, cards and documents."
more_page: "why"
more_link: "Why Galette?"
compare:
  before: "2.0/classic.webp"
  after: "2.0/biscuit.webp"
  before_alt: "Members list of the current development version"
  after_alt: "The same list with the Biscuit theme, actions menu open on the first row"
  before_label: "Classic"
  after_label: "Biscuit"
  label: "Compare the current theme and the Biscuit theme"
  hint: "Drag: the classic version on the left, Biscuit on the right"
  status: "run"
---
<section class="pils" aria-label="The large changes"><div class="pil"><div><b>Access</b><span>designed by the association</span></div><div><b>Biscuit</b><span>a new theme, light and dark</span></div><div><b>Open</b><span>API, links between sites</span></div><div><b>An assistant</b><span>to get started</span></div></div></section>
<nav class="sections" aria-label="Sections of the page">
<a href="#biscuit">Theme</a><a href="#roles">Roles</a><a href="#getting-started">Getting started</a><a href="#members">Members</a><a href="#open">Other tools</a><a href="#payment">Payment</a><a href="#security">Security</a><a href="#plugins">Plugins</a><a href="#later">Later</a><a href="#upgrade">Upgrade</a>
</nav>

<section class="band grey" aria-label="Galette, as always"><div class="in figs">
<div><a href="{{< relref "why" >}}#free"><strong>Open</strong></a><span>Open source code, under the GPL.</span></div>
<div><a href="{{< relref "why" >}}#free"><strong>Free</strong></a><span>No subscription, no limits.</span></div>
<div><a href="{{< relref "why" >}}#data"><strong>Yours</strong></a><span>The data stays with the association.</span></div>
<div><a href="{{< relref "plugins" >}}"><strong>Extensible</strong></a><span>Plugins to go further.</span></div>
</div></section>

<section class="band" id="biscuit"><div class="in two">
<div><h2>Biscuit, the new theme {{< status run >}}</h2>
<p class="lead">The yellow and black of the Galette websites come into the application, with a real dark mode.</p></div>
<ul class="feats one">
{{< change title="Chosen by the administrator" >}}One theme for the whole instance, also offered at installation.{{< /change >}}
{{< change title="Biscuit for new instances" >}}An upgraded instance keeps the current theme, which can be changed at any time.{{< /change >}}
{{< change title="Native dark mode" >}}Drawn with the theme, instead of being computed from the light pages.{{< /change >}}
{{< change title="A shorter menu" status="ok" >}}Entries grouped in collapsible sections, and a search (/ or Ctrl+K) that also finds tabs and forms.{{< /change >}}
</ul>
</div></section>

<section class="band" id="roles" style="padding-top:0"><div class="in">
<div class="hd"><h2>Roles instead of access levels {{< status ok >}}</h2>
<p>A few fixed levels and a series of switches in the preferences used to decide everything. Each association now designs its own roles and gives them to whoever it wants, for the whole of Galette or for a few groups.</p></div>
<div class="pair">
<div class="col"><h3>The roles of the association</h3><img class="shot" src="{{< asset "2.0/dev-roles.webp" >}}" alt="The list of roles: system roles and roles created by the association, with their permissions and their members" width="1000" height="700" loading="lazy">
<ul><li>System roles, given from the members' data</li><li>Roles created by the association, inheriting from another one</li></ul></div>
<div class="col"><h3>The Treasury role</h3><img class="shot" src="{{< asset "2.0/dev-role-edit.webp" >}}" alt="The Treasury role, its permissions by area and the members who have it" width="1000" height="700" loading="lazy">
<ul><li>A role given for a group never goes beyond that group</li><li>Given or removed from the member's record</li></ul></div>
</div></div></section>

<section class="band yellow" id="getting-started"><div class="in two">
<div><h2>A new instance is set up step by step {{< status ok >}}</h2>
<p class="lead">An assistant welcomes the administrator after installation: association, emails with a test message, memberships, fees and public pages. Each step can be skipped, and the assistant started again from the configuration.</p>
<p class="lead">The currency of the association is chosen there too. Amounts are shown with it, in the format of each person's language.</p></div>
<figure class="win"><div class="win-bar" aria-hidden="true"><i></i><i></i><i></i><span>my-association.org/galette</span></div><img src="{{< asset "2.0/dev-fl-fees.webp" >}}" alt="The Set up Galette assistant with Biscuit, at the fees step: the first three steps are checked" width="1280" height="800" loading="lazy"></figure>
</div></section>

<section class="band" id="members"><div class="in">
<div class="hd"><h2>To follow the members</h2></div>
<ul class="feats">
{{< change title="Verified addresses" status="ok" >}}A member who changes their address confirms it with a code received on the new one. Online sign-ups too.{{< /change >}}
{{< change title="Duplicates reported" status="ok" >}}When adding, renaming and importing, Galette warns about a member with the same name.{{< /change >}}
{{< change title="Members map" status="ok" >}}The former Maps plugin comes into Galette: each member places their position, with the precision chosen by the association.{{< /change >}}
{{< change title="Contributions import" status="ok" >}}From a CSV file, members being found by identifier, number, email or name.{{< /change >}}
{{< change title="Search by period" status="ok" >}}Members of a past period, or those who have been members for at least a year, and their number by period in the charts.{{< /change >}}
{{< change title="Late renewal" status="ok" >}}A fee paid a few months after the due date can extend the previous membership instead of starting again from the payment date.{{< /change >}}
{{< change title="Fees and donations apart" status="ok" >}}Each contribution type is one or the other, and the list can be filtered on either.{{< /change >}}
{{< change title="Forms that forget nothing" status="ok" >}}After an error, everything that was entered comes back, groups, roles and notification choices included.{{< /change >}}
</ul>
</div></section>

<section class="band grey" id="open"><div class="in two">
<div><h2>Galette talks to the other tools of the association</h2>
<p class="lead">Everything is off by default and is turned on from the security settings.</p>
<ul class="feats one">
{{< change title="REST API" status="run" >}}Read members, contributions, transactions and groups, with personal tokens, within the rights of their owner.{{< /change >}}
{{< change title="Log in with your Galette account" status="run" >}}Nextcloud, WordPress and the other sites of the association, second factor included, without a configuration file to edit (OpenID Connect).{{< /change >}}
{{< change title="Webhooks" status="ok" >}}An external service is notified when a member, a contribution, a transaction or a group changes.{{< /change >}}
</ul></div>
<div><div class="phones"><div class="phone"><img src="{{< asset "2.0/mobile-dark.webp" >}}" alt="A member's profile in the application, dark" loading="lazy"></div><div class="phone"><img src="{{< asset "2.0/mobile-light.webp" >}}" alt="The same profile, light" loading="lazy"></div></div>
<p class="app">Mobile application {{< status run >}}<br>Each member finds their card and their information. Screenshots of the version in development.</p></div>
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

<section class="band" id="security"><div class="in">
<div class="hd"><h2>Safer, without forcing anything</h2></div>
<ul class="feats">
{{< change title="Two-factor authentication for all" status="ok" >}}Each member can turn it on from their account, nobody is forced to.{{< /change >}}
{{< change title="Encrypted secrets" status="ok" >}}The SMTP password and the other secrets are encrypted, or provided by the server's environment.{{< /change >}}
{{< change title="Emergency tab" status="ok" >}}Log everyone out, or revoke all access to the API, when an account is compromised.{{< /change >}}
{{< change title="Filtered files" status="ok" >}}Documents and attachments limited to a list of extensions, which can be changed.{{< /change >}}
{{< change title="More accessible" status="ok" >}}Screen readers announce more fields, groups of fields and the state of the menu.{{< /change >}}
{{< change title="Faster" status="ok" >}}One connection per request, and far fewer queries per list.{{< /change >}}
</ul>
</div></section>

<section class="band grey" id="plugins"><div class="in">
<div class="hd"><h2>Plugins follow</h2>
<p>The official plugins move to their version for Galette 2.0. They declare their own rights, emails, commands and dynamic fields, as the core does.</p></div>
<ul class="feats">
{{< change title="ObjectsLend 3.0" status="ok" >}}Catalog, bookings, calendar, email reminders, QR codes.{{< /change >}}
{{< change title="Events 3.0" status="run" >}}Bookings and public pages reworked for the new version.{{< /change >}}
{{< change title="Simpler installation" status="run" >}}One confirmation is enough, and all the plugin databases are upgraded at once.{{< /change >}}
{{< change title="Settings in the same place" status="ok" >}}Plugin settings join the configuration menu.{{< /change >}}
</ul>
</div></section>

<section class="band" id="later"><div class="in">
<div class="hd"><h2>Ideas for later {{< status idea >}}</h2>
<p>Not decided yet. Votes on <a href="https://ideas.galette.eu">ideas.galette.eu</a> count.</p></div>
<ul class="feats">
{{< change title="Check a membership with a QR code" >}}At the entrance of an event, a scan tells whether the person is up to date.{{< /change >}}
{{< change title="Several parents per member" >}}Families where each parent has their own rights on the child's record.{{< /change >}}
{{< change title="Shared searches" >}}A saved search visible to the other managers.{{< /change >}}
</ul>
</div></section>

{{< band id="upgrade" title="Moving to 2.0" color="grey" list="facts" text="A major version, which upgrades like the others. Nothing has to be entered again." >}}
{{< fact title="From your version" >}}
The upgrade starts from 1.3, as from much older versions, down to 0.63.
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

{{< closing id="feedback" title="Galette 2.0 is being prepared now" url="https://ideas.galette.eu" button="Give your opinion" page="roadmap" link="Roadmap" >}}
Suggest your ideas and vote for others': tell us what matters for your association.
{{< /closing >}}
