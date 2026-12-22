# 0001. Use a modular custom core with local regulated rail adapters

- Status: proposed
- Date: 2026-12-22
- Deciders: Kyron Engineering Leadership, Client CTO/Founders, Compliance Lead (to confirm in Discovery)
- Tags: architecture, build-vs-buy, ownership, pjp

## Context and Problem Statement

The client holds a Bank Indonesia PJP e-money license with no existing software built yet, and wants Kyron Engineering to build and manage the entire platform before eventually taking ownership. Under Bank Indonesia regulations, the license holder remains directly accountable for its core ledger, float controls, security, and IT audit readiness. We must decide how to structure the build-vs-buy boundary for the e-money core.

## Decision Drivers

- Full client IP ownership and zero vendor lock-in (*Kyron: "We build. We teach. You own."*)
- Transparent auditability for Bank Indonesia IT audits and ISO 27001 reviews
- Ability to swap or add Indonesian regulated rails (Escrow Bank, QRIS/ASPI, BI-FAST, e-KYC) without rewriting business logic
- Maintainability by a standard in-house engineering team after handover
- Time-to-market balanced against long-term total cost of ownership (TCO)

## Considered Options

1. **Modular custom core + local regulated rail adapters** (Approach A)
2. **Open-core ledger engine + custom PJP compliance/app layer** (Approach B — e.g., Formance or TigerBeetle)
3. **Commercial white-label e-money core + Kyron as integrator & managed ops** (Approach C)

## Decision Outcome

Chosen option: **Option 1 — Modular custom core + local regulated rail adapters**, because it gives the client 100% IP ownership, clean BI auditability, and minimal specialized operational dependencies during long-term handover.

**Discovery Checkpoint:** Option 2 remains explicitly open for re-evaluation during Phase 0 Discovery once the client confirms target peak TPS, go-live deadline, and in-house ops maturity.

### Consequences

- Good: Zero per-transaction vendor licensing fees and zero black-box risk during BI audits.
- Good: Regulated rails (VA, BI-FAST, QRIS, Dukcapil, AML) are isolated inside adapters so partner changes do not destabilize the core ledger.
- Good: Matches Kyron's progressive ownership-transfer model directly.
- Bad: Higher initial engineering effort on the ledger and reconciliation engine compared to licensing a ready-made white-label core.
- Neutral: Requires disciplined engineering, automated tests, and double-entry accounting invariants from day one.

## Pros and Cons of the Options

### Option 1 — Modular custom core + local rail adapters
- Good: Complete IP ownership, standard technology stack, easiest long-term auditability and handover.
- Bad: Longer Phase 1 build than white-label; requires careful financial-engineering review.

### Option 2 — Open-core ledger engine + custom PJP layer
- Good: Faster ledger implementation with battle-tested double-entry primitives and no commercial lock-in.
- Bad: Introduces a specialized third-party runtime that both Kyron and the client's future team must learn to operate, upgrade, and debug.

### Option 3 — Commercial white-label core
- Good: Fastest path to a demoable app.
- Bad: Permanent vendor lock-in, recurring licensing fees, limited visibility for BI IT audits, and conflicts directly with Kyron's no-lock-in positioning.

## More Information

- Linked from [arc42 §9 Architecture Decisions](../02-arc42-system-architecture.md#9-architecture-decisions)
- Related: [ADR-0002](0002-immutable-double-entry-ledger-on-postgresql.md)
