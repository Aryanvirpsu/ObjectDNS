# Week 1: protocol, trust model and limitations

## Protocol and trust

GET /resolve?ref= returns the ordered signed manifest history. Each record signs deterministic Python JSON encoding of the manifest with Ed25519; the previous field hashes the previous complete signed record. Clients pin an authority public key and logical ID, validate history and transition types, compare a local checkpoint, read the exact file bytes, check SHA-256 and optionally validate JSON schema before returning an in-memory stream. Relocation preserves bytes; updates require authority signature but do not prove semantic correctness. A retirement signs away the active binding (no location or digest); only an explicit restore may follow it, and the name is never registered again. Restore is signed by the same authority key; there is no separate recovery key. The resolver holds no signing key during normal operation. SQLite stores the registry. Aliases are not trust anchors.

## Limitations

Research prototype, not production ready. Local files must be accessible to the client; no remote data plane. HTTP is loopback only. No freshness guarantee for first-time clients, key rotation, revocation, federation, transparency, multiwriter checkpoint safety, resource size limits or denial-of-service protections. A compromised signing authority can authorize malicious content. Signed paths are trusted and may refer to sensitive local files; do not use untrusted authorities. Checkpoints must be protected from modification. Entire files and histories are loaded in memory. JSON encoding is prototype-specific, not a standardized cross-language canonicalization. No claim of novelty or comprehensive security testing.
