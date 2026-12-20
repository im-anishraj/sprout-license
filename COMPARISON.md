# What would Sprout add?

Sprout License 1.0 · Review Draft 2 · Research note

**Sprout pairs a project address with a way to correct missing credits.**
A contributor can designate one project address for a contribution. When
a distributor ships the work or a substantial part, the address travels
with the applicable notices. If a credit is missing, section 4 describes
how to fix it even when earlier downloads were anonymous.

## Which difference matters to your project?

- **If a copyright and permission notice is enough**, [MIT](https://opensource.org/license/mit)
  keeps the written obligations short. Sprout adds a duty to preserve
  designated addresses and a process to follow if notices go missing.
- **If your releases already use an Apache NOTICE file**, try the
  [same attribution under both approaches](examples/04-comparison/README.md).
  [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0) can already keep
  an address with relevant attribution in distributed derivatives. It also
  requires marking modified files and terminates its patent grant for the
  work in specified litigation. Sprout has neither provision.
- **If you ship offline bundles or offer anonymous downloads**, test whether
  Sprout’s explicit steps make it easier to repair missing notices. Compare
  the result with the [Blue Oak Model License](https://blueoakcouncil.org/license/1.0.0),
  which already has a 30-day remedy after written notice.

**The work involved can grow with the number of distinct addresses.**
Identical notices can be grouped, but distributors still have to match
each notice to its material. An old URL might stop working or change hands.
The draft permits a separate warning and inactive text while requiring
preservation of the designated line. It does not guarantee a working link.

The [full proposal](Sprout-1.0-review-2.txt) is under review. These are
questions to test before adoption. Keep your current license in place
while evaluating the examples.

## Same example under different terms

A developer changes a chart library and distributes a substantial part of it
in a compiled desktop application. The upstream author wants recipients to
find the original project without a message on every launch.

| Terms | Where an address might travel | Other differences to evaluate |
| --- | --- | --- |
| [Sprout review draft](Sprout-1.0-review-2.txt), sections 2-4 | Keep each supplied Project home line with the applicable copyright notices and the complete terms. One accompanying credits file can cover multiple components. | Limited patent grant. After first written notice, a distributor has 30 days to correct a specific omission. For anonymous recipients, the draft describes existing channels and a fallback when neither is available. |
| [MIT](https://opensource.org/license/mit) | Its notice requirement can keep author information with copies and substantial portions. It has no dedicated project URL field. | No express patent grant or express correction window in the text. |
| [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0), sections 3-4 | Relevant attribution in an upstream NOTICE accompanies distributed derivatives when supplied. It can include a project address. The license allows several places for those credits. | Mark modified files. Include the license and preserve specified source notices. The patent grant terminates on specified patent litigation. Sprout lacks that litigation trigger. |
| [Blue Oak Model License 1.0.0](https://blueoakcouncil.org/license/1.0.0) | Recipients get the terms or a link to the license. A project home address is not a separate required field. | Express patent grant and 30 days after written notification to take practical steps. Missing the deadline ends the license without an express automatic revival provision. |
| [Universal Permissive License 1.0](https://opensource.org/license/UPL-1.0) | Allows a reference to the UPL along with the copyright notice. No dedicated project URL condition. | Covers software, documentation and data and has an express patent grant. Its optional larger works mechanism differs from Sprout. |
| [Attribution Assurance License](https://opensource.org/license/aal), clauses 1-2 | Requires signed attribution material. Covered binary distributions have a launch display requirement that includes the author's URL. | Sprout asks for no signed notice, splash screen or banner. |
| [Common Public Attribution License 1.0](https://opensource.org/license/CPAL-1.0), sections 14-15 | Allows specified attribution at launch in graphical interfaces, potentially including a URL. | Also has source and network deployment conditions beyond this example. |
| [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.en), sections 2-4 and 6 | For shared content, attribution can include a supplied address for the material where reasonably practicable. | Addresses database rights and changes. Automatic reinstatement can follow correction within 30 days of discovering a violation. Excludes patent rights. This comparison applies to content and data. [Creative Commons discourages using its licenses for software](https://creativecommons.org/faq/#can-i-apply-a-creative-commons-license-to-software). |

## What happens when a notice is missing?

The clock matters. The [Blue Oak Model License](https://blueoakcouncil.org/license/1.0.0)
uses a written notice and a 30-day opportunity to take practical steps.
[CC BY 4.0, section 6](https://creativecommons.org/licenses/by/4.0/legalcode.en)
uses discovery of a violation for its automatic reinstatement window.
[Mozilla Public License 2.0, section 5.1](https://www.mozilla.org/en-US/MPL/2.0/)
provides for provisional reinstatement on compliance and specifies
circumstances in which reinstatement continues. Its source requirements
differ from a permissive license.

Under Sprout, a distributor who finishes correction on day 45 after first
written notice would resume permissions automatically if no other overdue
omission remains for that work. An earlier recipient's permissions would
continue throughout. Try the [worked cases](examples/06-corrections/README.md)
to see whether the proposed steps are clear for an anonymous audience or
a discontinued release. Neither credit nor reinstatement is new by itself.

Read the linked texts for full conditions. This comparison does not decide
compatibility, patent coverage or enforceability in any jurisdiction.

## What the comparison shows

**Already possible.** The [paired attribution example](examples/04-comparison/README.md)
puts the same upstream address in two plausible distribution layouts.
A recipient can find the address in either. Those examples alone give no
basis to claim that a new license is necessary.

**What to measure.** Ask independent maintainers to use each approach with
the same changes and packaging steps. Track omitted notices, time to locate
the right upstream address and effort to correct mistakes. Include the case
where the author intentionally omits the URL. Do not give one group extra
tools or instructions. Alternate which approach each person tries first.

**What would change the recommendation.** If an existing license plus a
simple packaging convention preserves the address equally well with similar
or lower effort, document that result and revisit the justification before
requesting approval. A preference for a name, a shorter text or an awards
program cannot establish the gap on its own. See the [OSI review standards](https://opensource.org/licenses/review-process).
