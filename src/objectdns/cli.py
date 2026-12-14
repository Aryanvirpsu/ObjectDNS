import argparse
import json
import sys
from pathlib import Path

import jsonschema
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from .core import Client, Registry, Retired, fetch_history, serve


def init(key_path):
    key = Ed25519PrivateKey.generate()
    with Path(key_path).open("xb") as f:  # "x": never overwrite an existing key
        f.write(key.private_bytes(serialization.Encoding.Raw, serialization.PrivateFormat.Raw,
                                  serialization.NoEncryption()))
    Path(key_path).chmod(0o600)  # no effect on Windows
    Path(key_path + ".pub").write_bytes(
        key.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw))


def local_history(db, ref):
    if not Path(db).is_file():  # sqlite would silently create an empty one
        raise FileNotFoundError(f"no registry at {db}")
    registry = Registry(db)
    try:
        return registry.history(ref)
    finally:
        registry.db.close()


class LocalClient(Client):
    """Client that reads history straight from the registry file instead of a resolver."""

    def __init__(self, db, public_key, checkpoint):
        super().__init__(None, public_key, checkpoint)
        self.db = db

    def history(self, ref):
        return local_history(self.db, ref)


def make_client(args):
    public_key = args.key + ".pub"
    if args.url is None:
        return LocalClient(args.db, public_key, args.checkpoint)
    return Client(args.url.rstrip("/"), public_key, args.checkpoint)


def resolve(args):
    """Show the current binding. Deliberately checks nothing: that is verify's job."""
    history = fetch_history(args.url, args.ref) if args.url else local_history(args.db, args.ref)
    if not history:
        raise ValueError("unknown resource")
    print(json.dumps(history[-1]["manifest"], indent=2))
    print("unverified: run 'objectdns verify' before trusting this", file=sys.stderr)


def verify(args):
    """Exit 0 VERIFIED, 1 REJECTED (bad evidence), 2 INDETERMINATE (no evidence), 3 RETIRED."""
    client = make_client(args)  # a missing public key is a usage error, not a verdict
    schema = None
    if args.schema:
        schema = json.loads(Path(args.schema).read_text(encoding="utf-8"))
        try:
            jsonschema.validators.validator_for(schema).check_schema(schema)
        except jsonschema.SchemaError as error:
            raise ValueError(f"invalid schema: {error.message}") from None

    pin = "alias:" + args.ref
    by_id = args.ref.startswith("obj:") and not args.ref.startswith("obj://")
    first_use = False
    try:
        expected_id = args.id or (args.ref if by_id else None)
        pins = json.loads(client.checkpoint.read_text()) if client.checkpoint.exists() else {}
        expected_id = expected_id or pins.get(pin)
        if expected_id is None:
            history = client.history(args.ref)
            if not history:
                print(f"INDETERMINATE {args.ref}: unknown resource")
                return 2
            expected_id, first_use = history[0]["manifest"]["id"], True
        verdict, code = "VERIFIED", 0
        try:
            client.open(args.ref, expected_id=expected_id, schema=schema).close()
        except Retired:  # the history checked out; there is just nothing to open
            verdict, code = "RETIRED", 3
    except OSError as error:
        print(f"INDETERMINATE {args.ref}: {error}")
        return 2
    except InvalidSignature:
        print(f"REJECTED {args.ref}: signature does not match {args.key}.pub")
        return 1
    except jsonschema.ValidationError as error:
        print(f"REJECTED {args.ref}: schema: {error.message}")
        return 1
    except (ValueError, KeyError, TypeError) as error:
        if str(error) == "unknown resource":
            print(f"INDETERMINATE {args.ref}: unknown resource")
            return 2
        print(f"REJECTED {args.ref}: {error}")
        return 1

    pins = json.loads(client.checkpoint.read_text())
    print(f"{verdict} {args.ref} id={expected_id} generation={pins[expected_id]['generation']}")
    if first_use:  # trust on first use; only verified history creates the pin
        pins[pin] = expected_id
        client.checkpoint.write_text(json.dumps(pins))
        print(f"first use: pinned this id in {args.checkpoint}; pass --id to require a known one",
              file=sys.stderr)
    return code


def main(argv=None):
    parser = argparse.ArgumentParser(prog="objectdns")
    parser.add_argument("--db", default="registry.db")
    parser.add_argument("--key", default="authority.key")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init", help="create the authority key pair")
    sub.add_parser("serve", help="run the loopback resolver").add_argument("--port", type=int, default=7878)
    for cmd, text in (("register", "bind a new alias to a file"),
                      ("relocate", "same bytes, new path"),
                      ("update", "authorized content change"),
                      ("restore", "bring a retired alias back"),
                      ("retire", "withdraw an alias; verify reports RETIRED")):
        command = sub.add_parser(cmd, help=text)
        command.add_argument("alias")
        if cmd == "retire":
            command.set_defaults(path=None)
        else:
            command.add_argument("path")
    for cmd, text in (("resolve", "show the current binding (unverified)"),
                      ("verify", "check signatures, history and file contents")):
        command = sub.add_parser(cmd, help=text)
        command.add_argument("ref", help="alias or obj: ID")
        command.add_argument("--url", help="ask a resolver instead of reading --db")
        if cmd == "verify":
            command.add_argument("--id", help="the obj: ID you expect")
            command.add_argument("--schema", help="JSON schema file the content must satisfy")
            command.add_argument("--checkpoint", default="checkpoint.json")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "init":
            init(args.key)
            print(f"created {args.key} (keep secret) and {args.key}.pub (share with clients)")
        elif args.cmd == "serve":
            print(f"resolver on http://127.0.0.1:{args.port} (Ctrl+C to stop)", file=sys.stderr)
            serve(args.db, args.port).serve_forever()
        elif args.cmd == "resolve":
            resolve(args)
        elif args.cmd == "verify":
            return verify(args)
        else:
            key = Ed25519PrivateKey.from_private_bytes(Path(args.key).read_bytes())
            registry = Registry(args.db)
            try:
                record = registry.publish(key, args.alias, args.path, args.cmd.upper())
            finally:
                registry.db.close()
            print(json.dumps(record, indent=2))
    except (OSError, ValueError) as error:
        print(f"objectdns {args.cmd}: {error}", file=sys.stderr)
        return 2 if args.cmd == "verify" else 1  # never report a setup error as REJECTED
    except KeyboardInterrupt:
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
