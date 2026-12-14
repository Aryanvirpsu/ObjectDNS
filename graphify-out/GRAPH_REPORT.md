# Graph Report - ObjectDNS  (2026-12-14)

## Corpus Check
- 9 files · ~4,467 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 116 nodes · 243 edges · 12 communities (9 shown, 3 thin omitted)
- Extraction: 79% EXTRACTED · 21% INFERRED · 0% AMBIGUOUS · INFERRED: 51 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `7c2c3c7a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Signed Manifest
- ObjectDNS Technical White Paper v0.1
- ObjectDNS Mindmap and Next Tasks
- core.py
- Week 1 Protocol, Trust Model and Limitations
- ObjectDNS README
- Continuity
- objectdns
- Cli
- Client
- Implementation Roadmap (weeks 1-12)
- Weeks 3-4: Adapter interface, S3/MinIO, Azure, MIGRATE, policy checks

## God Nodes (most connected - your core abstractions)
1. `ObjectDNS Technical White Paper v0.1` - 22 edges
2. `Registry` - 17 edges
3. `Client` - 17 edges
4. `Cli` - 12 edges
5. `Continuity` - 11 edges
6. `serve()` - 10 edges
7. `main()` - 9 edges
8. `Signed Manifest` - 9 edges
9. `ObjectDNS Mindmap and Next Tasks` - 9 edges
10. `Retired` - 8 edges

## Surprising Connections (you probably didn't know these)
- `Ed25519 Signatures` --references--> `sign()`  [INFERRED]
  docs/ObjectDNS_Technical_Whitepaper.pdf → src/objectdns/core.py
- `Registry` --references--> `Registry`  [INFERRED]
  docs/ObjectDNS_Technical_Whitepaper.pdf → src/objectdns/core.py
- `RELOCATE Transition` --references--> `Registry`  [INFERRED]
  docs/ObjectDNS_Technical_Whitepaper.pdf → src/objectdns/core.py
- `UPDATE Transition` --references--> `Registry`  [INFERRED]
  docs/ObjectDNS_Technical_Whitepaper.pdf → src/objectdns/core.py
- `Optional JSON Schema Validation` --references--> `Client`  [INFERRED]
  docs/week1.md → src/objectdns/core.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Client verification flow** — docs_week1_get_resolve_protocol, docs_week1_hash_chained_history, docs_week1_local_checkpoint, docs_week1_sha256_integrity, docs_week1_json_schema_check [EXTRACTED 1.00]
- **Continuity transition types** — docs_objectdns_technical_whitepaper_relocate_transition, docs_objectdns_technical_whitepaper_update_transition, docs_objectdns_technical_whitepaper_migrate_transition, docs_objectdns_technical_whitepaper_restore_transition, docs_objectdns_technical_whitepaper_retire_transition [EXTRACTED 1.00]
- **Resolver, registry, verifier and adapter architecture** — docs_objectdns_technical_whitepaper_resolver, docs_objectdns_technical_whitepaper_registry, docs_objectdns_technical_whitepaper_verifier, docs_objectdns_technical_whitepaper_resource_adapter_interface [EXTRACTED 1.00]

## Communities (12 total, 3 thin omitted)

### Community 0 - "Signed Manifest"
Cohesion: 0.25
Nodes (8): Consumer-Pinned Policy, Ed25519 Signatures, Registry, Resolver, RFC 8785 Canonical JSON, Signed Manifest, The Update Framework (TUF), Verifier and Policy Engine

### Community 1 - "ObjectDNS Technical White Paper v0.1"
Cohesion: 0.18
Nodes (11): Deployment Models (Local, Enterprise, Federated), Handle System / DOI, in-toto, IPFS / IPNS, Open Policy Agent, Prior Art and Defensibility, Tahoe-LAFS, POST /v1/resolve Protocol (proposed) (+3 more)

### Community 2 - "ObjectDNS Mindmap and Next Tasks"
Cohesion: 0.28
Nodes (9): ObjectDNS Mindmap and Next Tasks, Gaps: resolve/verify commands, RETIRE/RESTORE, verification results, resolve by ID, RFC 8785, Open Decisions: freshness, key rotation, revocation, licence, RELOCATE Transition, RESTORE Transition, RETIRE Transition, UPDATE Transition, Verified Continuity (+1 more)

### Community 3 - "core.py"
Cohesion: 0.23
Nodes (9): Deterministic Python JSON Encoding, canonical(), digest(), fetch_history(), The signed history ends in RETIRE: verified, but there is nothing to open., Retired, sign(), verify() (+1 more)

### Community 4 - "Week 1 Protocol, Trust Model and Limitations"
Cohesion: 0.29
Nodes (8): Monotonic Checkpoints against Rollback, Threat Model and Mitigations, Verification/Use Race Avoidance, Hash-Chained Manifest History, Optional JSON Schema Validation, Client Local Checkpoint, SHA-256 Byte Integrity Check, Week 1 Protocol, Trust Model and Limitations

### Community 5 - "ObjectDNS README"
Cohesion: 0.33
Nodes (7): Human-Readable Alias, Identity Separate from Location, Permanent Logical ID, watchTowr Abandoned S3 Buckets Research (2025), Authority Key Pair, Client.open Verified Read, ObjectDNS README

### Community 9 - "Client"
Cohesion: 0.15
Nodes (18): Built in Week 1 (local files only), GET /resolve Signed History, run(), objectdns CLI, init(), local_history(), LocalClient, main() (+10 more)

### Community 10 - "Implementation Roadmap (weeks 1-12)"
Cohesion: 0.67
Nodes (3): Weeks 5-12: attack tests, benchmarks, daemon, second SDK, conformance, caching, Implementation Roadmap (weeks 1-12), Minimum Viable Demonstration (register, resolve, migrate, verify)

### Community 11 - "Weeks 3-4: Adapter interface, S3/MinIO, Azure, MIGRATE, policy checks"
Cohesion: 0.40
Nodes (5): Weeks 3-4: Adapter interface, S3/MinIO, Azure, MIGRATE, policy checks, Evidence and Trust Boundaries, MIGRATE Transition, Resource Adapter Interface (inspect, collectEvidence, openVerified), Verification Decision (VERIFIED, REJECTED, INDETERMINATE, RETIRED)

## Ambiguous Edges - Review These
- `The Update Framework (TUF)` → `Consumer-Pinned Policy`  [AMBIGUOUS]
  docs/ObjectDNS_Technical_Whitepaper.pdf · relation: semantically_similar_to

## Knowledge Gaps
- **10 isolated node(s):** `objectdns`, `Deployment Models (Local, Enterprise, Federated)`, `Handle System / DOI`, `in-toto`, `IPFS / IPNS` (+5 more)
  These have ≤1 connection - possible missing edges or undocumented components.
- **3 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **What is the exact relationship between `The Update Framework (TUF)` and `Consumer-Pinned Policy`?**
  _Edge tagged AMBIGUOUS (relation: semantically_similar_to) - confidence is low._
- **Why does `Client` connect `Client` to `Signed Manifest`, `core.py`, `Week 1 Protocol, Trust Model and Limitations`, `ObjectDNS README`?**
  _High betweenness centrality (0.248) - this node is a cross-community bridge._
- **Why does `ObjectDNS Technical White Paper v0.1` connect `ObjectDNS Technical White Paper v0.1` to `Signed Manifest`, `ObjectDNS Mindmap and Next Tasks`, `Week 1 Protocol, Trust Model and Limitations`, `ObjectDNS README`, `Implementation Roadmap (weeks 1-12)`, `Weeks 3-4: Adapter interface, S3/MinIO, Azure, MIGRATE, policy checks`?**
  _High betweenness centrality (0.246) - this node is a cross-community bridge._
- **Why does `Registry` connect `Client` to `Signed Manifest`, `ObjectDNS Mindmap and Next Tasks`, `core.py`, `Week 1 Protocol, Trust Model and Limitations`, `ObjectDNS README`?**
  _High betweenness centrality (0.168) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `Registry` (e.g. with `Built in Week 1 (local files only)` and `Permanent Logical ID`) actually correct?**
  _`Registry` has 9 INFERRED edges - model-reasoned connections that need verification._
- **Are the 8 inferred relationships involving `Client` (e.g. with `Built in Week 1 (local files only)` and `Verification/Use Race Avoidance`) actually correct?**
  _`Client` has 8 INFERRED edges - model-reasoned connections that need verification._
- **What connects `objectdns`, `Deployment Models (Local, Enterprise, Federated)`, `Handle System / DOI` to the rest of the system?**
  _10 weakly-connected nodes found - possible documentation gaps or missing edges._