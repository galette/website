---
title: "Report a bug or suggest an idea"
slug: "feedback"
description: "How to report a Galette bug or suggest a feature: where to go, which account to use, and what to tell so that your feedback is handled quickly."
---
<p class="lead">A bug and an idea do not go to the same place. Either way, five minutes are enough.</p>

{{< cards class="two-cols" >}}
{{< card icon="bug" title="Report a bug" anchor="bug" meta="An error, something wrong" url="https://github.com/galette/galette/issues/new/choose" button="Open the form" >}}
On GitHub, with a guided form. A Google account is enough to sign in.
{{< /card >}}
{{< card icon="idea" title="Suggest an idea" anchor="idea" meta="A feature you are missing" url="https://ideas.galette.eu" button="Suggest or vote" >}}
On the ideas website, with a Google or Facebook account, or just an email address.
{{< /card >}}
{{< /cards >}}

Not sure it is a bug? [Ask the question](https://github.com/orgs/galette/discussions/categories/q-a): we will tell you what to do with it.

## Report a bug {#bug}

Bugs are tracked on GitHub, where Galette is developed: each fix is linked to its report, and you are told when it is available.

{{< steps >}}
1. **Sign in to GitHub.** No account? On the [sign in page](https://github.com/login), choose "Continue with Google": the account is created from the one of your association, without a new password. You can also create one with an email address.
2. **Check that the bug is not already known** by searching a few words in the [existing reports](https://github.com/galette/galette/issues). If it is there, add your details to it rather than opening a new one.
3. **Open the [report form](https://github.com/galette/galette/issues/new/choose)** and choose "Report a bug".
4. **Fill it in**, in English or French. The Galette version is mandatory: it is shown at the bottom of every page. Then describe what you did, step by step, what you expected and what happened.
{{< /steps >}}

What really helps:

* the exact error message, or a screenshot;
* the content of the `galette/data/logs` directory when the problem occurred;
* whether the problem also happens on [the demo](https://demo.galette.eu/).

Remove the personal data of your members before sending a screenshot or a file: everything posted on GitHub is public.

### A security issue?

Do not publish it. Use the [private report](https://github.com/galette/galette/security/advisories/new): only the maintainers will see it.

## Suggest an idea {#idea}

Ideas are posted on [ideas.galette.eu](https://ideas.galette.eu), without a GitHub account: sign in with Google, Facebook, or get a link by email.

{{< steps >}}
1. **Search first** whether the idea already exists. If it does, **vote for it**: votes help choose what gets developed first.
2. **Otherwise, suggest it.** Describe the need of your association rather than a solution: "we have to remind whole families at once" tells more than "add a button".
3. **Follow it.** You are told when the idea is planned, being developed, then available in a Galette release.
{{< /steps >}}

Each idea is linked to a tracking item on GitHub, where development is organized; you do not need to go there. What is planned for the next releases is shown on the [roadmap]({{< relref "roadmap" >}}).

## What about the former tickets?

Until 2026, bugs and features were tracked with another tool. Those tickets can still be read on [bugs.galette.eu](https://bugs.galette.eu), read-only.
