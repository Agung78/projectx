# Enterprise Capability Map & Layered Viewpoint

> **Framework:** ArchiMate 3.x  
> **Viewpoints:** Layered Viewpoint + Business Capability Map  
> **Scope:** Indonesia PJP E-Money Platform (`ea:kyron:pjp:system:emoney-platform`)  
> **Rendering Note:** Mermaid is used here as a lightweight, Git-native *approximation* of ArchiMate notation (with explicit subgraphs per layer and labelled relationship types). For maintaining the formal enterprise model with standard ArchiMate glyphs and colors, import/recreate this model in **Archi** (`.archimate`).

---

## 1. ArchiMate 3.x Layered Viewpoint (Mermaid Approximation)

```mermaid
flowchart TB
  subgraph MOTIVATION["Motivation Layer (Why)"]
    m_bi["Requirement: BI PJP Compliance & 1:1 Float"]
    m_own["Goal: Full Client IP Ownership & Zero Lock-In"]
    m_res["Goal: Indonesia Data Residency & High Availability"]
  end

  subgraph STRATEGY["Strategy / Capability Layer (What We Can Do)"]
    cap_onboard["Capability: Customer Onboarding & e-KYC"]
    cap_wallet["Capability: Wallet & Account Management"]
    cap_ledger["Capability: Immutable Ledger & Float Control"]
    cap_pay["Capability: Payments, Top-Up & QRIS"]
    cap_risk["Capability: Risk, AML/CFT & Reconciliation"]
    cap_reg["Capability: Regulatory & Audit Reporting"]
    cap_ops["Capability: Platform Ops & Ownership Transfer"]
  end

  subgraph BUSINESS["Business Layer (Processes & Services)"]
    bp_kyc[["Process: Verify Identity & Upgrade Wallet Tier"]]
    bp_txn[["Process: Execute Top-Up, P2P & QRIS Payment"]]
    bp_rec[["Process: Reconcile Float & Settle Merchants"]]
    bp_rep[["Process: File BI & PPATK Reports"]]
  end

  subgraph APPLICATION["Application Layer (Containers)"]
    app_mob["App: mobile-app"]
    app_bo["App: backoffice-portal"]
    app_gw["App: api-gateway"]
    app_kyc["App: identity-kyc"]
    app_wo["App: wallet-orchestrator"]
    app_led["App: core-ledger"]
    app_rail["App: rail-adapter-hub"]
    app_risk["App: risk-recon-engine"]
    app_reg["App: reg-reporting"]
  end

  subgraph TECHNOLOGY["Technology Layer (Infrastructure & Data)"]
    tech_db["Node: core-db (PostgreSQL Multi-AZ)"]
    tech_bus["Node: event-bus (Kafka / NATS JetStream)"]
    tech_cache["Node: cache-store (Redis)"]
    tech_obs["Node: observability (OTel / Prometheus / Audit Logs)"]
    tech_cloud["Node: Indonesia Cloud Region (Jakarta Multi-AZ)"]
  end

  %% Capabilities & Technology realize Motivation
  cap_ledger -.->|realizes| m_bi
  cap_risk -.->|realizes| m_bi
  cap_reg -.->|realizes| m_bi
  cap_ops -.->|realizes| m_own
  tech_cloud -.->|realizes| m_res

  %% Capabilities realized by Business Processes
  bp_kyc -->|realizes| cap_onboard
  bp_txn -->|realizes| cap_wallet
  bp_txn -->|realizes| cap_pay
  bp_rec -->|realizes| cap_ledger
  bp_rec -->|realizes| cap_risk
  bp_rep -->|realizes| cap_reg

  %% Applications serve Business Processes
  app_mob -->|serves| bp_kyc
  app_mob -->|serves| bp_txn
  app_bo -->|serves| bp_rec
  app_bo -->|serves| bp_rep
  app_gw -->|serves| bp_txn
  app_kyc -->|serves| bp_kyc
  app_wo -->|serves| bp_txn
  app_led -->|serves| bp_rec
  app_rail -->|serves| bp_txn
  app_risk -->|serves| bp_rec
  app_reg -->|serves| bp_rep

  %% Technology serves Applications
  tech_db -->|serves| app_led
  tech_db -->|serves| app_wo
  tech_bus -->|serves| app_risk
  tech_bus -->|serves| app_reg
  tech_cache -->|serves| app_gw
  tech_cache -->|serves| app_wo
  tech_obs -->|serves| app_bo
  tech_obs -->|serves| bp_rec
  tech_cloud -->|hosts| tech_db
  tech_cloud -->|hosts| tech_bus
  tech_cloud -->|hosts| tech_cache
```

