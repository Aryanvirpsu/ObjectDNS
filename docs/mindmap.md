# ObjectDNS mindmap

Update this when a task moves. The auto-generated code graph is in `graphify-out/`.

```mermaid
mindmap
  root((ObjectDNS))
    Idea
      Identity separate from location
      Verified continuity
      Consumer-pinned policy
    Built in week 1
      Ed25519 signed manifests
      SQLite registry
      Loopback resolver
      Verifying client
      CLI init serve register relocate update
      CLI resolve and verify
      Retire and restore
      Local files only
    Weeks 3-4
      Adapter interface
      S3 via MinIO
      Azure
      Signed migrations
      Policy checks
    Weeks 5-6
      Replay rollback stale and race tests
      Benchmarks
    Weeks 7-12
      Resolver daemon
      Second SDK
      Conformance suite
      Caching and observability
```

## Next tasks

Closing gaps against weeks 1-2 and the whitepaper's demo:

- [x] `objectdns resolve` and `objectdns verify` commands
- [x] `RETIRE` and `RESTORE` transitions; all four verdicts in the CLI
- [ ] The four verdicts as SDK return values (the SDK raises exceptions today)
- [ ] Resolve by permanent ID without needing the alias; an `objectdns.open()` convenience call
- [ ] Canonical JSON per RFC 8785, so a second SDK can verify signatures

Weeks 3-4:

- [ ] Adapter interface (`inspect`, `collectEvidence`, `openVerified`), local file as the first adapter
- [ ] S3-compatible adapter tested against MinIO, then Azure
- [ ] `MIGRATE` transition and `objectdns migrate`
- [ ] Consumer policy checks beyond JSON schema

Decide before wider use:

- [ ] Freshness / expiry, key rotation and revocation
- [ ] Choose a licence
