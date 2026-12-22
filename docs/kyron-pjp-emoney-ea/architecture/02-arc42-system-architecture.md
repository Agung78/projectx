# Indonesia PJP E-Money Platform — System Architecture (arc42)

> **Framework:** arc42  
> **Detail Level:** `ESSENTIAL` (pre-Discovery baseline — unknowns are explicitly marked *To be confirmed in Discovery*)  
> **System ID:** `ea:kyron:pjp:system:emoney-platform`  
> **Related Model:** [workspace.dsl](diagrams/workspace.dsl) · [01-enterprise-capability-map.md](01-enterprise-capability-map.md) · [decisions/README.md](decisions/README.md)

---

## 1. Introduction and Goals

### 1.1 Business Purpose
Build, operate, and progressively transfer a greenfield **Bank Indonesia PJP Category 1 E-Money Platform** for a licensed client with **no existing apps or core infrastructure**. The platform provides wallet issuance, e-KYC onboarding, escrow-backed top-ups, P2P transfers, QRIS/merchant payments, automated reconciliation, and regulatory reporting — with full client IP ownership and zero vendor lock-in.

### 1.2 Top Quality Goals (Measurable)

| Priority | Quality Attribute | Goal Statement (Summary) |
|---|---|---|
| 1 | **Financial Integrity** | Zero ledger imbalance: sum of debits equals sum of credits across every committed journal entry; daily float-to-escrow reconciliation variance is `Rp 0` (or flagged immediately). |
| 2 | **Security & Compliance** | 100% of production PII and card/account data stays within Indonesia; every privileged action and money movement emits an immutable audit log. |
| 3 | **Reliability & Availability** | Core wallet/payment API availability `≥ 99.9%` monthly; planned Recovery Time Objective (RTO) `< 1 hour` and Recovery Point Objective (RPO) `< 5 minutes` (no committed ledger loss). |
| 4 | **Performance** | `p95 < 500 ms` for internal wallet balance/P2P calls under target peak load (*To be confirmed in Discovery*); external rail timeouts handled idempotently. |
| 5 | **Transferability (Kyron Promise)** | A qualified engineer outside Kyron can stand up a local/staging environment, trace a transaction end-to-end, and execute a documented runbook recovery within 1 day using repository docs alone. |

### 1.3 Stakeholders

| Stakeholder | Interest / Concern |
|---|---|
| Client Executives & License Holder | Go-to-market speed, license compliance, cost predictability, full IP ownership |
| Compliance / MLRO & Legal | BI PJP rules, PPATK AML/CFT reporting, Dukcapil KYC accuracy, audit trails |
| Finance & Treasury Operations | 1:1 float reconciliation with escrow bank, settlement accuracy, dispute resolution |
| End-User Consumers & Merchants | Fast, reliable, simple app experience; instant payment confirmation |
| Kyron Engineering / Future In-House Ops | Maintainability, observability, safe deployments, clean handover |

---

## 2. Architecture Constraints

| Category | Constraint | Source / Rationale |
|---|---|---|
| **Regulatory** | Bank Indonesia PJP framework (*PBI 23/6/PBI/2021* & derivative PADG rules) | Governs **PJP Category 1** (*Penatausahaan Sumber Dana* — e-money issuance), PSP classification (*PSPU / PSPK / PSPS*), operational accountability, third-party IT cooperation reporting, and BI right-to-audit clauses. |
| **Data Residency & Privacy** | Production data & backups hosted inside Indonesia + Personal Data Protection | *PP 71/2019* (Indonesia primary & backup localization) and **Law No. 27 of 2022 on Personal Data Protection (*UU PDP*)** — explicit consent for KTP/biometrics, purpose limitation, encryption, and 3×24h breach notification. |
| **Float / Escrow** | 1:1 backing of outstanding e-money Dana Float (user + unsettled merchant balances) | Core BI e-money rule (*PBI 20/6/PBI/2018* & *PBI 23/6/PBI/2021*); placed in segregated **KBMI 4 bank giro (≥30%, typically 100% at launch)** and approved BI/government liquid securities (≤70%), reconciled daily. |
| **Interoperability** | **SNAP BI** standard for open APIs; **QRIS / ASPI** specs for QR payments; **BI-FAST** for instant bank transfers | Mandatory national payment rail standards (exact scope *To be confirmed in Discovery*). |
| **AML / CFT** | Customer Due Diligence (e-KYC/Dukcapil), transaction monitoring, sanctions/PEP screening, PPATK reporting | Prevents money laundering & terrorist financing; required for registered wallets and suspicious-activity escalation. |
| **Security Baseline** | Alignment with **ISO/IEC 27001** controls, TLS 1.3, encryption at rest, RBAC, MFA, immutable audit logs | Baseline expectation for BI IT audits and partner bank due diligence. |
| **Commercial / Delivery** | No proprietary black-box core; standard proven technology; full code/IaC/doc handover | Kyron Engineering principle (*"We build. We teach. You own."*). |

