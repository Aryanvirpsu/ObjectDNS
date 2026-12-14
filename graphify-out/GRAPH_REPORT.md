# Graph Report - ObjectDNS  (2026-12-14)

## Corpus Check
- 10 files · ~4,467 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 121 nodes · 263 edges · 14 communities (10 shown, 4 thin omitted)
- Extraction: 73% EXTRACTED · 27% INFERRED · 0% AMBIGUOUS · INFERRED: 71 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Signing, History and Threats
- Whitepaper Prior Art
- Continuity Tests
- CLI Tests
- Client and Resolver Access
- CLI Commands and Verdicts
- Roadmap
- Transitions and Next Tasks
- Retirement and Exit Codes
- Consumer Policy and Verification
- Registry
- Identity and Aliases
- Package Init
- Project Config

## God Nodes (most connected - your core abstractions)
1. `ObjectDNS Technical White Paper v0.1` - 22 edges
2. `Registry` - 17 edges
3. `Client` - 15 edges
4. `Cli` - 12 edges
5. `Retired` - 11 edges
6. `Continuity` - 11 edges
7. `serve()` - 10 edges
8. `Week 1 Protocol, Trust Model and Limitations` - 10 edges
9. `Signed Manifest` - 9 edges
10. `verify()` - 9 edges

## Surprising Connections (you probably didn't know these)
- `Resolver` --references--> `serve()`  [INFERRED]
  docs/ObjectDNS_Technical_Whitepaper.pdf → src/objectdns/core.py
- `RELOCATE Transition` --references--> `Registry`  [INFERRED]
  docs/ObjectDNS_Technical_Whitepaper.pdf → src/objectdns/core.py
- `UPDATE Transition` --references--> `Registry`  [INFERRED]
  docs/ObjectDNS_Technical_Whitepaper.pdf → src/objectdns/core.py
- `Ed25519 Signatures` --references--> `sign()`  [INFERRED]
  docs/ObjectDNS_Technical_Whitepaper.pdf → src/objectdns/core.py
- `Registry` --references--> `Registry`  [INFERRED]
  docs/ObjectDNS_Technical_Whitepaper.pdf → src/objectdns/core.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Client verification flow** — docs_week1_get_resolve_protocol, docs_week1_pinned_trust_anchors, docs_week1_hash_chained_history, docs_week1_local_checkpoint, docs_week1_sha256_integrity, docs_week1_json_schema_check [EXTRACTED 1.00]
- **Continuity transition types** — docs_objectdns_technical_whitepaper_relocate_transition, docs_objectdns_technical_whitepaper_update_transition, docs_objectdns_technical_whitepaper_migrate_transition, docs_objectdns_technical_whitepaper_restore_transition, docs_objectdns_technical_whitepaper_retire_transition [EXTRACTED 1.00]
- **Resolver, registry, verifier and adapter architecture** — docs_objectdns_technical_whitepaper_resolver, docs_objectdns_technical_whitepaper_registry, docs_objectdns_technical_whitepaper_verifier, docs_objectdns_technical_whitepaper_resource_adapter_interface [EXTRACTED 1.00]

## Communities (14 total, 4 thin omitted)

### Community 0 - "Signing, History and Threats"
Cohesion: 0.16
Nodes (19): Ed25519 Signatures, Resolver, RFC 8785 Canonical JSON, Monotonic Checkpoints against Rollback, Signed Manifest, Threat Model and Mitigations, Verification/Use Race Avoidance, Hash-Chained Manifest History (+11 more)

### Community 1 - "Whitepaper Prior Art"
Cohesion: 0.18
Nodes (12): Deployment Models (Local, Enterprise, Federated), Handle System / DOI, Identity Separate from Location, in-toto, IPFS / IPNS, Open Policy Agent, Prior Art and Defensibility, Tahoe-LAFS (+4 more)

### Community 4 - "Client and Resolver Access"
Cohesion: 0.22
Nodes (6): POST /v1/resolve Protocol (proposed), GET /resolve Signed History, LocalClient, make_client(), Client that reads history straight from the registry file instead of a resolver., Client

### Community 5 - "CLI Commands and Verdicts"
Cohesion: 0.33
Nodes (9): objectdns CLI, objectdns resolve (Unverified Binding), Verify Verdicts: VERIFIED, REJECTED, INDETERMINATE, RETIRED, init(), main(), Show the current binding. Deliberately checks nothing: that is verify's job., resolve(), fetch_history() (+1 more)

