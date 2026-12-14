# Graph Report - ObjectDNS  (2026-12-14)

## Corpus Check
- 9 files · ~4,107 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 108 nodes · 221 edges · 14 communities (10 shown, 4 thin omitted)
- Extraction: 78% EXTRACTED · 22% INFERRED · 0% AMBIGUOUS · INFERRED: 48 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `949ed5b3`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Client
- ObjectDNS Technical White Paper v0.1
- ObjectDNS Mindmap and Next Tasks
- core.py
- Week 1 Protocol, Trust Model and Limitations
- ObjectDNS README
- Continuity
- objectdns
- Cli
- cli.py
- Registry
- Weeks 3-4: Adapter interface, S3/MinIO, Azure, MIGRATE, policy checks
- serve
- resolve

## God Nodes (most connected - your core abstractions)
1. `ObjectDNS Technical White Paper v0.1` - 22 edges
2. `Registry` - 17 edges
3. `Client` - 17 edges
4. `Cli` - 11 edges
5. `serve()` - 10 edges
6. `main()` - 9 edges
7. `Signed Manifest` - 9 edges
8. `ObjectDNS Mindmap and Next Tasks` - 9 edges
9. `Continuity` - 8 edges
10. `Verified Continuity` - 8 edges

## Surprising Connections (you probably didn't know these)
- `Registry` --references--> `Registry`  [INFERRED]
  docs/ObjectDNS_Technical_Whitepaper.pdf → src/objectdns/core.py
- `Optional JSON Schema Validation` --references--> `Client`  [INFERRED]
  docs/week1.md → src/objectdns/core.py
- `Resolver` --references--> `serve()`  [INFERRED]
  docs/ObjectDNS_Technical_Whitepaper.pdf → src/objectdns/core.py
- `Authority Key Pair` --references--> `init()`  [INFERRED]
  README.md → src/objectdns/cli.py
- `Hash-Chained Manifest History` --references--> `digest()`  [INFERRED]
  docs/week1.md → src/objectdns/core.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Client verification flow** — docs_week1_get_resolve_protocol, docs_week1_hash_chained_history, docs_week1_local_checkpoint, docs_week1_sha256_integrity, docs_week1_json_schema_check [EXTRACTED 1.00]
- **Continuity transition types** — docs_objectdns_technical_whitepaper_relocate_transition, docs_objectdns_technical_whitepaper_update_transition, docs_objectdns_technical_whitepaper_migrate_transition, docs_objectdns_technical_whitepaper_restore_transition, docs_objectdns_technical_whitepaper_retire_transition [EXTRACTED 1.00]
- **Resolver, registry, verifier and adapter architecture** — docs_objectdns_technical_whitepaper_resolver, docs_objectdns_technical_whitepaper_registry, docs_objectdns_technical_whitepaper_verifier, docs_objectdns_technical_whitepaper_resource_adapter_interface [EXTRACTED 1.00]

## Communities (14 total, 4 thin omitted)

### Community 1 - "ObjectDNS Technical White Paper v0.1"
Cohesion: 0.18
Nodes (12): Consumer-Pinned Policy, Deployment Models (Local, Enterprise, Federated), Handle System / DOI, in-toto, IPFS / IPNS, Open Policy Agent, Prior Art and Defensibility, Tahoe-LAFS (+4 more)

### Community 2 - "ObjectDNS Mindmap and Next Tasks"
Cohesion: 0.36
Nodes (8): ObjectDNS Mindmap and Next Tasks, Gaps: resolve/verify commands, RETIRE/RESTORE, verification results, resolve by ID, RFC 8785, Weeks 5-12: attack tests, benchmarks, daemon, second SDK, conformance, caching, Implementation Roadmap (weeks 1-12), Minimum Viable Demonstration (register, resolve, migrate, verify), RESTORE Transition, RETIRE Transition, Verified Continuity