---

## 3. Context and Scope

### 3.1 C4 System Context Diagram

> **Framework:** C4 Model — Level 1 (System Context)

```mermaid
C4Context
    title System Context — Indonesia PJP E-Money Platform

    Person(consumer, "Retail Consumer", "Holds e-money wallet, tops up, pays QRIS & transfers P2P")
    Person(merchant, "Merchant / Partner", "Accepts QRIS payments, views settlements & integrates via SNAP")
    Person(ops, "Ops, Finance & Compliance", "Monitors transactions, reconciles float, handles KYC/AML & reporting")

    System(emoney, "PJP E-Money Platform", "Core ledger, wallet orchestration, e-KYC, rail adapters, risk/recon & reporting")

    System_Ext(escrow, "Sponsor / Escrow Bank", "Holds 1:1 float account; provides VA top-up & BI-FAST transfers")
    System_Ext(qris, "QRIS / ASPI Switch", "National QR payment switching, clearing & settlement")
    System_Ext(ekyc, "e-KYC & Dukcapil Provider", "OCR, liveness & NIK identity verification")
    System_Ext(aml, "AML / Sanctions Screening", "PEP, sanctions & watchlist screening service")
    System_Ext(reg, "BI & PPATK Gateways", "Regulatory reporting portals/APIs for compliance submissions")
    System_Ext(notif, "Notification Providers", "SMS, OTP, email & mobile push delivery")

    Rel(consumer, emoney, "Manages wallet & pays using", "HTTPS / Mobile App")
    Rel(merchant, emoney, "Accepts payments & integrates via", "HTTPS / SNAP BI")
    Rel(ops, emoney, "Operates, reconciles & audits using", "HTTPS / Web Portal")

    Rel(emoney, escrow, "Receives VA callbacks, reconciles float & sends BI-FAST via", "SNAP BI / HTTPS / SFTP")
    Rel(emoney, qris, "Routes QRIS payments & settlement files via", "ISO 8583 / REST HTTPS")
    Rel(emoney, ekyc, "Verifies consumer identity via", "REST / HTTPS")
    Rel(emoney, aml, "Screens users & transactions via", "REST / HTTPS")
    Rel(emoney, reg, "Submits periodic & SAR reports to", "HTTPS / Secure Portal")
    Rel(emoney, notif, "Sends OTPs & transaction alerts via", "REST / HTTPS")
```

### 3.2 External Interfaces Summary

| External System (URN ID) | Direction | Purpose | Protocol (*Baseline*) |
|---|---|---|---|
| `ea:kyron:pjp:external:escrow-bank` | Bidirectional | Float balance statements, VA top-up webhooks, BI-FAST disbursements | SNAP BI / HTTPS / SFTP |
| `ea:kyron:pjp:external:qris-switch` | Bidirectional | QRIS generation, payment authorization, clearing/settlement files | REST HTTPS / ISO 8583 |
| `ea:kyron:pjp:external:ekyc-provider` | Outbound | KTP OCR, biometric liveness, Dukcapil NIK verification | REST HTTPS |
| `ea:kyron:pjp:external:aml-screening` | Outbound | Onboarding & periodic PEP/sanctions checks | REST HTTPS |
| `ea:kyron:pjp:external:regulators` | Outbound | Bank Indonesia periodic reports & PPATK suspicious-activity filings | Secure Portal / HTTPS |
| `ea:kyron:pjp:external:notifications` | Outbound | OTP delivery, push notifications, email/SMS receipts | REST HTTPS |

---

## 4. Solution Strategy