### Community 6 - "Roadmap"
Cohesion: 0.29
Nodes (8): ObjectDNS Mindmap and Next Tasks, Open Decisions: freshness, key rotation, revocation, licence, Weeks 3-4: Adapter interface, S3/MinIO, Azure, MIGRATE, policy checks, Weeks 5-12: attack tests, benchmarks, daemon, second SDK, conformance, caching, Implementation Roadmap (weeks 1-12), MIGRATE Transition, Minimum Viable Demonstration (register, resolve, migrate, verify), Week 1 Limitations

### Community 7 - "Transitions and Next Tasks"
Cohesion: 0.38
Nodes (7): Next Tasks: SDK verdicts, resolve by ID, RFC 8785, RELOCATE Transition, RESTORE Transition, RETIRE Transition, UPDATE Transition, Verified Continuity, Signed Retirement and Explicit Restore

### Community 8 - "Retirement and Exit Codes"
Cohesion: 0.47
Nodes (6): Built in Week 1 (local files only), Exit 0 VERIFIED, 1 REJECTED (bad evidence), 2 INDETERMINATE (no evidence), 3…, verify(), The signed history ends in RETIRE: verified, but there is nothing to open., Retired, ValueError

### Community 9 - "Consumer Policy and Verification"
Cohesion: 0.33
Nodes (6): Consumer-Pinned Policy, Evidence and Trust Boundaries, Resource Adapter Interface (inspect, collectEvidence, openVerified), The Update Framework (TUF), Verification Decision (VERIFIED, REJECTED, INDETERMINATE, RETIRED), Verifier and Policy Engine

### Community 10 - "Registry"
Cohesion: 0.33
Nodes (3): Registry, local_history(), Registry

### Community 11 - "Identity and Aliases"
Cohesion: 0.40
Nodes (5): Human-Readable Alias, Permanent Logical ID, Authority Key Pair, Client.open Verified Read, ObjectDNS README

## Ambiguous Edges - Review These
- `The Update Framework (TUF)` → `Consumer-Pinned Policy`  [AMBIGUOUS]
  docs/ObjectDNS_Technical_Whitepaper.pdf · relation: semantically_similar_to

## Knowledge Gaps
- **10 isolated node(s):** `objectdns`, `Deployment Models (Local, Enterprise, Federated)`, `Handle System / DOI`, `in-toto`, `IPFS / IPNS` (+5 more)
  These have ≤1 connection - possible missing edges or undocumented components.
- **4 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **What is the exact relationship between `The Update Framework (TUF)` and `Consumer-Pinned Policy`?**
  _Edge tagged AMBIGUOUS (relation: semantically_similar_to) - confidence is low._
- **Why does `ObjectDNS Technical White Paper v0.1` connect `Whitepaper Prior Art` to `Signing, History and Threats`, `Client and Resolver Access`, `Roadmap`, `Transitions and Next Tasks`, `Consumer Policy and Verification`, `Identity and Aliases`?**
  _High betweenness centrality (0.231) - this node is a cross-community bridge._
- **Why does `Client` connect `Client and Resolver Access` to `Signing, History and Threats`, `Continuity Tests`, `CLI Commands and Verdicts`, `Retirement and Exit Codes`, `Consumer Policy and Verification`, `Identity and Aliases`, `Package Init`?**
  _High betweenness centrality (0.184) - this node is a cross-community bridge._
- **Why does `Registry` connect `Registry` to `Signing, History and Threats`, `Continuity Tests`, `Client and Resolver Access`, `CLI Commands and Verdicts`, `Transitions and Next Tasks`, `Retirement and Exit Codes`, `Identity and Aliases`, `Package Init`?**
  _High betweenness centrality (0.147) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `Registry` (e.g. with `Built in Week 1 (local files only)` and `Permanent Logical ID`) actually correct?**
  _`Registry` has 9 INFERRED edges - model-reasoned connections that need verification._
- **Are the 6 inferred relationships involving `Client` (e.g. with `Built in Week 1 (local files only)` and `Verification/Use Race Avoidance`) actually correct?**
  _`Client` has 6 INFERRED edges - model-reasoned connections that need verification._
- **Are the 4 inferred relationships involving `Retired` (e.g. with `Built in Week 1 (local files only)` and `Signed Retirement and Explicit Restore`) actually correct?**
  _`Retired` has 4 INFERRED edges - model-reasoned connections that need verification._