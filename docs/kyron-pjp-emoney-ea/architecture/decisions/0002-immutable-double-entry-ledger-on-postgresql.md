# 0002. Build an immutable double-entry ledger on PostgreSQL

- Status: proposed
- Date: 2026-12-22
- Deciders: Kyron Backend & Data Leads, Client Finance/Audit Lead (to confirm in Discovery)
- Tags: ledger, data, integrity, accounting

## Context and Problem Statement

An e-money platform must guarantee 1:1 backing of customer balances against funds held in the Sponsor/Escrow Bank float account, survive duplicate webhooks or concurrent transfers without losing money, and produce an indisputable audit trail. We must select the accounting model and primary data store for `ea:kyron:pjp:container:core-ledger`.

## Decision Drivers

- Strong ACID transactional guarantees (`DR = CR` enforced atomically)
- Immutable append-only history suitable for Bank Indonesia audits and 3-way reconciliation
- Idempotent posting under retries and concurrent callbacks
- Widely understood operational skill set for future client engineers
- Cost-effective operation at early-to-mid scale with a clear upgrade path

## Considered Options

1. **Append-only double-entry ledger schema on PostgreSQL (Multi-AZ)**
2. **Specialized open-core ledger database (e.g., TigerBeetle or Formance)**
3. **Mutable balance column in a document / NoSQL database**

## Decision Outcome

Chosen option: **Option 1 — Append-only double-entry ledger schema on PostgreSQL (Multi-AZ)**, because it provides strict ACID guarantees, native SQL reporting for reconciliation and BI/PPATK exports, and the lowest operational burden for a client team inheriting the system.

### Consequences

- Good: Every balance change is traceable to an immutable journal entry; corrections are reversals, never overwrites.
- Good: Finance and compliance teams can reconcile directly against standard PostgreSQL read replicas.
- Good: Any senior backend/DBA engineer can operate, back up, and tune PostgreSQL without niche training.
- Bad: Very high hot-account contention (e.g., a single global fee or escrow clearing account at thousands of TPS) requires careful account sharding, advisory locking, or future migration.
- Neutral: `core-ledger` exposes a clean internal API so a specialized ledger engine (Option 2) can be swapped in later if peak TPS warrants it.

## Pros and Cons of the Options

### Option 1 — PostgreSQL append-only double-entry ledger
- Good: Mature, ACID-compliant, familiar ops, strong ecosystem (PITR, read replicas, encryption, auditing).
- Bad: Needs explicit concurrency design for hot clearing accounts at extreme scale.

### Option 2 — Specialized open-core ledger (TigerBeetle / Formance)
- Good: Engineered specifically for ultra-high-throughput financial accounting.
- Bad: Adds specialized infrastructure and operational learning curve before Day-1 volume justifies it.

### Option 3 — Mutable balance in NoSQL / document store
- Good: Simple initial prototype.
- Bad: Unacceptable risk of race conditions, missing audit history, and silent float drift for a regulated e-money platform.

## More Information

- Linked from [arc42 §9 Architecture Decisions](../02-arc42-system-architecture.md#9-architecture-decisions)
- Related: [ADR-0001](0001-modular-custom-core-with-rail-adapters.md)