We adopt **Approach A — Modular Custom Core + Local Regulated Rail Adapters** (see [ADR-0001](decisions/0001-modular-custom-core-with-rail-adapters.md)):

1. **Own the core, isolate the rails:** The ledger, wallet orchestration, and reconciliation rules are client-owned clean code. External banks, switches, and e-KYC vendors sit behind replaceable adapters in `rail-adapter-hub` and `identity-kyc`.
2. **Immutable double-entry ledger:** Balances are never overwritten in place. Every financial movement is recorded as a balanced, append-only journal entry with an idempotency key (see [ADR-0002](decisions/0002-immutable-double-entry-ledger-on-postgresql.md)).
3. **Transactional outbox + event bus:** Ledger commits and domain events stay consistent; risk screening, notifications, reconciliation, and reporting consume asynchronously without slowing payment paths.
4. **Indonesia-first cloud deployment:** Deploy on a Jakarta cloud region with Multi-AZ redundancy, strict network segmentation, and infrastructure-as-code (see [ADR-0003](decisions/0003-indonesia-cloud-data-residency-and-dr.md)).
5. **Simple, proven stack:** Standard technologies (e.g., PostgreSQL, Redis, Kafka/NATS, Kong/Envoy, OpenTelemetry, Flutter/React Native, Web SPA) so any qualified engineer can operate and inherit the platform.

---

## 5. Building Block View

### 5.1 C4 Container Diagram

> **Framework:** C4 Model — Level 2 (Containers)  
> *Note: In C4, "container" means a separately deployable/runnable application or data store, not specifically a Docker container.*

```mermaid
C4Container
    title Container Diagram — PJP E-Money Platform (ea:kyron:pjp:system:emoney-platform)

    Person(consumer, "Retail Consumer", "End-user")
    Person(merchant, "Merchant / Partner", "Business partner")
    Person(ops, "Ops, Finance & Compliance", "Internal staff")

    System_Boundary(pjp, "PJP E-Money Platform") {
        Container(mob, "Mobile App", "Flutter / React Native", "Consumer & merchant mobile wallet UX")
        Container(bo, "Backoffice Portal", "Web SPA (React / TypeScript)", "KYC review, recon, disputes & compliance UI")
        Container(gw, "API Gateway & SNAP Edge", "Kong / Envoy", "TLS, rate limiting, OAuth2/SNAP signing, routing")

        Container(kyc, "Identity & e-KYC Service", "Backend Service", "Auth, wallet tiers, OTP, e-KYC orchestration")
        Container(wo, "Wallet & Payment Orchestrator", "Backend Service", "Top-up, P2P, QRIS & idempotent sagas")
        Container(led, "Core Ledger Service", "Backend Service", "Append-only double-entry journal & balance API")
        Container(rail, "Rail Adapter Hub", "Backend Service", "Adapters for VA, BI-FAST, QRIS/ASPI & SNAP")
        Container(risk, "Risk, AML & Recon Engine", "Backend Worker/Service", "Velocity rules, AML checks & daily float recon")
        Container(reg, "Regulatory Reporting Service", "Backend Worker/Service", "BI & PPATK report generation & audit exports")

        ContainerDb(db, "Core Database", "PostgreSQL Multi-AZ", "Isolated ledger & application schemas")
        ContainerQueue(bus, "Event Bus", "Kafka / NATS JetStream", "Durable async domain & payment events")
        ContainerDb(cache, "Cache & Idempotency Store", "Redis", "Idempotency keys, rate limits & sessions")
        Container(obs, "Observability & Audit Stack", "OTel / Prometheus / Grafana", "Metrics, traces, alerts & immutable audit logs")
    }

    System_Ext(escrow, "Sponsor / Escrow Bank", "Float, VA, BI-FAST")
    System_Ext(qris, "QRIS / ASPI Switch", "QR switching")
    System_Ext(ekyc, "e-KYC & Dukcapil Provider", "Identity check")
    System_Ext(aml, "AML / Sanctions Screening", "PEP / watchlists")
    System_Ext(reg_ext, "BI & PPATK Gateways", "Regulatory filings")
    System_Ext(notif, "Notification Providers", "OTP / push / SMS")

    Rel(consumer, mob, "Uses", "HTTPS")
    Rel(merchant, mob, "Uses", "HTTPS")
    Rel(merchant, gw, "Calls SNAP APIs", "HTTPS / HMAC-RSA")
    Rel(mob, gw, "Calls APIs", "JSON / HTTPS")
    Rel(ops, bo, "Operates via", "HTTPS / SSO+MFA")
    Rel(bo, gw, "Calls admin APIs", "JSON / HTTPS")

    Rel(gw, kyc, "Routes auth/KYC", "HTTP/gRPC")
    Rel(gw, wo, "Routes wallet/payments", "HTTP/gRPC")
    Rel(gw, rail, "Routes bank/QRIS webhooks", "HTTP/gRPC")
    Rel(gw, cache, "Checks rate limits", "Redis protocol")

    Rel(kyc, ekyc, "Verifies NIK & liveness", "REST/HTTPS")
    Rel(kyc, notif, "Sends OTPs", "REST/HTTPS")
    Rel(kyc, db, "Stores identity metadata", "SQL/TLS")

    Rel(wo, led, "Posts balanced entries", "gRPC/HTTP")
    Rel(wo, rail, "Dispatches rail calls", "gRPC/HTTP")
    Rel(wo, cache, "Stores idempotency keys", "Redis protocol")
    Rel(wo, db, "Stores payment state", "SQL/TLS")
    Rel(wo, bus, "Publishes tx events", "TCP/TLS")

    Rel(led, db, "Appends journal entries", "SQL/TLS")
    Rel(led, bus, "Publishes ledger events", "TCP/TLS")

    Rel(rail, escrow, "VA / BI-FAST / statements", "SNAP BI/HTTPS")
    Rel(rail, qris, "QRIS auth & settlement", "REST/ISO 8583")

    Rel(bus, risk, "Consumes tx events", "TCP/TLS")
    Rel(bus, reg, "Consumes ledger/tx events", "TCP/TLS")
    Rel(risk, aml, "Screens users/tx", "REST/HTTPS")
    Rel(risk, db, "Writes alerts & recon", "SQL/TLS")
    Rel(reg, reg_ext, "Exports/submits filings", "HTTPS")
    Rel(reg, db, "Reads reporting views", "SQL/TLS")

    Rel(obs, gw, "Collects telemetry", "OTLP")
    Rel(obs, wo, "Collects telemetry", "OTLP")
    Rel(obs, led, "Collects telemetry", "OTLP")
```

