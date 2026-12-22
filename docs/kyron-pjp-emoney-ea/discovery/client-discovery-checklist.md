# Client Discovery Checklist & Engagement Offer

> **Framework Alignment:** TOGAF ADM Phase A/B (Architecture Vision & Business Architecture) + Kyron Engineering's 3-Step Discovery Process.  
> **Use:** Run this in the initial client scoping calls and formal Discovery kick-off before locking build estimates.

---

## 1. Kyron's 3-Step Discovery Offer (2–4 Weeks)

Before committing to a multi-month build, Kyron delivers a fixed-scope **Discovery & EA Blueprint** that the client owns outright — whether they continue with Kyron or not.

| Step | Duration | Activities | Client-Owned Output |
|---|---|---|---|
| **01. Understand** | Week 1 | Review BI PJP Category 1 license letter & PSP classification, map product goals, audit KBMI 4 escrow/rail partner contracts, identify BI & UU PDP compliance gaps. | Current-state & stakeholder map, partner readiness matrix |
| **02. Prioritise** | Week 2 | Rank security, compliance, and delivery risks; separate Day-1 MVP capabilities from Phase 2+; run build-vs-buy ADR checkpoints (e.g., ledger & e-KYC). | Prioritized scope backlog, risk register, signed-off ADRs |
| **03. Delivery Plan** | Week 3–4 | Finalize target C4 & deployment architecture, estimate phase timelines/cloud costs/team size, define SLA & ownership-transfer checklist. | Costed phased roadmap, arc42 baseline, contract-ready transfer checklist |

---

## 2. Client Discovery Questionnaire

> **Status Key:** `[ ]` Open question to ask client · Mark answers directly during Discovery and update `architecture/02-arc42-system-architecture.md` (§2, §10, §11).

### A. License & Regulatory Scope
- [ ] Which **PJP Category 1 sub-activities** are authorized in the Bank Indonesia license letter (*Penatausahaan Sumber Dana* / e-money issuance only, or bundled with *Payment Initiation / QRIS Acquiring* and *Remittance*), and what is your **PSP tier** (*PSPU / PSPK / PSPS*)?
- [ ] Are there any **BI license conditions, pilot caps, go-live deadlines, pre-launch IT Security Assessment / CISS pen-test gates**, or third-party IT cooperation reporting requirements (*pelaporan/persetujuan kerjasama TI* + BI right-to-audit clauses)?
- [ ] Is the Day-1 e-money product **server-based** only, or does it also involve chip/card-based instruments?
- [ ] **Open-loop vs. closed-loop** scope: where can users spend the balance on Day 1?
- [ ] Which wallet tiers are required (**Unregistered** vs. **Registered** / KYC-verified), and what balance/monthly top-up caps apply under current BI rules?
- [ ] Does the client already have **ISO/IEC 27001** certification, **UU No. 27 of 2022 (UU PDP)** readiness (DPO appointment, explicit e-KYC consent, PII retention, 3×24h breach notification), a dedicated **Compliance/MLRO Officer**, or a third-party IT audit firm engaged?

### B. Product & Market Scope
- [ ] Who is the **primary Day-1 user segment** (retail consumers, closed community/employees, SMEs/merchants, corporate disbursements)?
- [ ] Which **Day-1 capabilities** are mandatory for launch?
  - [ ] Top-up (Virtual Account, bank transfer, retail agent/OTC)
  - [ ] P2P wallet-to-wallet transfer
  - [ ] Merchant payment (QRIS — MPM and/or CPM)
  - [ ] Bill payment / PPOB (utilities, telco, etc.)
  - [ ] Cash-out / bank withdrawal (BI-FAST / transfer)
  - [ ] Merchant acquiring & settlement dashboard
  - [ ] Open API / SNAP BI partner integration
