# 0003. Host production on an Indonesia cloud region with Multi-AZ and DR

- Status: proposed
- Date: 2026-12-22
- Deciders: Kyron Infrastructure/Security Lead, Client Compliance & CTO (to confirm in Discovery)
- Tags: cloud, compliance, data-residency, resilience

## Context and Problem Statement

Under Indonesia's **PP 71/2019**, **Law No. 27 of 2022 on Personal Data Protection (UU PDP)**, and Bank Indonesia PJP regulations, electronic payment systems must satisfy data residency, privacy, operational resilience, backup, third-party IT reporting / right-to-audit, and disaster recovery expectations. Because the client is greenfield with no existing data center, we need a hosting strategy that satisfies Indonesian regulators while keeping upfront CapEx and operational overhead sustainable.

## Decision Drivers

- Compliance with Indonesia data residency, **UU PDP** privacy controls, and backup localization rules
- Readiness for Bank Indonesia right-to-audit and IT outsourcing governance
- High availability (`≥ 99.9%`) and clear RTO/RPO targets for payment processing
- Low upfront CapEx and fast environment provisioning via Infrastructure as Code (IaC)
- Clean billing and cloud-account ownership directly in the client's name

## Considered Options

1. **Public cloud Indonesia region (AWS Jakarta `ap-southeast-3` or GCP Jakarta `asia-southeast2`) with Multi-AZ + DR**
2. **Public cloud Singapore region (`ap-southeast-1` / `asia-southeast1`)**
3. **On-premise colocation data center (DC + DRC) in Indonesia**

## Decision Outcome

Chosen option: **Option 1 — Public cloud Indonesia region (AWS Jakarta or GCP Jakarta) with Multi-AZ + DR**, provisioned directly inside a **client-owned cloud account** using Terraform/IaC. Final cloud vendor choice is confirmed during Discovery based on cost, team skills, and partner connectivity.

### Consequences

- Good: Keeps primary data, replicas, and backups inside Indonesia to satisfy residency expectations.
- Good: Built-in Multi-AZ resilience, managed PostgreSQL PITR, KMS, and IAM accelerate Phase 1 security compliance.
- Good: Full cloud-account ownership stays with the client — no Kyron-owned hosting lock-in.
- Bad: Slightly higher unit cloud cost than Singapore for some services, and fewer managed service SKUs in newer local regions (must verify exact SKU availability during Discovery).
- Neutral: If the client later secures enterprise banking volumes requiring bare-metal HSM or colocation DRC, hybrid interconnect can be added without redesigning the application layer.

## Pros and Cons of the Options

### Option 1 — Indonesia cloud region (Multi-AZ + DR)
- Good: Regulatory alignment, low CapEx, fast IaC delivery, proven security primitives.
- Bad: Verify specific managed-service availability and pricing in Jakarta region before finalizing BOM.

### Option 2 — Singapore cloud region
- Good: Lowest cloud cost and widest service catalog.
- Bad: Fails Indonesia primary data-residency expectations for a regulated PJP e-money issuer.

### Option 3 — On-premise colocation DC + DRC
- Good: Complete physical hardware control.
- Bad: Slow procurement (months), high upfront CapEx, and heavy 24×7 physical ops burden for a greenfield launch.

## More Information

- Linked from [arc42 §9 Architecture Decisions](../02-arc42-system-architecture.md#9-architecture-decisions)
- Related: [ADR-0001](0001-modular-custom-core-with-rail-adapters.md)