### 5.2 Container Responsibility Table (Traceable IDs)

| URN ID | Container Name | Core Responsibility |
|---|---|---|
| `ea:kyron:pjp:container:mobile-app` | Mobile App | Consumer & merchant onboarding, wallet balance, top-up, P2P, QRIS scan/display, receipts. |
| `ea:kyron:pjp:container:backoffice-portal` | Backoffice Portal | Maker-checker ops UI for KYC review, float reconciliation, disputes, AML alerts, report export. |
| `ea:kyron:pjp:container:api-gateway` | API Gateway & SNAP Edge | TLS termination, WAF integration, OAuth2/JWT, SNAP BI signature validation, rate limiting. |
| `ea:kyron:pjp:container:identity-kyc` | Identity & e-KYC Service | Authentication, PIN/device binding, OTP, wallet tier upgrades, Dukcapil vendor adapter. |
| `ea:kyron:pjp:container:wallet-orchestrator` | Wallet & Payment Orchestrator | Payment state machines, idempotency enforcement, balance limit checks, saga coordination. |
| `ea:kyron:pjp:container:core-ledger` | Core Ledger Service | Double-entry chart of accounts, append-only postings, optimistic/serializable balance guards. |
| `ea:kyron:pjp:container:rail-adapter-hub` | Rail Adapter Hub | Protocol translation, retries, and webhook normalization for Escrow Bank, QRIS, BI-FAST, SNAP. |
| `ea:kyron:pjp:container:risk-recon-engine` | Risk, AML & Recon Engine | Velocity/fraud rules, AML screening orchestration, 3-way reconciliation (Ledger ↔ Switch ↔ Bank). |
| `ea:kyron:pjp:container:reg-reporting` | Regulatory Reporting Service | Scheduled Bank Indonesia reports, PPATK suspicious-activity exports, audit snapshot generation. |
| `ea:kyron:pjp:container:core-db` | Core Database | PostgreSQL Multi-AZ with isolated databases/schemas for Ledger, Wallet/Identity, and Ops/Recon. |
| `ea:kyron:pjp:container:event-bus` | Event Bus | Durable pub/sub for payment events, reconciliation triggers, alerts, and reporting pipelines. |
| `ea:kyron:pjp:container:cache-store` | Cache & Idempotency Store | Short-lived session tokens, rate-limit counters, and distributed idempotency locks. |
| `ea:kyron:pjp:container:observability` | Observability & Audit Stack | OpenTelemetry traces, Prometheus metrics, Grafana dashboards, PagerDuty/Slack alerts, immutable audit logs. |

