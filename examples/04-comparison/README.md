# Can readers find the original maintainer?

**Attribution exercise only.** The following two examples are excerpts,
so neither constitutes a complete redistribution. The library, app, names
and URLs are fictional. No software or third-party license text is bundled
in this exercise.

Imagine that the Daybook app ships a modified copy of the Riverplot chart
library. The app and its library have different project URLs. The upstream
author supplies Riverplot's address in both cases.

## A. Sprout License 1.0 Review Draft 2, section 3

The app distributor prepares one accompanying credits file. The example
below omits the license labels so both samples show only the credits. The [full example](../03-bundle/CREDITS.txt)
also contains the complete Sprout terms.

```text
Project: Daybook 3.0.0
Copyright (c) 2026 Daybook Authors
Project home: https://example.org/daybook

Project: Riverplot 2.1.0
Copyright (c) 2026 Riverplot Authors
Project home: https://example.org/riverplot
```

## B. Apache 2.0, section 4

Assume Riverplot's original NOTICE file included its project address as
part of its attribution. This is one way a distributor could present the
relevant entries in an accompanying NOTICE.

```text
Project: Daybook 3.0.0
Copyright (c) 2026 Daybook Authors
Project home: https://example.org/daybook

Project: Riverplot 2.1.0
Copyright (c) 2026 Riverplot Authors
Project home: https://example.org/riverplot
```

The distributor would also need to provide the [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0),
mark changed files and follow the other applicable rules in section 4.
The Project home label here is an example of notice content. Apache does
not prescribe that label.

## Result of the desk exercise

The two excerpts convey exactly the same addresses. Either can point
someone to Riverplot. Display alone therefore cannot establish a need
for Sprout. The difference to investigate is whether an explicit field
in the terms changes what survives packaging.

## Test with maintainers

Use a fictional or rights-cleared sample in a private test. Give each
reviewer the same library files and edits, with the attribution input
appropriate to each approach. Include the full terms in each exercise.
Ask the packager to prepare a source archive and a binary archive. Give
only the outputs to a second person.

1. Find the original library's address without visiting it. Record the file
   inspected, time taken, and any confusion with the application address.
2. Repeat with no address designated upstream. Check for guessed addresses,
   leftover placeholders and app addresses mistakenly attached to the library.
3. Record omitted notices, manual corrections and time needed to package
   each version. Switch the order for the next pair of reviewers.
4. Simulate an omission after an anonymous download. Identify the actual
   correction steps in each license and any voluntary steps you would take.
   Distinguish explicit terms from your ordinary release practices.
5. Explain whether an existing approach plus ordinary tooling could solve
   the same problem. Do not infer user preference from this example alone.