- [ ] What are the **expected Day-1 and 12-month targets** for registered users, active wallets, peak TPS (transactions per second), and monthly GTV (gross transaction value)?
- [ ] Are iOS and Android apps both required at launch, or is Android-first / web-portal-first acceptable for Phase 1?

### C. Banking & Local Rail Partners
- [ ] Has a **KBMI 4 Sponsor / Escrow Bank** been contracted for the 1:1 Dana Float (≥30% KBMI 4 giro / ≤70% BI or SBN liquid instruments, or 100% KBMI 4 giro at launch), Virtual Accounts, and BI-FAST settlement?
- [ ] Which **QRIS / ASPI switching partner(s)** are contracted or in negotiation (if QRIS is in scope)?
- [ ] Which **e-KYC & Dukcapil verification vendor** (liveness, OCR, NIK check) is selected or preferred?
- [ ] Which **AML / CFT, Sanctions & PEP screening service** will be used?
- [ ] Are **SNAP BI** credentials, sandbox access, and bilateral partner specs already available?
- [ ] Which **SMS / OTP / email / push notification** providers are approved?

### D. Operations, Security & Ownership Transfer
- [ ] Does the client currently have any **in-house engineers, DevOps/SRE, finance ops, or customer support staff**?
- [ ] What is the **desired ownership-transfer horizon** (e.g., Kyron manages operations for 6 / 12 / 24 months, then transitions to in-house)?
- [ ] What **uptime SLA** and **support hours** are required at launch (e.g., 99.9% business-critical, 24×7 P1 on-call)?
- [ ] Is there an approved **cloud provider preference** (AWS Jakarta `ap-southeast-3`, GCP Jakarta `asia-southeast2`, or other Indonesia-region cloud)?
- [ ] What is the **target launch date** and **rough build + run budget envelope** for Phase 1?

---

## 3. Phased Delivery & Ownership Transfer Roadmap

| Phase | Indicative Scope | Key Exit Gate |
|---|---|---|
| **Phase 0: Discovery** | License/partner review, ArchiMate map, C4/arc42 baseline, ADR sign-off, costed plan | Client signs off scope, ADRs, and Phase 1 plan |
| **Phase 1: Core Wallet MVP** | `mobile-app`, `api-gateway`, `identity-kyc`, `wallet-orchestrator`, `core-ledger`, Escrow VA top-up, P2P, `backoffice-portal`, observability baseline | End-to-end 1:1 float reconciliation proven in staging + internal pen-test clean |
| **Phase 2: Regulated Rails & Ops** | `rail-adapter-hub` (QRIS/ASPI, BI-FAST, SNAP), `risk-recon-engine`, `reg-reporting` (BI/PPATK), automated daily recon & settlement | Sandbox + certification sign-off with Escrow Bank / QRIS Switch; BI readiness review passed |
| **Phase 3: Scale & Handover** | Load testing, Multi-AZ failover/DR drill, external security audit / ISO 27001 evidence, operational runbooks, progressive staff training | Transfer checklist 100% signed off; client team executes a mock P1 recovery & release solo |

---

## 4. Kyron's 8 Proof Metrics — Mapped to PJP Operations

Every status report tracks these eight plain-language numbers from day one:

| # | Metric | What It Proves for a PJP E-Money Client |
|---|---|---|
| 01 | **Lead time** | How fast an approved compliance or product change reaches production |
| 02 | **Release frequency** | How steadily and safely the platform ships improvements |
| 03 | **Change failure rate** | How often a deployment triggers an incident or rollback |
| 04 | **Recovery time (MTTR)** | How fast payment service is restored after an outage or rail failure |
| 05 | **Rework rate** | How much engineering effort is lost to defects or unclear requirements |
| 06 | **Uptime** | Availability of core wallet, top-up, and payment flows |
| 07 | **Response time** | How quickly P1/P2 operational and compliance support requests are answered |
| 08 | **Transfer readiness** | % completion of architecture docs, runbooks, access maps, and handover checklist |