---

## 6. Runtime View

### 6.1 Idempotent Top-Up via Escrow Bank Virtual Account (VA)

```mermaid
sequenceDiagram
    autonumber
    actor User as Retail Consumer
    participant Bank as Escrow Bank (VA)
    participant GW as api-gateway
    participant Rail as rail-adapter-hub
    participant WO as wallet-orchestrator
    participant Redis as cache-store
    participant Led as core-ledger
    participant DB as core-db (PG + Outbox)
    participant Bus as event-bus
    participant Risk as risk-recon-engine

    User->>Bank: Transfers Rp 100,000 to assigned VA
    Bank->>GW: POST VA Payment Callback (signed + bankRef)
    GW->>Rail: Validate signature & forward
    Rail->>WO: Normalize TopUpConfirmed(bankRef, walletId, amount)
    WO->>Redis: Acquire short-lived mutex (key = bankRef)
    alt Concurrent duplicate in flight
        Redis-->>WO: Lock held / already seen
        WO-->>Bank: 200 OK (idempotent ack)
    else Proceeds to durable ledger guard
        WO->>Led: PostJournal(idempotencyKey = bankRef, DR EscrowFloat, CR UserWallet, Rp 100,000)
        Led->>DB: BEGIN TX -> UNIQUE(idempotency_key) check + append journal + INSERT outbox(WalletCredited) -> COMMIT
        alt Duplicate key in PostgreSQL (even after Redis eviction)
            DB-->>Led: Existing journalId returned
            Led-->>WO: JournalAlreadyExists(journalId)
            WO-->>Bank: 200 OK (idempotent ack)
        else First-time commit
            DB-->>Led: Committed(journalId)
            Led-->>WO: JournalCommitted(journalId)
            WO-->>Bank: 200 OK
            DB-->>Bus: Outbox relay publishes WalletCredited(journalId, bankRef)
            Bus-->>Risk: Consume WalletCredited (match vs. float bank feed & update rules)
        end
    end
```

### 6.2 QRIS Merchant Payment & Async Reconciliation

```mermaid
sequenceDiagram
    autonumber
    actor User as Retail Consumer
    participant App as mobile-app
    participant GW as api-gateway
    participant WO as wallet-orchestrator
    participant Led as core-ledger
    participant Rail as rail-adapter-hub
    participant Switch as QRIS / ASPI Switch
    participant Bus as event-bus
    participant Recon as risk-recon-engine

    User->>App: Scans QRIS & enters PIN
    App->>GW: POST /payments/qris (Idempotency-Key)
    GW->>WO: Route request
    WO->>Led: Hold / Post Pending (DR UserWallet, CR ClearingPending)
    Led-->>WO: HoldCommitted
    WO->>Rail: Authorize QRIS Payment
    Rail->>Switch: Send payment request
    alt Approved
        Switch-->>Rail: Approved (RRN)
        Rail-->>WO: PaymentApproved(RRN)
        WO->>Led: Finalize (DR ClearingPending, CR QrisSettlementPayable)
        WO->>Bus: Publish QrisPaymentSettled(RRN)
        WO-->>App: Payment Success + Receipt
    else Declined / Timeout
        Switch-->>Rail: Declined / Timeout
        Rail-->>WO: PaymentFailed / Unknown
        WO->>Led: Reverse Hold (only on confirmed decline; timeout enters pending-recon)
        WO-->>App: Failed / Pending Verification
    end
    Bus-->>Recon: Match daily ledger entries vs. QRIS Switch & Escrow Bank files
```

---

## 7. Deployment View

