# Kyron Engineering — Indonesia PJP E-Money Enterprise Architecture Blueprint

> **Approach:** Modular Custom Core + Local Regulated Rail Adapters (Approach A)  
> **Engagement Model:** *"We build. We teach. You own."* — Discovery-first, operations included, zero vendor lock-in.  
> **Architecture Frameworks:** ArchiMate 3.x · C4 Model (Mermaid + Structurizr DSL) · arc42 (`ESSENTIAL`) · MADR ADRs  
> **Status:** Proposal / Pre-Discovery Blueprint (`2026-12-22`)

---

## Executive Summary

You already hold a **Bank Indonesia PJP (Penyedia Jasa Pembayaran) Category 1 e-money license** and need an engineering partner to build and operate the platform from scratch. Under Bank Indonesia regulations, a PJP licensee **cannot outsource away regulatory accountability** for its core payment ledger, 1:1 Dana Float reconciliation, audit trails, security, or disaster recovery.

Most agencies build black-box systems or lock clients into white-label cores with permanent per-transaction fees. **Kyron Engineering's model directly solves that regulatory and business risk:**

1. **Zero vendor lock-in & full IP ownership** — Clean, standard, well-documented code and infrastructure you legally and technically own.
2. **Audit-ready from day one** — Immutable double-entry accounting, traceability across every transaction, Indonesia data residency, and documented architecture decisions (ADRs) ready for Bank Indonesia, UU PDP, and ISO 27001 reviews.
3. **Running it is part of the job** — Monitoring, backups, incident response, reconciliation alerts, and recovery plans are engineered into the platform, not bolted on after launch.
4. **A transfer that actually works** — Progressive handover so your in-house team (or any future team) can operate, audit, and evolve the platform without relying on a single vendor.

---

## Size of Work & Phased Shape

This is a **full greenfield regulated fintech platform**. Rather than quoting a fixed-price build before confirming your PJP Category 1 sub-activities, PSP classification, and partner readiness, Kyron opens with a **fixed-scope 2–4 week Discovery & EA Blueprint** that produces artifacts you keep regardless of whether you proceed.

| Phase | Focus | Typical Outcome |
|---|---|---|
| **Phase 0** | Discovery & EA Blueprint (2–4 weeks) | Confirmed PJP category, partner readiness, costed roadmap, signed-off ADRs |
| **Phase 1** | Core Wallet MVP | Mobile app, e-KYC, immutable double-entry ledger, Escrow VA top-up, P2P, ops portal |
| **Phase 2** | Ecosystem & Regulated Rails | QRIS / ASPI switching, merchant flows, SNAP BI APIs, automated reconciliation, BI/PPATK reporting |
| **Phase 3** | Scale, Hardening & Ownership Transfer | DR drills, pen-testing, ISO 27001 alignment, runbooks, progressive handover checklist |

---

## Package Contents

| Artifact | Framework / Purpose | Audience |
|---|---|---|
| [Kyron_Indonesia_PJP_EMoney_EA_Blueprint_2026.pdf](Kyron_Indonesia_PJP_EMoney_EA_Blueprint_2026.pdf) | **10-page client-ready editorial PDF** (matching `kyron-company-profile`) | Client executives, founders, compliance |
| [build_ea_pdf.py](build_ea_pdf.py) | ReportLab PDF generator script | Kyron team (rebuild/customize PDF) |
| [README.md](README.md) | Executive summary, positioning & meeting guide | Client executives, Kyron leadership |
| [discovery/client-discovery-checklist.md](discovery/client-discovery-checklist.md) | 3-step Discovery offer, questionnaire, roadmap & 8 proof metrics | Sales/Discovery lead, client product/compliance |
| [architecture/01-enterprise-capability-map.md](architecture/01-enterprise-capability-map.md) | **ArchiMate 3.x** layered view & capability-to-app traceability | Enterprise architects, COO, CTO, compliance |
| [architecture/02-arc42-system-architecture.md](architecture/02-arc42-system-architecture.md) | **arc42 (`ESSENTIAL`)** with **C4 Context & Container** views + runtime flows | Engineers, technical reviewers, auditors |
| [architecture/diagrams/workspace.dsl](architecture/diagrams/workspace.dsl) | **Structurizr DSL** single-source-of-truth C4 model | Architects, developers (import into Structurizr Lite) |
| [architecture/decisions/README.md](architecture/decisions/README.md) | **MADR ADR** index | Engineering leads, auditors |
| [architecture/decisions/0001-modular-custom-core-with-rail-adapters.md](architecture/decisions/0001-modular-custom-core-with-rail-adapters.md) | Build approach: custom core vs. open-core vs. white-label | CTO, founders, architects |
| [architecture/decisions/0002-immutable-double-entry-ledger-on-postgresql.md](architecture/decisions/0002-immutable-double-entry-ledger-on-postgresql.md) | Ledger architecture: PostgreSQL vs. specialized ledger vs. NoSQL | Backend & data leads, finance/audit |
| [architecture/decisions/0003-indonesia-cloud-data-residency-and-dr.md](architecture/decisions/0003-indonesia-cloud-data-residency-and-dr.md) | Hosting: Indonesia cloud Multi-AZ vs. Singapore vs. on-prem | Security, compliance, DevOps |

---

## How to Use This in Your First Client Meeting

1. **Lead with ownership and regulatory safety** — Show *why* a PJP licensee needs traceable architecture, not a black-box agency build.
2. **Walk through [01-enterprise-capability-map.md](architecture/01-enterprise-capability-map.md)** — Confirm which business capabilities are **in scope for Day 1** vs. later phases.
3. **Show the C4 Context & Container diagrams** in [02-arc42-system-architecture.md](architecture/02-arc42-system-architecture.md) — Keep the conversation grounded in *what plugs into what* (Escrow Bank, QRIS Switch, Dukcapil, BI/PPATK).
4. **Run the [client-discovery-checklist.md](discovery/client-discovery-checklist.md)** — Collect the missing license, partner, and volume facts before quoting build phases.
5. **Present the ADRs as "decisions we'll lock together in Discovery"** — Every ADR is marked `proposed`, including an explicit Discovery checkpoint to re-evaluate an open-core ledger engine (ADR-0001 / ADR-0002) if throughput or timeline demands it.

---

## Traceability Convention

Every element across diagrams, docs, and ADRs uses a single stable URN scheme:

```text
ea:kyron:pjp:<kind>:<name>
```

Where `<kind>` is one of `person`, `system`, `container`, `external`, `capability`, `app`, `node`, or `decision`. Do not invent alternate names for the same component across artifacts.
