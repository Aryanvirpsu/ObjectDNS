import argparse
import json
import sys
from pathlib import Path

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from .core import Registry, serve


def init(key_path):
    key = Ed25519PrivateKey.generate()
    with Path(key_path).open("xb") as f:  # "x": never overwrite an existing key
        f.write(key.private_bytes(serialization.Encoding.Raw, serialization.PrivateFormat.Raw,
                                  serialization.NoEncryption()))
    Path(key_path).chmod(0o600)  # no effect on Windows
    Path(key_path + ".pub").write_bytes(
        key.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw))


def main(argv=None):
    parser = argparse.ArgumentParser(prog="objectdns")
    parser.add_argument("--db", default="registry.db")
    parser.add_argument("--key", default="authority.key")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init", help="create the authority key pair")
    sub.add_parser("serve", help="run the loopback resolver").add_argument("--port", type=int, default=7878)
    for cmd, text in (("register", "bind a new alias to a file"),
                      ("relocate", "same bytes, new path"),
                      ("update", "authorized content change")):
        command = sub.add_parser(cmd, help=text)
        command.add_argument("alias")
        command.add_argument("path")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "init":
            init(args.key)
            print(f"created {args.key} (keep secret) and {args.key}.pub (share with clients)")
        elif args.cmd == "serve":
            print(f"resolver on http://127.0.0.1:{args.port} (Ctrl+C to stop)", file=sys.stderr)
            serve(args.db, args.port).serve_forever()
        else:
            key = Ed25519PrivateKey.from_private_bytes(Path(args.key).read_bytes())
            record = Registry(args.db).publish(key, args.alias, args.path, args.cmd.upper())
            print(json.dumps(record, indent=2))
    except (OSError, ValueError) as error:
        print(f"objectdns {args.cmd}: {error}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