Hosted in an **Indonesia cloud region** (e.g., AWS Jakarta `ap-southeast-3` or GCP Jakarta `asia-southeast2`, see [ADR-0003](decisions/0003-indonesia-cloud-data-residency-and-dr.md)) with **three isolated environments**: `dev`, `staging/sandbox`, and `production`.

| Network Zone | Components | Security Controls |
|---|---|---|
| **Public / DMZ** | WAF, Load Balancer, `api-gateway` | TLS 1.3, DDoS protection, rate limiting, mTLS/HMAC for SNAP & bank webhooks |
| **Private Application Subnet** | `identity-kyc`, `wallet-orchestrator`, `rail-adapter-hub`, `risk-recon-engine`, `reg-reporting` | No public IPs; outbound traffic via NAT Gateway with allow-listed partner IPs |
| **Isolated Financial Core Subnet** | `core-ledger`, `core-db` (Multi-AZ primary + standby), `event-bus`, `cache-store` | Strictly accessible only from authorized internal services; row/role isolation; encrypted volumes |
| **Management & Security Plane** | KMS/HSM (key management), Bastion/SSO, `observability` (append-only audit log bucket) | MFA + SSO + JIT access; zero shared admin accounts; WORM retention for audit logs |

- **Backup & DR:** Automated point-in-time recovery (PITR) for `core-db`, encrypted cross-AZ backups inside Indonesia, and scheduled quarterly restore drills.
- **Infrastructure as Code:** Entire stack defined in version-controlled IaC (e.g., Terraform) so environments are reproducible and transferable.

---

## 8. Crosscutting Concepts

- **Double-Entry & Idempotency:** Every balance change produces at least two balanced journal lines (`DR = CR`). All mutating APIs and webhooks require an idempotency key checked before ledger mutation.
- **Security from Day One:** Zero hardcoded secrets (managed via KMS/Secrets Manager), field-level encryption/tokenization for sensitive PII (NIK, phone, bank account), strict maker-checker approval in `backoffice-portal`.
- **Immutable Audit Trail:** Every login, PIN change, KYC decision, limit override, manual recon adjustment, and ledger posting logs `actor`, `timestamp`, `source`, `before/after`, and `correlationId` to append-only storage.
- **Observability & Kyron's 8 Metrics:** Distributed tracing (`correlationId` across app → orchestrator → ledger → rail adapter), structured JSON logs (with PII masked), automated reconciliation mismatch alerts, and dashboarding for DORA + uptime + transfer readiness.
- **Transfer-Ready Documentation:** Architecture docs, ADRs, API OpenAPI/SNAP specs, and operational runbooks live directly in the client's Git repository and are updated in the same PR as code changes.

---

## 9. Architecture Decisions

Significant architectural decisions and their trade-offs are recorded in **MADR format** rather than duplicated here:

- **Index:** [architecture/decisions/README.md](decisions/README.md)
- [ADR-0001: Modular Custom Core with Local Rail Adapters](decisions/0001-modular-custom-core-with-rail-adapters.md) (`proposed`)
- [ADR-0002: Immutable Double-Entry Ledger on PostgreSQL](decisions/0002-immutable-double-entry-ledger-on-postgresql.md) (`proposed`)
- [ADR-0003: Indonesia Cloud Region for Data Residency and DR](decisions/0003-indonesia-cloud-data-residency-and-dr.md) (`proposed`)

---

## 10. Quality Requirements (Measurable Scenarios)

| ID | Attribute | Scenario (`Stimulus → Condition → Response → Measure`) |
|---|---|---|
| QA-1 | **Ledger Integrity** | A duplicate VA webhook arrives concurrently with the original → under production load → system processes exactly one journal entry and returns idempotent `200 OK` → `0` duplicate credits. |
| QA-2 | **Float Accuracy** | Daily automated recon runs at T+1 against segregated KBMI 4 Dana Float statement(s) → normal or mismatch day → system compares `SUM(user_wallets + merchant_payable + clearing_pending + unswept_fees)` vs. Escrow Bank balance → variance `Rp 0` or P1 alert triggered within `5 minutes`. |
| QA-3 | **Payment Latency** | Consumer submits an internal P2P transfer → at peak target TPS (*TBD in Discovery*) → orchestrator validates limits, posts ledger entry, and responds → `p95 < 500 ms`, `p99 < 1000 ms`. |
| QA-4 | **Disaster Recovery** | Primary Availability Zone hosting `core-db` fails → during peak hours → standby promotes automatically and services reconnect → `RTO < 60 min` (target `< 15 min`), `RPO < 5 min` (`0` lost committed entries). |
| QA-5 | **Auditability** | Bank Indonesia auditor requests full history of a disputed transaction → within audit session → ops searches `correlationId` in `backoffice-portal` / audit logs → complete trace returned in `< 2 minutes`. |
| QA-6 | **Transferability** | New client engineer follows repository runbook → during Phase 3 handover → deploys a safe change and runs a rollback/recovery drill without Kyron driving → completed within `1 working day`. |

