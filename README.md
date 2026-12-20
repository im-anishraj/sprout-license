# Sprout License 1.0 · Review Draft 2

**For discussion and independent legal review.** Sprout proposes a simple
way for someone unpacking a release to find the projects behind it. If an
author designates a project address, the address stays with the relevant
copyright notices in copies of the work or a substantial part of it.
A distributor can put everything in one offline credits file.

[Read the proposed license](Sprout-1.0-review-2.txt) ·
[Open the fillable PDF](Sprout-review-2.pdf) ·
[See the changes](CHANGES.md) ·
[Review the examples](REVIEW.md) ·
[Compare licenses](COMPARISON.md)

## Try a five-minute review

1. Open the [bundled credits](examples/03-bundle/CREDITS.txt). Find the
   upstream chart library's address without following any links. Which
   component has no designated address?
2. Check your answer against the original notices for
   [Riverplot](examples/01-with-url/LICENSE.txt) and
   [Plain Grid](examples/02-without-url/LICENSE.txt). See how the same
   file can be [generated from optional metadata](examples/03-bundle/README.md).
3. Assume the distributor omitted Riverplot's address. Some people downloaded
   the app anonymously. Read section 4 and work through the
   [correction cases](examples/06-corrections/README.md).
4. Compare the [same credits under Apache 2.0](examples/04-comparison/README.md).
   Record where Sprout helps, adds work or makes no difference.

## What the draft would allow

- Use the covered material for any purpose, including commercial use.
  Keep changes private or redistribute them. Section 2 includes a limited
  contributor patent grant and addresses copyright and database rights.
- Identify what the authors actually offer. A single project can include
  code, documentation, designs, teaching materials and data. See the
  [mixed repository example](examples/05-mixed-repository/README.md)
  for separate third-party material.
- Use a plain text file, accompanying documentation or human-readable credits
  generated from metadata. The addresses can remain inactive. No screen
  credit, badge, account or online service is required.
- Fix a specific omission within 30 days after the first written notice
  identifying it. A distributor's failure leaves other recipients' own
  permissions intact. Review the exact conditions in sections 3 and 4.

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

## Feedback and stewardship

Use the [review checklist](REVIEW.md) or the fillable worksheet at the
end of the PDF. Report the clause, a concrete case, the result and a
suggested change. Keep sensitive details out of public feedback.

To prepare a GitHub review repository, extract the ZIP and place the
**contents** of its top-level folder in the repository root, including
`.github`. With Issues enabled, check the [review form](.github/ISSUE_TEMPLATE/license-review.yml)
on the default branch using the [GitHub issue form guide](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-issue-forms).
The form has been checked locally only.

The founder considers community feedback and has final authority over new
versions. Preserve previous texts and record changes. A new version does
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
