# Graph Report - ObjectDNS  (2026-12-13)

## Corpus Check
- Corpus is ~3,381 words - fits in a single context window. You may not need a graph.

## Summary
- 87 nodes · 172 edges · 8 communities (6 shown, 2 thin omitted)
- Extraction: 72% EXTRACTED · 28% INFERRED · 1% AMBIGUOUS · INFERRED: 48 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- CLI and Package
- Whitepaper Design and Prior Art
- Roadmap and Next Tasks
- Signing and Registry Core
- Client Verification and Threats
- Identity and Aliases
- Continuity Tests
- Project Config

## God Nodes (most connected - your core abstractions)
1. `ObjectDNS Technical White Paper v0.1` - 22 edges
2. `Registry` - 16 edges
3. `Client` - 13 edges
4. `serve()` - 10 edges
5. `Signed Manifest` - 9 edges
6. `ObjectDNS Mindmap and Next Tasks` - 9 edges
7. `Continuity` - 8 edges
8. `Verified Continuity` - 8 edges
9. `ObjectDNS README` - 8 edges
10. `Week 1 Protocol, Trust Model and Limitations` - 8 edges

## Surprising Connections (you probably didn't know these)
- `Registry` --references--> `Registry`  [INFERRED]
  docs/ObjectDNS_Technical_Whitepaper.pdf → src/objectdns/core.py
- `RELOCATE Transition` --references--> `Registry`  [INFERRED]
  docs/ObjectDNS_Technical_Whitepaper.pdf → src/objectdns/core.py
- `UPDATE Transition` --references--> `Registry`  [INFERRED]
  docs/ObjectDNS_Technical_Whitepaper.pdf → src/objectdns/core.py
- `Optional JSON Schema Validation` --references--> `Client`  [INFERRED]
  docs/week1.md → src/objectdns/core.py
- `Resolver` --references--> `serve()`  [INFERRED]
  docs/ObjectDNS_Technical_Whitepaper.pdf → src/objectdns/core.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Client verification flow** — docs_week1_get_resolve_protocol, docs_week1_hash_chained_history, docs_week1_local_checkpoint, docs_week1_sha256_integrity, docs_week1_json_schema_check [EXTRACTED 1.00]
- **Continuity transition types** — docs_objectdns_technical_whitepaper_relocate_transition, docs_objectdns_technical_whitepaper_update_transition, docs_objectdns_technical_whitepaper_migrate_transition, docs_objectdns_technical_whitepaper_restore_transition, docs_objectdns_technical_whitepaper_retire_transition [EXTRACTED 1.00]
- **Resolver, registry, verifier and adapter architecture** — docs_objectdns_technical_whitepaper_resolver, docs_objectdns_technical_whitepaper_registry, docs_objectdns_technical_whitepaper_verifier, docs_objectdns_technical_whitepaper_resource_adapter_interface [EXTRACTED 1.00]

## Communities (8 total, 2 thin omitted)

### Community 0 - "CLI and Package"
Cohesion: 0.22
Nodes (11): Built in Week 1 (local files only), GET /resolve Signed History, run(), objectdns CLI, init(), main(), Client, Registry (+3 more)

### Community 1 - "Whitepaper Design and Prior Art"
Cohesion: 0.14
Nodes (17): Consumer-Pinned Policy, Deployment Models (Local, Enterprise, Federated), Evidence and Trust Boundaries, Handle System / DOI, in-toto, IPFS / IPNS, Open Policy Agent, Prior Art and Defensibility (+9 more)

### Community 2 - "Roadmap and Next Tasks"
Cohesion: 0.18
Nodes (15): ObjectDNS Mindmap and Next Tasks, Gaps: resolve/verify commands, RETIRE/RESTORE, verification results, resolve by ID, RFC 8785, Open Decisions: freshness, key rotation, revocation, licence, Weeks 3-4: Adapter interface, S3/MinIO, Azure, MIGRATE, policy checks, Weeks 5-12: attack tests, benchmarks, daemon, second SDK, conformance, caching, Implementation Roadmap (weeks 1-12), MIGRATE Transition, Minimum Viable Demonstration (register, resolve, migrate, verify) (+7 more)

### Community 3 - "Signing and Registry Core"
Cohesion: 0.24
Nodes (9): Ed25519 Signatures, Registry, Resolver, Signed Manifest, Deterministic Python JSON Encoding, canonical(), digest(), sign() (+1 more)

### Community 4 - "Client Verification and Threats"
Cohesion: 0.29
Nodes (8): Monotonic Checkpoints against Rollback, Threat Model and Mitigations, Verification/Use Race Avoidance, Hash-Chained Manifest History, Optional JSON Schema Validation, Client Local Checkpoint, SHA-256 Byte Integrity Check, Week 1 Protocol, Trust Model and Limitations

### Community 5 - "Identity and Aliases"
Cohesion: 0.33
Nodes (7): Human-Readable Alias, Identity Separate from Location, Permanent Logical ID, watchTowr Abandoned S3 Buckets Research (2025), Authority Key Pair, Client.open Verified Read, ObjectDNS README

## Ambiguous Edges - Review These
- `Consumer-Pinned Policy` → `The Update Framework (TUF)`  [AMBIGUOUS]
  docs/ObjectDNS_Technical_Whitepaper.pdf · relation: semantically_similar_to

## Knowledge Gaps
- **10 isolated node(s):** `objectdns`, `Human-Readable Alias`, `Deployment Models (Local, Enterprise, Federated)`, `Handle System / DOI`, `W3C DID Core` (+5 more)
  These have ≤1 connection - possible missing edges or undocumented components.
- **2 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **What is the exact relationship between `Consumer-Pinned Policy` and `The Update Framework (TUF)`?**
  _Edge tagged AMBIGUOUS (relation: semantically_similar_to) - confidence is low._
- **Why does `ObjectDNS Technical White Paper v0.1` connect `Whitepaper Design and Prior Art` to `Roadmap and Next Tasks`, `Signing and Registry Core`, `Client Verification and Threats`, `Identity and Aliases`?**
  _High betweenness centrality (0.341) - this node is a cross-community bridge._
- **Why does `Client` connect `CLI and Package` to `Whitepaper Design and Prior Art`, `Signing and Registry Core`, `Client Verification and Threats`, `Identity and Aliases`?**
  _High betweenness centrality (0.203) - this node is a cross-community bridge._
- **Why does `Registry` connect `CLI and Package` to `Roadmap and Next Tasks`, `Signing and Registry Core`, `Client Verification and Threats`, `Identity and Aliases`?**
  _High betweenness centrality (0.170) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `Registry` (e.g. with `Built in Week 1 (local files only)` and `Permanent Logical ID`) actually correct?**
  _`Registry` has 9 INFERRED edges - model-reasoned connections that need verification._
- **Are the 8 inferred relationships involving `Client` (e.g. with `Built in Week 1 (local files only)` and `Verification/Use Race Avoidance`) actually correct?**
  _`Client` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Are the 5 inferred relationships involving `serve()` (e.g. with `Built in Week 1 (local files only)` and `Resolver`) actually correct?**
  _`serve()` has 5 INFERRED edges - model-reasoned connections that need verification._