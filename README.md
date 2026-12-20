# Sprout License 1.0 · Review Draft 2

**Let people build on your work and still find the original project.**

Imagine your chart library ships inside a paid app. A developer wants to
contribute a fix. How do they find your project from the app’s credits?

Sprout is a proposed permissive license. **You choose whether to include a
`Project home:` line.** Anyone distributing your work or a substantial part
must preserve that line if you supplied it. They can sell the app, keep
their changes private and correct missing credits without tracking users.

> **Open for public review.** Sprout has no independent legal review or OSI
> approval. Keep your current license while you test the draft.

[Read the proposed terms](Sprout-1.0-review-2.txt) ·
[See the example credits](examples/03-bundle/CREDITS.txt) ·
[Give feedback](https://github.com/im-anishraj/sprout-license/issues/1) ·
[Download Draft 2](https://github.com/im-anishraj/sprout-license/releases/tag/v1.0-review.2)

## Why consider Sprout?

- **If you create a project**, you can designate one public URL alongside
  the copyright notices when you first offer a contribution. A fork can
  add its own address while keeping yours unchanged.
- **If you ship a product**, you can group credits in one readable file.
  Match each copyright notice and designated address to its component and
  include identical license terms once. No badge, splash screen or live
  link is required.
- **If you receive a copy**, you can find the original project in the credits
  when the author supplied an address. Your permissions come directly from
  contributors. An earlier distributor’s mistake does not take them away.

## How does it compare with MIT and Apache 2.0?

| License | Why you might choose it |
| --- | --- |
| [MIT](https://opensource.org/license/mit) | You want a short license that requires keeping copyright and permission notices. It has no dedicated project URL rule or express patent grant. |
| [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0) | You want an express patent grant with a patent litigation clause. A `NOTICE` file can carry project addresses. Distributors must also mark modified files. |
| [Sprout Draft 2](Sprout-1.0-review-2.txt) | You want a designated project URL to stay with each component and a 30-day process to fix missing credits after written notice. The draft includes a limited patent grant and requires no per-file change notices. |

**The tradeoff** is extra work for anyone bundling many projects. They
must match each supplied address to the right material and keep it even
if the domain changes hands. They can leave it inactive and add a warning.

**Would Apache 2.0 already do the job?** It might. In our
[side-by-side example](examples/04-comparison/README.md), both approaches
give readers the same address. The question is whether naming the field
and spelling out the correction steps makes a difference in real releases.
[Compare more licenses and tradeoffs](COMPARISON.md).

## What would someone actually receive?

The fictional Daybook app bundles Riverplot, a chart library. Here is
Riverplot’s entry in the app’s `CREDITS.txt`.

```text
Project: Riverplot 2.1.0
Copyright (c) 2026 Riverplot Authors
Project home: https://example.org/riverplot
License: Sprout License 1.0 Review Draft 2
```

The [complete credits file](examples/03-bundle/CREDITS.txt) includes the
full terms. Daybook lists its own address separately. Plain Grid, another
library, supplied no address, so the distributor adds none. An ordinary
README link alone does not create this obligation. The address can stay
plain text, even if the project moves.

Sprout can cover code, documentation, designs, lessons and datasets that
authors expressly offer under it. A teacher could include the relevant
notices and terms in a printed course guide. A bundled font keeps its own
license. [See the mixed repository example](examples/05-mixed-repository/README.md).

## What if a release leaves out a credit?

Suppose Daybook omits Riverplot’s address and people download the app
anonymously. Section 4 gives the distributor **30 days from the first
written notice identifying that omission** to correct it.

1. Fix outgoing copies or pause distribution until corrected.
2. Use reasonable existing contact methods for earlier recipients. For
   anonymous downloads, make the complete correction available alongside
   the affected release or through an existing channel recipients can use.
   If neither route is reasonably available, no further step is required
   for those unreachable recipients.

The distributor need not track downloads or collect recipient data.
Missing the deadline suspends permissions for the affected work except
as needed to correct omissions. Permissions resume automatically once
all overdue omissions for that work are fixed.
[Try the correction scenarios](examples/06-corrections/README.md).

## Help test the draft

Try [generating the credits offline](examples/03-bundle/README.md) or
use the [review checklist](REVIEW.md) and [fillable PDF](Sprout-review-2.pdf).
[See what changed since Draft 1](CHANGES.md).

| If you work with… | Question for the discussion |
| --- | --- |
| Software packages | [Would Apache NOTICE or a simpler convention already solve this problem?](https://github.com/im-anishraj/sprout-license/discussions/2) |
| Licensing or compliance | [What should happen when a domain changes hands or users cannot be reached?](https://github.com/im-anishraj/sprout-license/discussions/3) |
| Code, documentation, lessons or data | [Can you tell which terms cover each part of a mixed repository?](https://github.com/im-anishraj/sprout-license/discussions/4) |

For a specific wording problem, [open a review issue](https://github.com/im-anishraj/sprout-license/issues/new?template=license-review.yml).
Describe the clause, what happened and how you would change it. You can
also [comment on the welcome issue](https://github.com/im-anishraj/sprout-license/issues/1).
Please use public or fictional examples. Keep private code, personal details
and confidential legal advice out of these conversations.

## Test the template safely

Work on a local copy of the [text](Sprout-1.0-review-2.txt). Keep both
title lines. Replace `[year]` and `[fullname]` with the relevant year and
rights holder. For your own contribution, replace `[projecturl]` with one
public project address or remove that entire line. Keep every applicable
upstream notice. Avoid personal data, credentials and tracking parameters.
Only designate material you have authority to license.

The examples are fictional. Addresses at example.org are labels and need
never be opened. The review package does not apply the proposal to an
existing project. It intentionally has no active root LICENSE. Keep a
project's current license in place during review.

## Stewardship

The [tagged review package](https://github.com/im-anishraj/sprout-license/tree/v1.0-review.2)
preserves the exact text, examples and PDF under review. The default branch
also includes links to the live feedback threads.

The founder considers community feedback and has final authority over new
versions. Earlier texts stay available for comparison. A new version does
not automatically replace the one a contributor offered.

**Sprout Repo Health** is the proposed first pilot. Using the tool, adding
a badge, registering, donating and entering any future quarterly awards
program are voluntary. Funding and prizes would have separate rules and
depend on available funds. Licensing rights never depend on participation.

## Review status

Prepared with AI assistance. This draft has no independent legal review,
name or trademark clearance, OSI approval, official SPDX identifier or
GitHub picker placement. The examples test how to read and package
the text. Whether a new license fills an unmet need remains open.
