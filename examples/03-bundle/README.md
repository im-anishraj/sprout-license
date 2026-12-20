# Generate credits offline

Daybook bundles Riverplot and Plain Grid. Read [CREDITS.txt](CREDITS.txt)
to see the finished file. The two project addresses belong to different
components. Plain Grid supplies no address. All three use the exact same
draft, so the license text appears once.

## Reproduce the example

From the root of the unpacked review package, use Python 3.9 or later.
The first command prints the result. The second compares it with the
included file and exits with a failure if they differ.

```sh
python examples/03-bundle/credits.py
python examples/03-bundle/credits.py --check
```

The script uses the standard library and reads files locally. It sends no
requests, opens no project URLs and changes no files. The metadata,
filenames, order and script are optional conventions for this exercise.

## Check the inputs

| Input | Expected result |
| --- | --- |
| [Daybook](metadata/daybook/sprout.json) | Keep the application's address separate from the library's. |
| [Riverplot](metadata/riverplot/sprout.json) | Compare the copyright and address to the [source notice](../01-with-url/LICENSE.txt). |
| [Plain Grid](metadata/plain-grid/sprout.json) | Compare the copyright to the [source notice](../02-without-url/LICENSE.txt). No URL appears. |

The example's `project` and `version` identify a component. The `license`
value is the full draft name, without any claim to an SPDX identifier.
Copy every copyright line verbatim into the `copyright` array. An optional
`author` field is descriptive and cannot replace that array.

Only set `homepage` from a designated Project home line. Omit it when no
line was supplied. A package homepage, a Git remote or a README link by
itself carries no such instruction. This JSON convention cannot designate
a URL on its own.

## What the check proves

The check compares this three-project output with the local template
and sample records. It cannot tell if the original records were accurate,
if another notice is missing or if you have permission to distribute a
component. Inspect the upstream files yourself. For several different
designations, retain each association in separate entries. This small
script handles only these three records and one draft. Keep separate
license texts and third-party credits wherever applicable.
