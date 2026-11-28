# Kyron Engineering — Client Pricing Method (Design)

## Who we are (source: projectx site)
Kyron Engineering, "Independent System Engineering". Engineering partner for growing B2B businesses. Promise: **We build · We teach · You own** — no vendor lock-in, documentation signed off every stage, ownership transfer by contract.
Founders: Vanezza (CEO — sells, sets final price) and CTO (scopes requirements, produces cost). Clients come through CEO's network; mid-to-large companies.

Public commitments pricing MUST honour (site, `contact.astro` FAQ 04/05, `index.astro`):
- "Fixed, transparent milestones or predictable monthly retainers. No unexpected billing or hidden maintenance fees."
- Pilot: "two-week baseline diagnostic or targeted architecture audit."
- "Every recommendation comes with its cost and expected return."
- "Ongoing support is a choice, never a requirement."

## Intent
CTO turns requirements into a defensible **cost floor + breakdown**; CEO prices on top and closes.

## Goals / Non-goals / Anti-goals
- Goal: fast, consistent, transparent estimates that map 1:1 to our four stages.
- Non-goal: final sell price/margin (CEO call, may be value-based).
- Anti-goal: any surprise bill — breaks the public promise. Anti-goal: underpricing docs/transfer, which is our differentiator, not overhead.

## Approaches
| | Approach | Verdict |
|---|---|---|
| A | Bottom-up hours, 3-point `(best + 4×likely + worst) / 6` | Fallback for unusual/risky items |
| B | Size catalog S/M/L/XL | **Primary** |
| C | Value-based | CEO layer on top; fed by Discovery's "cost and expected return" |

Picked: **B backed by A**.

## Pricing per stage (mirrors approach page)
| Stage | Model | Notes |
|---|---|---|
| 1. Discovery | **Fixed fee**, ~2 weeks | = the public "baseline diagnostic". Output: roadmap, architecture, milestones, estimated costs. Client keeps it even if they don't continue. Optionally credited against Development. |
| 2. Development | **Fixed price, milestones** (e.g. 30/40/30) | Priced with the calculator below. |
| 3. Operations & Support | **Monthly retainer, tiered by response time** | Optional. Tiers e.g. Basic / Standard / Priority SLA. Includes monitoring, security patches, small changes up to N hours. |
| 4. Ownership Transfer | **Fixed fee, own line item** | Transfer checklist, walkthrough with in-house team or new provider, final docs sign-off. Always visible in the quote. |

Scope changes: priced change request **quoted and approved before work** — keeps "no unexpected billing" true.

## Development calculator
```
Dev hours      = Σ catalog items (B) + Σ 3-point items (A)
Delivery hours = Dev hours × (1 + overhead%)
   overhead    = PM 10% + QA/testing 15% + documentation 10% + demos/UAT 5%  → start 40%
Base cost      = Delivery hours × blended rate (Rp/hour)
Cost floor     = Base cost × B2B multiplier × (1 + risk buffer 15–30%)
```
Documentation is 10% on purpose: it's signed off every stage per our promise.
Hand-off to CEO: cost floor, line items, assumptions, exclusions, expected return per major item.

## Size catalog (start values — calibrate on 2–3 past projects)
| Size | Hours | Example (our stack: Astro/Next/Vue, Node/NestJS, Postgres) |
|---|---|---|
| S | 8 | Static page, simple form, basic report |
| M | 24 | CRUD module, dashboard w/ filters |
| L | 60 | Approval workflow, 3rd-party API integration |
| XL | 120+ | ERP/legacy integration, data migration, cloud migration — split or use A |

Website pages fit here (S per simple page, M for dynamic) — no separate per-page model.

## B2B checklist (ask every Discovery)
SSO · roles & permissions · audit log · multi-level approvals · ERP/legacy integration · data migration · multi-location/branch (contact form already asks) · client-mandated cloud/on-prem · security scan (Snyk/Semgrep) / pentest · DORA metrics setup · training · UAT rounds (cap at 2).

## B2B multiplier (stack, cap ~1.5×)
- Many stakeholders/approvers: +10%
- Client-mandated infra/compliance: +10–20%
- Legacy codebase modernization: +10–20%

## Deliverables
1. Google Sheets: `Catalog`, `Estimate` (items → size/3-point → totals per stage), `Retainer tiers`, `Assumptions`.
2. 1–2 page internal guide: estimating, hand-off to CEO, change-request rule.

## Open (CTO input)
- Blended Rp/hour rate.
- Catalog calibration from past projects.
- Retainer tier hours and response times.