### Community 3 - "core.py"
Cohesion: 0.25
Nodes (11): Ed25519 Signatures, Registry, Resolver, RFC 8785 Canonical JSON, Signed Manifest, Deterministic Python JSON Encoding, canonical(), digest() (+3 more)

### Community 4 - "Week 1 Protocol, Trust Model and Limitations"
Cohesion: 0.18
Nodes (12): Open Decisions: freshness, key rotation, revocation, licence, Monotonic Checkpoints against Rollback, Threat Model and Mitigations, POST /v1/resolve Protocol (proposed), Verification/Use Race Avoidance, GET /resolve Signed History, Hash-Chained Manifest History, Optional JSON Schema Validation (+4 more)

### Community 5 - "ObjectDNS README"
Cohesion: 0.33
Nodes (7): Human-Readable Alias, Identity Separate from Location, Permanent Logical ID, watchTowr Abandoned S3 Buckets Research (2025), Authority Key Pair, Client.open Verified Read, ObjectDNS README

### Community 9 - "cli.py"
Cohesion: 0.32
Nodes (6): init(), LocalClient, make_client(), Client that reads history straight from the registry file instead of a resolver., Exit 0 VERIFIED, 1 REJECTED (evidence is bad), 2 INDETERMINATE (evidence…, verify()

### Community 10 - "Registry"
Cohesion: 0.29
Nodes (4): RELOCATE Transition, UPDATE Transition, run(), Registry

### Community 11 - "Weeks 3-4: Adapter interface, S3/MinIO, Azure, MIGRATE, policy checks"
Cohesion: 0.33
Nodes (6): Weeks 3-4: Adapter interface, S3/MinIO, Azure, MIGRATE, policy checks, Evidence and Trust Boundaries, MIGRATE Transition, Resource Adapter Interface (inspect, collectEvidence, openVerified), Verification Decision (VERIFIED, REJECTED, INDETERMINATE, RETIRED), Verifier and Policy Engine

### Community 12 - "serve"
Cohesion: 0.83
Nodes (4): Built in Week 1 (local files only), objectdns CLI, main(), serve()

### Community 13 - "resolve"
Cohesion: 0.50
Nodes (3): local_history(), Show the current binding. Deliberately checks nothing: that is verify's job., resolve()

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
- **Why does `ObjectDNS Technical White Paper v0.1` connect `ObjectDNS Technical White Paper v0.1` to `ObjectDNS Mindmap and Next Tasks`, `core.py`, `Week 1 Protocol, Trust Model and Limitations`, `ObjectDNS README`, `Weeks 3-4: Adapter interface, S3/MinIO, Azure, MIGRATE, policy checks`?**
  _High betweenness centrality (0.265) - this node is a cross-community bridge._
- **Why does `Client` connect `Client` to `core.py`, `Week 1 Protocol, Trust Model and Limitations`, `ObjectDNS README`, `cli.py`, `Registry`, `Weeks 3-4: Adapter interface, S3/MinIO, Azure, MIGRATE, policy checks`, `serve`?**
  _High betweenness centrality (0.246) - this node is a cross-community bridge._
- **Why does `Registry` connect `Registry` to `Client`, `core.py`, `Week 1 Protocol, Trust Model and Limitations`, `ObjectDNS README`, `cli.py`, `serve`, `resolve`?**
  _High betweenness centrality (0.170) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `Registry` (e.g. with `Built in Week 1 (local files only)` and `Permanent Logical ID`) actually correct?**
  _`Registry` has 9 INFERRED edges - model-reasoned connections that need verification._
- **Are the 8 inferred relationships involving `Client` (e.g. with `Built in Week 1 (local files only)` and `Verification/Use Race Avoidance`) actually correct?**
  _`Client` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Are the 5 inferred relationships involving `serve()` (e.g. with `Built in Week 1 (local files only)` and `Resolver`) actually correct?**
  _`serve()` has 5 INFERRED edges - model-reasoned connections that need verification._