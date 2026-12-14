import contextlib
import io
import json
import tempfile
import threading
import unittest
from pathlib import Path

import jsonschema
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from objectdns import Client, Registry, serve
from objectdns.cli import main

ALIAS = "obj://demo/customers"
SCHEMA = {"type": "object", "required": ["balance"], "properties": {"balance": {"type": "integer"}}}


class Continuity(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.dir = Path(temp.name)
        self.key = Ed25519PrivateKey.generate()
        (self.dir / "pub").write_bytes(self.key.public_key().public_bytes(
            serialization.Encoding.Raw, serialization.PublicFormat.Raw))
        self.registry = Registry(self.dir / "db")
        self.addCleanup(self.registry.db.close)
        self.file = self.dir / "original.json"
        self.file.write_text('{"balance":5000}')
        self.id = self.registry.publish(self.key, ALIAS, self.file)["manifest"]["id"]
        server = serve(self.dir / "db", 0)
        server.RequestHandlerClass.log_message = lambda *a: None
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        self.client = Client(f"http://127.0.0.1:{server.server_port}", self.dir / "pub", self.dir / "checkpoint")

    def read(self, ref=ALIAS):
        return json.load(self.client.open(ref, expected_id=self.id, schema=SCHEMA))

    def test_relocate_then_update(self):
        moved = self.dir / "moved.json"
        self.file.rename(moved)
        self.registry.publish(self.key, ALIAS, moved, "RELOCATE")
        self.assertEqual(self.read(), {"balance": 5000})
        moved.write_text('{"balance":6000}')
        self.registry.publish(self.key, ALIAS, moved, "UPDATE")
        self.assertEqual(self.read(), {"balance": 6000})

    def test_unauthorized_replacement_is_rejected(self):
        self.file.write_text('{"balance":0}')
        with self.assertRaisesRegex(ValueError, "integrity"):
            self.read()

    def test_signed_but_incompatible_update_is_rejected(self):
        self.file.write_text('{"balance":"x"}')
        self.registry.publish(self.key, ALIAS, self.file, "UPDATE")
        with self.assertRaises(jsonschema.ValidationError):
            self.read()

    def test_rollback_is_rejected(self):
        self.registry.publish(self.key, ALIAS, self.file, "UPDATE")
        self.read()
        self.registry.db.execute("delete from records where generation>1")
        self.registry.db.commit()
        with self.assertRaisesRegex(ValueError, "rollback"):
            self.read()

    def test_publish_by_id_keeps_the_alias(self):
        self.file.write_text('{"balance":1}')
        self.registry.publish(self.key, self.id, self.file, "UPDATE")
        self.assertEqual(self.read(ALIAS), {"balance": 1})


class Cli(unittest.TestCase):
    def test_init_never_overwrites_a_key(self):
        with tempfile.TemporaryDirectory() as temp:
            argv = ["--key", str(Path(temp) / "authority.key"), "init"]
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(main(argv), 0)
                self.assertEqual(main(argv), 1)


if __name__ == "__main__":
    unittest.main()
