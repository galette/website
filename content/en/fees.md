---
title: "Membership fees management"
seo_title: "Free and open source membership fees management software"
slug: "membership-fees-management"
description: "Manage the membership fees and dues of your club, nonprofit or association with Galette, free and open source software: computed due dates, automatic reminders, donations, scheduled payments, receipts and invoices as PDF."
layout: "landing"
art: "fees"
intro: "Who is up to date with their membership fee? Who should be reminded? How much did donations bring this year? Galette answers with no spreadsheet and no mental arithmetic: each recorded contribution updates the member's **due date**, and everything else follows."
---
{{< band id="types" title="Contributions your way" list="facts pairs" text="Every association has its own rules, Galette adapts to them." >}}
{{< fact title="Your contribution types" >}}
Annual fee, reduced fee, monthly or quarterly fee, with a default amount. {{< doclink path="usermanual/reference_lists.html" >}}See the configuration{{< /doclink >}}
{{< /fact >}}
{{< fact title="Donations" >}}
**Donations** and other contributions are recorded without extending the membership.
{{< /fact >}}
{{< fact title="Your membership period" >}}
Shared by everyone (from September 1st to August 31st, for example), or a duration running from the payment.
{{< /fact >}}
{{< fact title="Offered months and exemptions" >}}
With two months offered, a fee paid in November is valid for the whole next year. Honorary members or volunteers can be **freed of dues**.
{{< /fact >}}
{{< /band >}}

{{< band id="state" title="Always know who is up to date" color="yellow" list="facts three" >}}
{{< fact title="At a glance" >}}
The due date is computed automatically: the members list shows who is up to date, who is close to the due date and who is late.
{{< /fact >}}
{{< fact title="For members too" >}}
Everyone sees in their own space the remaining days, or how late they are.
{{< /fact >}}
{{< fact title="Filters and totals" >}}
The contributions list can be filtered by date, type or payment type, with the total amount of what was found.
{{< /fact >}}
{{< /band >}}

{{< band id="reminders" title="Reminders that go by themselves" color="grey" list="facts three" >}}
{{< fact title="At the right time" >}}
An **email** one month then seven days before the due date, then one and two months after.
{{< /fact >}}
{{< fact title="In the right language" >}}
Each reminder is written in its recipient's language; labels are proposed for members without an email address.
{{< /fact >}}
{{< fact title="By hand or automatic" >}}
From the dashboard, or with a scheduled task on your server, respecting the sending limits of your mail server.
{{< /fact >}}
{{< /band >}}

{{< band id="payments" title="Payments, transactions and receipts" list="facts pairs" >}}
{{< fact title="Transactions" >}}
A single payment dispatched among several contributions: the check of a family paying three memberships and a donation, for example.
{{< /fact >}}
{{< fact title="Scheduled payments" >}}
A contribution split into several installments.
{{< /fact >}}
{{< fact title="Receipts and invoices" >}}
As PDF, from a model you customize; members find them in their own space. {{< doclink path="usermanual/contributions.html" >}}See the manual{{< /doclink >}}
{{< /fact >}}
{{< fact title="Online payment" >}}
With the [HelloAsso](https://galette-plugins.github.io/plugin-helloasso/) or [Stripe](https://galette-plugins.github.io/plugin-stripe/) plugins: the contribution is recorded as soon as the payment is validated.
{{< /fact >}}
{{< /band >}}

{{< closing id="try" title="No more mental arithmetic" url="https://demo.galette.eu/" button="Try the demo" page="/" anchor="start" link="How to start?" >}}
The demo is open to everyone, with nothing to install. Galette is not an accounting software, but CSV exports let you bring this data into your treasurer's tool: [Why Galette?]({{< relref "why.md" >}}) explains those choices.
{{< /closing >}}
