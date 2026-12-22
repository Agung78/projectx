workspace "Kyron PJP E-Money Platform" "Enterprise Architecture blueprint for a greenfield Indonesia PJP e-money platform (ea:kyron:pjp:system:emoney-platform)" {

    model {
        consumer = person "Retail Consumer" "Holds e-money wallet, tops up, transfers P2P and pays QRIS" {
            tags "ea:kyron:pjp:person:consumer"
        }
        merchant = person "Merchant / Business Partner" "Accepts QRIS payments, views settlements and integrates via SNAP BI" {
            tags "ea:kyron:pjp:person:merchant"
        }
        ops = person "Ops, Finance & Compliance Officer" "Monitors transactions, reconciles 1:1 float, reviews KYC/AML and files regulatory reports" {
            tags "ea:kyron:pjp:person:ops-compliance"
        }

        emoney = softwareSystem "PJP E-Money Platform" "Client-owned Indonesia PJP e-money core, apps, rail adapters, reconciliation and reporting" {
            tags "ea:kyron:pjp:system:emoney-platform"

            mob = container "Mobile App" "Consumer and merchant mobile wallet UX" "Flutter / React Native" {
                tags "ea:kyron:pjp:container:mobile-app"
            }
            bo = container "Backoffice Portal" "Maker-checker ops UI for KYC, reconciliation, disputes and compliance" "React / TypeScript SPA" {
                tags "ea:kyron:pjp:container:backoffice-portal"
            }
            gw = container "API Gateway & SNAP Edge" "TLS termination, rate limiting, OAuth2/JWT and SNAP BI signature verification" "Kong / Envoy" {
                tags "ea:kyron:pjp:container:api-gateway"
            }
            kyc = container "Identity & e-KYC Service" "Auth, PIN/device binding, OTP, wallet tiers and e-KYC orchestration" "Backend Service" {
                tags "ea:kyron:pjp:container:identity-kyc"
            }
            wo = container "Wallet & Payment Orchestrator" "Top-up, P2P, QRIS workflows, limit checks and idempotency enforcement" "Backend Service" {
                tags "ea:kyron:pjp:container:wallet-orchestrator"
            }
            led = container "Core Ledger Service" "Immutable append-only double-entry journal and balance API" "Backend Service" {
                tags "ea:kyron:pjp:container:core-ledger"
            }
            rail = container "Rail Adapter Hub" "Protocol adapters for Escrow Bank VA, BI-FAST, QRIS/ASPI and SNAP BI" "Backend Service" {
                tags "ea:kyron:pjp:container:rail-adapter-hub"
            }
            risk = container "Risk, AML & Recon Engine" "Velocity rules, AML screening orchestration and 3-way float reconciliation" "Backend Worker/Service" {
                tags "ea:kyron:pjp:container:risk-recon-engine"
            }
            reg = container "Regulatory Reporting Service" "Bank Indonesia and PPATK reporting pipelines and audit snapshots" "Backend Worker/Service" {
                tags "ea:kyron:pjp:container:reg-reporting"
            }
            db = container "Core Database" "Isolated databases/schemas for immutable ledger, wallet/identity and ops/recon" "PostgreSQL Multi-AZ" {
                tags "Database" "ea:kyron:pjp:container:core-db"
            }
            bus = container "Event Bus" "Durable async domain, payment and ledger event streaming" "Kafka / NATS JetStream" {
                tags "Queue" "ea:kyron:pjp:container:event-bus"
            }
            cache = container "Cache & Idempotency Store" "Distributed idempotency keys, rate limits and short-lived sessions" "Redis" {
                tags "Database" "ea:kyron:pjp:container:cache-store"
            }
            obs = container "Observability & Audit Stack" "Metrics, traces, alerts and immutable append-only audit logs" "OpenTelemetry / Prometheus / Grafana" {
                tags "ea:kyron:pjp:container:observability"
            }

            mob -> gw "Calls wallet and payment APIs" "JSON/HTTPS"
            bo -> gw "Calls admin and compliance APIs" "JSON/HTTPS"

            gw -> kyc "Routes auth and KYC requests" "HTTP/gRPC"
            gw -> wo "Routes wallet and payment requests" "HTTP/gRPC"
            gw -> rail "Routes bank and QRIS webhooks" "HTTP/gRPC"
            gw -> cache "Checks rate limits" "Redis protocol"

            kyc -> db "Stores identity and tier metadata" "SQL/TLS"
            wo -> led "Posts balanced double-entry journals" "gRPC/HTTP"
            wo -> rail "Dispatches payment rail operations" "gRPC/HTTP"
            wo -> cache "Stores idempotency locks" "Redis protocol"
            wo -> db "Stores payment state" "SQL/TLS"
            wo -> bus "Publishes payment events" "TCP/TLS"

            led -> db "Appends immutable journal entries" "SQL/TLS"
            led -> bus "Publishes ledger events" "TCP/TLS"

            bus -> risk "Delivers transaction events to" "TCP/TLS"
            bus -> reg "Delivers ledger and tx events to" "TCP/TLS"
            risk -> db "Writes alerts and recon results" "SQL/TLS"
            reg -> db "Reads reporting views" "SQL/TLS"

            obs -> gw "Collects telemetry from" "OTLP"
            obs -> wo "Collects telemetry from" "OTLP"
            obs -> led "Collects telemetry from" "OTLP"
        }

        escrow = softwareSystem "Sponsor / Escrow Bank" "Holds 1:1 float account and provides Virtual Account & BI-FAST rails" {
            tags "External" "ea:kyron:pjp:external:escrow-bank"
        }
        qris = softwareSystem "QRIS / ASPI Switch" "National QR payment switching, clearing and settlement partner" {
            tags "External" "ea:kyron:pjp:external:qris-switch"
        }
        ekyc = softwareSystem "e-KYC & Dukcapil Provider" "OCR, biometric liveness and NIK verification service" {
            tags "External" "ea:kyron:pjp:external:ekyc-provider"
        }
        aml = softwareSystem "AML / Sanctions Screening" "PEP, sanctions and watchlist screening provider" {
            tags "External" "ea:kyron:pjp:external:aml-screening"
        }
        regulators = softwareSystem "BI & PPATK Gateways" "Bank Indonesia and PPATK regulatory reporting endpoints" {
            tags "External" "ea:kyron:pjp:external:regulators"
        }
        notif = softwareSystem "Notification Providers" "SMS, OTP, email and mobile push delivery providers" {
            tags "External" "ea:kyron:pjp:external:notifications"
        }

        consumer -> mob "Manages wallet & pays using" "HTTPS"
        merchant -> mob "Accepts QRIS payments using" "HTTPS"
        merchant -> gw "Integrates via SNAP BI APIs" "HTTPS / HMAC-RSA"
        ops -> bo "Operates, reconciles & audits using" "HTTPS / SSO+MFA"

        rail -> escrow "Exchanges VA callbacks, BI-FAST & float statements" "SNAP BI / HTTPS / SFTP"
        rail -> qris "Routes QRIS payments & settlement files" "REST HTTPS / ISO 8583"
        kyc -> ekyc "Verifies consumer identity via" "REST/HTTPS"
        kyc -> notif "Sends OTPs and alerts via" "REST/HTTPS"
        risk -> aml "Screens users and transactions via" "REST/HTTPS"
        reg -> regulators "Submits periodic & SAR reports to" "HTTPS / Secure Portal"
    }

    views {
        systemContext emoney "SystemContext" "C4 Level 1 — System Context for the Indonesia PJP E-Money Platform" {
            include *
            autolayout lr
        }

        container emoney "Containers" "C4 Level 2 — Container Diagram for the Indonesia PJP E-Money Platform" {
            include *
            autolayout lr
        }

        styles {
            element "Person" {
                shape person
                background #08427b
                color #ffffff
            }
            element "Software System" {
                background #1168bd
                color #ffffff
            }
            element "Container" {
                background #438dd5
                color #ffffff
            }
            element "External" {
                background #6b7280
                color #ffffff
            }
            element "Database" {
                shape cylinder
            }
            element "Queue" {
                shape pipe
            }
        }
    }
}