---

## 2. Capability → Application → Technology Traceability Matrix

Every cross-layer link maps business capabilities to the exact `ea:kyron:pjp:*` elements used in the C4 model and arc42 document.

| Capability ID | Business Capability | Target Phase | Realized By (Application Containers) | Hosted / Supported By (Technology) |
|---|---|---|---|---|
| `ea:kyron:pjp:capability:onboarding-kyc` | Customer Onboarding & e-KYC | Phase 1 | `ea:kyron:pjp:container:mobile-app`<br>`ea:kyron:pjp:container:identity-kyc`<br>`ea:kyron:pjp:external:ekyc-provider` | `ea:kyron:pjp:container:core-db`<br>`ea:kyron:pjp:container:observability` |
| `ea:kyron:pjp:capability:wallet-mgmt` | Wallet & Account Management | Phase 1 | `ea:kyron:pjp:container:mobile-app`<br>`ea:kyron:pjp:container:api-gateway`<br>`ea:kyron:pjp:container:wallet-orchestrator` | `ea:kyron:pjp:container:core-db`<br>`ea:kyron:pjp:container:cache-store` |
| `ea:kyron:pjp:capability:ledger-float` | Immutable Ledger & 1:1 Float Control | Phase 1 | `ea:kyron:pjp:container:core-ledger`<br>`ea:kyron:pjp:container:backoffice-portal` | `ea:kyron:pjp:container:core-db`<br>`ea:kyron:pjp:container:event-bus` |
| `ea:kyron:pjp:capability:payments-rails` | Payments, Top-Up, P2P & QRIS | Phase 1 (VA/P2P)<br>Phase 2 (QRIS/SNAP) | `ea:kyron:pjp:container:wallet-orchestrator`<br>`ea:kyron:pjp:container:rail-adapter-hub`<br>`ea:kyron:pjp:external:escrow-bank`<br>`ea:kyron:pjp:external:qris-switch` | `ea:kyron:pjp:container:cache-store`<br>`ea:kyron:pjp:container:event-bus` |
| `ea:kyron:pjp:capability:risk-recon` | Risk, AML/CFT & Automated Reconciliation | Phase 1 (Basic)<br>Phase 2 (Auto) | `ea:kyron:pjp:container:risk-recon-engine`<br>`ea:kyron:pjp:container:backoffice-portal`<br>`ea:kyron:pjp:external:aml-screening` | `ea:kyron:pjp:container:core-db`<br>`ea:kyron:pjp:container:event-bus` |
| `ea:kyron:pjp:capability:reg-reporting` | Regulatory & Audit Reporting (BI / PPATK) | Phase 2 | `ea:kyron:pjp:container:reg-reporting`<br>`ea:kyron:pjp:container:backoffice-portal`<br>`ea:kyron:pjp:external:regulators` | `ea:kyron:pjp:container:core-db`<br>`ea:kyron:pjp:container:observability` |
| `ea:kyron:pjp:capability:ops-transfer` | Platform Ops, Observability & Ownership Transfer | Phase 1–3 | `ea:kyron:pjp:container:observability`<br>`ea:kyron:pjp:container:backoffice-portal` | Indonesia Cloud Region (Multi-AZ + DR)<br>IaC + Runbooks + ADRs |

---

## 3. Reading This Map with the Client

- **No black boxes:** Every regulatory requirement (1:1 float, e-KYC, AML, reporting) maps directly to a dedicated, auditable software container.
- **Modular phasing:** Phase 1 proves the core wallet + ledger + escrow top-up + P2P without blocking on QRIS/ASPI certification timelines.
- **Clean boundaries for handover:** Each application container corresponds to a clear service responsibility, making it practical for an in-house team to inherit one domain at a time.
