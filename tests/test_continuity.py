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

from objectdns import Client, Registry, Retired, serve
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

    def test_retire_then_restore(self):
        self.registry.publish(self.key, ALIAS, kind="RETIRE")
        with self.assertRaises(Retired):
            self.read()
        self.file.write_text('{"balance":7000}')
        self.registry.publish(self.key, ALIAS, self.file, "RESTORE")
        self.assertEqual(self.read(), {"balance": 7000})

    def test_only_restore_follows_retire(self):
        with self.assertRaisesRegex(ValueError, "retired resource"):
            self.registry.publish(self.key, ALIAS, self.file, "RESTORE")
        self.registry.publish(self.key, ALIAS, kind="RETIRE")
        for kind, path in (("UPDATE", self.file), ("RELOCATE", self.file), ("RETIRE", None)):
            with self.assertRaisesRegex(ValueError, "only restore"):
                self.registry.publish(self.key, ALIAS, path, kind)
        with self.assertRaises(ValueError):  # a retired name is never handed out again
            self.registry.publish(self.key, ALIAS, self.file)

    def test_dropping_a_retirement_is_a_rollback(self):
        self.registry.publish(self.key, ALIAS, kind="RETIRE")
        with self.assertRaises(Retired):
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
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.dir = Path(temp.name)

    def run_cli(self, *argv):
        out = io.StringIO()
        base = ["--db", str(self.dir / "registry.db"), "--key", str(self.dir / "authority.key")]
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            code = main(base + list(argv))
        return code, out.getvalue()

    def verify(self, ref=ALIAS, *extra):
        return self.run_cli("verify", ref, "--checkpoint", str(self.dir / "checkpoint.json"), *extra)

    def register(self, alias=ALIAS, name="data.json"):
        file = self.dir / name
        file.write_text('{"balance":5000}')
        self.run_cli("init")
        return file, json.loads(self.run_cli("register", alias, str(file))[1])["manifest"]["id"]

    def test_resolve_shows_the_latest_binding(self):
        file, oid = self.register()
        code, out = self.run_cli("resolve", ALIAS)
        self.assertEqual((code, json.loads(out)["id"]), (0, oid))
        self.assertEqual(self.run_cli("resolve", "obj://demo/nothing")[0], 1)

    def test_verify_verdicts(self):
        file, oid = self.register()
        for ref in (ALIAS, oid):
            code, out = self.verify(ref)
            self.assertEqual(code, 0, out)
            self.assertIn("VERIFIED", out)
        file.write_text('{"balance":0}')
        self.assertEqual(self.verify()[0], 1)
        file.unlink()
        self.assertIn("INDETERMINATE", self.verify()[1])
        self.assertEqual(self.verify("obj://demo/nothing")[0], 2)

    def test_verify_rejects_a_foreign_signature(self):
        self.register()
        key = Ed25519PrivateKey.generate().public_key()
        (self.dir / "authority.key.pub").write_bytes(
            key.public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw))
        code, out = self.verify()
        self.assertEqual(code, 1, out)
        self.assertIn("signature", out)

    def test_verify_rejects_a_reassigned_alias(self):
        self.register()
        self.assertEqual(self.verify()[0], 0)
        (self.dir / "registry.db").unlink()
        self.run_cli("register", ALIAS, str(self.dir / "data.json"))  # same name, new identity
        code, out = self.verify()
        self.assertEqual(code, 1, out)

    def test_retire_and_restore_commands(self):
        file, oid = self.register()
        self.assertEqual(self.run_cli("retire", ALIAS)[0], 0)
        file.unlink()  # a retired resource needs no file
        code, out = self.verify()
        self.assertEqual(code, 3, out)
        self.assertIn("RETIRED", out)
        file.write_text('{"balance":1}')
        self.assertEqual(self.run_cli("restore", ALIAS, str(file))[0], 0)
        code, out = self.verify()
        self.assertEqual(code, 0, out)
        self.assertIn(f"id={oid} generation=3", out)

    def test_failed_verify_pins_nothing(self):
        file, _ = self.register()
        file.write_text('{"balance":0}')
        self.assertEqual(self.verify()[0], 1)
        self.assertFalse((self.dir / "checkpoint.json").exists())

    def test_init_never_overwrites_a_key(self):
        self.assertEqual(self.run_cli("init")[0], 0)
        self.assertEqual(self.run_cli("init")[0], 1)


if __name__ == "__main__":
    unittest.main()
