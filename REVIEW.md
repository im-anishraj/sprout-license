# Review checklist

Sprout License 1.0 · Review Draft 2

Use the [plain text](Sprout-1.0-review-2.txt) as the reference. Each row
describes the intended result. Mark it only after checking the text and
recording any ambiguity. The examples grant no rights in another person's work.

## Packaging and notice checks

- [ ] **Original with a URL.** In [example 1](examples/01-with-url/LICENSE.txt),
  identify the exact line a distributor must retain. Can a reader distinguish
  the contributor from the distributor?
- [ ] **Original without a URL.** In [example 2](examples/02-without-url/LICENSE.txt),
  the author makes no designation. No URL needs to be found, guessed or created.
- [ ] **Bundle.** In [example 3](examples/03-bundle/CREDITS.txt), map every
  copyright and supplied address to its source. Check the license text appears
  once. No address should be assigned to Plain Grid.
- [ ] **Generated credits.** [Regenerate the example](examples/03-bundle/README.md)
  offline. Compare the readable output against the two source notices.
  Check a multi-line copyright. Does the file still work after removing
  the optional metadata from the distribution?
- [ ] **Modified copy.** In a scratch copy, replace Riverplot's address with
  the app's own address. Section 3 should reject the substitution. Restoring
  the original and adding a separate, labeled app address should resolve it.
- [ ] **Links and displays.** Check that a Markdown link in a README alone
  does not create the obligation. Confirm that offline documentation can
  carry the full terms without a live link, product badge or splash screen.
- [ ] **Stale or unsafe address.** Keep the original line as inert text
  and place a warning separately. If the site or extra wording asks for
  payment, check that it introduces no condition under Sprout.
- [ ] **Several origins.** Give two contributions different addresses.
  Keep both, then consolidate identical notices shared by two components.
  Is it still clear which entry covers each contribution?
- [ ] **Mixed licenses.** Check the [scope example](examples/05-mixed-repository/README.md).
  Is the font outside Sprout? Can you tell which data is included?
- [ ] **Correction.** After a written notice, the distributor fixes outgoing
  packages and takes reasonable steps to reach earlier recipients on day 12.
  Permissions should continue. If those steps finish only on day 45, examine
  suspension after the 30-day period and automatic resumption on correction.
  Check that a recipient's independent permissions remain intact.
- [ ] **No recipient list.** Try the [correction scenarios](examples/06-corrections/README.md).
  Consider anonymous downloads, a closed outlet and a printed guide.
  Would you know when correction is complete without recording identities?
- [ ] **Repeated or different reports.** A duplicate report should leave
  the first deadline intact. A second omission can have its own deadline.
  Check that correction of one cannot cancel another overdue suspension.

## Questions for an open source lawyer

1. **Scope.** Does the wording distinguish a contributor's own material from
   separately licensed code, designs and data? How should reviewers handle
   small excerpts, compiled assets and protected database extracts?
2. **Rights.** Do the copyright, database and patent grants work across
   intended jurisdictions? Check later patent acquisitions, combinations,
   sublicensing and the absence of a patent litigation termination clause.
3. **Attribution.** Can several contributors designate different addresses
   for one work? Could repeated lines create a burden? Assess a moved or
   malicious domain, personal information in a URL and conflicts between
   unchanged notices and a binding legal removal request.
4. **Enforcement.** Who can give effective notice? Define reasonable steps
   for anonymous downloads, simultaneous omissions, late discovery and
   repeated violations. Check the consequences during suspension, including
   any effect on damages and downstream grants.
5. **Limits.** Review the warranty and liability language under mandatory
   law, crediting trademarked names, and the right to reproduce the form.
   Check common license combinations individually before making any claim
   of compatibility.

## Evidence for public review

Compare the [two packaging approaches](examples/04-comparison/README.md).
For each run, record the file searched, address found, time taken, errors
and extra packaging work. Document counterexamples as well as successes.

| Review item | Record |
| --- | --- |
| Clause and scenario | |
| Expected and observed result | |
| Ambiguity or counterexample | |
| Suggested wording and tradeoff | |
| Evidence or file reference | |

## Suggested invitations

**For maintainers**

> Would you try a short packaging exercise with Sprout License 1.0,
> Review Draft 2? Imagine your app ships a library that supplies its project
> address. Where would you put the address, and how would a user find it?
> Please compare your answer with what you would do under Apache 2.0
> with the address in NOTICE. A case where your existing license works
> just as well would be particularly useful. You can use the fictional
> examples without changing your project's license.

**For independent legal review**

> We are considering a general-purpose permissive license for software,
> documentation and data. Could you assess the attached review draft,
> especially the notice and correction rules in sections 3 and 4?
> Please consider multiple upstream addresses, stale or unsafe URLs,
> anonymous downloads, patent and database rights, and whether an existing
> license could achieve the same result with fewer obligations. The draft
> was prepared with AI assistance. We have not submitted it for approval.

## Test against the Open Source Definition

These are questions for review under the [ten criteria](https://opensource.org/osd).
Test the form both with a designation and without one. Include multi-project
bundles. A successful packaging test is only part of the assessment.

| Criterion | Question to check |
| --- | --- |
| 1 · Redistribution | Can anyone sell or give away the covered work in a collection without a fee to contributors? |
| 2 · Source code | Do the terms allow source and compiled redistribution? For an actual open source release, is source available in the preferred form for editing? |
| 3 · Derived works | Can a modified work be distributed under the same terms? |
| 4 · Author's source | Can a modified source tree be shipped directly, without patch files? |
| 5 · People and groups | Does every recipient receive the same rights regardless of identity? |
| 6 · Fields of use | Are all purposes allowed, including commercial use? |
| 7 · Distribution of license | Does each recipient receive rights directly without registration or a separate agreement? |
| 8 · Product independence | Does a component keep its permissions when removed from a larger product? |
| 9 · Other software | Does an independent bundled component keep its own license? |
| 10 · Technology neutrality | Can printed notices, offline files and other readable formats work equally well? |

## Before a formal submission

- [ ] Confirm the name and steward, publish a fixed version of the proposed
  text and document the review history, including AI assistance. Preserve
  older versions. Have the founder decide on substantive changes.
- [ ] Compare the closest [existing licenses](COMPARISON.md). Seek informal
  feedback through [license-discuss](https://lists.opensource.org/mailman/listinfo/license-discuss_lists.opensource.org).
  Test every permitted variation, including the form with no project URL.
- [ ] In the [OSI submission instructions](https://opensource.org/licenses/review-process),
  check what the steward or individual submitter must provide. Prepare a
  plain-text copy, contacts, version, actual use, identifiers if any,
  proposed tags, an honest account of drafting and legal review, evidence
  of a gap and comparisons to the nearest approved licenses. Review
  [common objections](https://opensource.org/licenses/common-reasons-for-rejection-of-licenses).
- [ ] Make an affirmative compliance statement only if supported by the
  review, addressing criteria 3, 5, 6 and 9 specifically. Participate in
  the review list and answer questions. If changing the text during formal
  consideration, withdraw that version and resubmit the revision.
- [ ] Check the [SPDX list](https://spdx.org/licenses/) before claiming an
  identifier. For future GitHub consideration, check the
  [catalog requirements](https://github.com/github/choosealicense.com/blob/gh-pages/CONTRIBUTING.md#adding-a-license).
  Test the proposed field with and without a designation. Keep catalog
  inclusion and [featured status](https://docs.github.com/en/graphql/reference/licenses)
  separate in public claims. No review, listing or placement is promised.