---

## 11. Risks and Technical Debt

| Risk / Unknown | Status | Impact | Mitigation |
|---|---|---|---|
| Authorized **PJP Category 1 sub-activities**, PSP tier (*PSPU/PSPK*), & BI pre-launch IT audit conditions not yet confirmed | *To be confirmed in Discovery* | High | Hold Phase 1 scope lock until BI license letter & CISS audit gates are reviewed in Discovery Week 1. |
| **Escrow Bank & QRIS Switch** certification lead times | *To be confirmed in Discovery* | High | Decouple rails via `rail-adapter-hub` and use mock/sandbox adapters so core build runs in parallel. |
| Peak TPS may exceed single-node PostgreSQL ledger throughput at hyper-scale | Design assumption | Medium | Keep ledger logic cleanly abstracted behind `core-ledger` API; benchmark in Phase 1 and keep TigerBeetle/Formance option documented in ADR-0002. |
| Handling **unknown/timeout rail states** (e.g., QRIS timeout without immediate status) | Architectural risk | High | Never auto-refund on timeout; move funds to `ClearingPending` and resolve via inquiry API or T+1 reconciliation. |
| Client lacks **in-house ops/engineering team** at launch | *To be confirmed in Discovery* | Medium | Kyron operates Phase 1–2 under explicit SLA while hiring/training plan runs in parallel for Phase 3 handover. |

---

## 12. Glossary

| Term | Meaning |
|---|---|
| **PJP (*Penyedia Jasa Pembayaran*)** | Payment Service Provider licensed by Bank Indonesia. E-money issuance (*Penatausahaan Sumber Dana*) falls under **PJP Category 1** (Categories 2 and 3 cover initiation/acquiring/account-info and remittance respectively). |
| **KBMI 4** | *Kelompok Bank Berdasarkan Modal Inti* 4 — Indonesia's largest commercial banks (core capital ≥ Rp 30 trillion), required to hold the segregated liquid giro portion (≥30%) of e-money Dana Float. |
| **UU PDP (*UU No. 27 Tahun 2022*)** | Indonesia's Personal Data Protection Law governing consent, KTP/biometric processing, encryption, DPO duties, and 3×24-hour breach notification. |
| **Uang Elektronik (E-Money)** | Electronic money stored on a server/account (server-based) or chip (card-based), backed 1:1 by liquid funds. |
| **Float / Escrow Account** | Segregated bank account at an approved Escrow Bank holding 100% of outstanding customer e-money balances. |
| **SNAP BI** | *Standar Nasional Open API Pembayaran* — Bank Indonesia's national standard for open payment APIs (security, auth, schemas). |
| **QRIS** | *Quick Response Code Indonesian Standard* — Indonesia's unified QR payment standard. |
| **ASPI** | *Asosiasi Sistem Pembayaran Indonesia* — Indonesia Payment System Association (switching/standardization body). |
| **BI-FAST** | Bank Indonesia's real-time, 24×7 retail interbank payment infrastructure. |
| **Dukcapil** | Indonesia's population and civil registration authority (NIK / KTP verification source via approved e-KYC providers). |
| **PPATK** | *Pusat Pelaporan dan Analisis Transaksi Keuangan* — Indonesia's Financial Intelligence Unit (AML/CFT & SAR reporting). |
| **Double-Entry Ledger** | Accounting design where every transaction records equal and opposite debits and credits; history is append-only. |
| **Reconciliation (3-Way)** | Automated matching of (1) internal ledger, (2) payment switch/rail reports, and (3) Escrow Bank statements. |
