# ObjectDNS

A digital resource's identity, kept separate from its location. Software references a persistent
identifier; the client verifies that the current binding is an acceptable continuation of it.

Status: week 1 research prototype (local files only). Not production ready.

- Design: [whitepaper](docs/ObjectDNS_Technical_Whitepaper.pdf)
- Protocol, trust model and limitations: [docs/week1.md](docs/week1.md)
- Project map and next tasks: [docs/mindmap.md](docs/mindmap.md)

## Setup (PowerShell)

    python -m venv .venv
    .venv\Scripts\Activate.ps1
    pip install -e .
    python -m unittest discover tests
    python examples\demo.py

## Use it

Create a key, a file and a binding (`register` prints the manifest; keep its `id`):

    objectdns init
    Set-Content customers.json '{"balance": 5000}' -Encoding ascii
    objectdns register obj://demo/customers customers.json

In a second terminal, run the resolver from the same folder:

    objectdns serve

Read the resource by name, pinning the `id` from `register`:

```python
import json
from objectdns import Client

client = Client("http://127.0.0.1:7878", "authority.key.pub", "checkpoint.json")
with client.open("obj://demo/customers", expected_id="obj:PASTE-ID-HERE",
                 schema={"type": "object"}) as f:
    print(json.load(f))
```

| You did | Then run | Client result |
|---|---|---|
| Moved the file | `objectdns relocate obj://demo/customers NEW_PATH` | reads it from the new path |
| Changed the content on purpose | `objectdns update obj://demo/customers PATH` | reads the new content |
| Withdrew the resource | `objectdns retire obj://demo/customers` | `Retired` error |
| Brought it back | `objectdns restore obj://demo/customers PATH` | reads it again, same ID |
| Nothing, but the file changed | | `ValueError: resource integrity failed` |

## Check a resource from the command line

    objectdns resolve obj://demo/customers
    objectdns verify obj://demo/customers

`resolve` shows where the name currently points and checks nothing. `verify` checks signatures,
history, rollback and file contents, then prints one of:

| Verdict | Exit code | Meaning |
|---|---|---|
| `VERIFIED` | 0 | safe to use |
| `REJECTED` | 1 | the evidence is bad: wrong content, signature, identity or history |
| `INDETERMINATE` | 2 | could not check: missing file, unknown name, resolver unreachable |
| `RETIRED` | 3 | the authority signed it as withdrawn; there is nothing to open |

Exit code 2 is also used when `verify` cannot run at all (for example, no public key).

Both read `registry.db` directly; add `--url http://127.0.0.1:7878` to ask a running resolver.
The first successful `verify` of a name remembers its ID in `checkpoint.json` and rejects a later
change of identity. To require a known ID from the start, pass `--id obj:...`. Add
`--schema FILE` to check the content's JSON shape.

Never share or commit `authority.key`.
