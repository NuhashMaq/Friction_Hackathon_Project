# Friction Shield - Software Requirements Specification (SRS)

Document Version: 1.0  
Date: 2026-04-24  
Prepared For: Product, Engineering, Design, Data, Security, Growth

## 1. Introduction

### 1.1 Purpose
This SRS defines the full product scope, functional and non-functional requirements, system architecture, data model, privacy controls, security controls, and delivery plan for Friction Shield.

Friction Shield is an Android-first behavioral intervention SaaS that reintroduces intentional friction into high-risk digital behaviors: compulsive short-form video use, impulse shopping, passive time loss, and digital overstimulation.

### 1.2 Scope
The system includes:
- Mobile client (Android) with on-device detection and interventions
- Backend services for identity, policy, analytics, reports, and AI support
- Admin and organization dashboard for policy, insights, and billing
- Consent, privacy, and data lifecycle controls
- Multi-tenant SaaS capability (consumer, family, institution)

### 1.3 Product Position
The product does not only block behavior; it creates deliberate pauses to restore user agency.

### 1.4 Definitions
- Friction Event: Any user-facing intervention triggered by policy/risk engine.
- Intervention Ladder: Ordered escalation from soft nudge to hard lock.
- High-Risk Session: Session predicted to lead to excessive time spend or impulsive spending.
- Passive Audit: User-consented periodic capture metadata used for behavior insights.
- Policy: Configurable rule set controlling trigger conditions and responses.

---

## 2. Business and User Problem Statement

### 2.1 Core Real-World Problems
1. Infinite feeds reduce conscious choice and increase compulsive usage.
2. One-click commerce amplifies unplanned spending and regret.
3. Users underestimate passive digital drift and overestimate productive use.
4. Late-night screen loops disrupt sleep quality and mental wellbeing.
5. Young users and students lack safe-by-default digital boundaries.
6. Families and organizations lack practical digital behavior governance tools.
7. Users face scam/phishing pressure during rushed payment flows.

### 2.2 Target User Segments
- Individual users (students, professionals, creators)
- Families (parents + children/teen accounts)
- Universities and training institutes
- Employers (wellbeing and productivity programs)
- Coaches/counselors (accountability workflows)

### 2.3 Value Outcomes
- Time reclaimed for intentional work and rest
- Lower impulsive spending and financial stress
- Better sleep hygiene and reduced midnight doomscrolling
- Safer digital decisions during high-pressure payment moments
- Improved self-awareness through weekly behavioral reports

---

## 3. Product Objectives and Success Criteria

### 3.1 Objectives
1. Reduce short-video session overrun by at least 35% for active users.
2. Reduce impulse purchase conversion by at least 20% within 8 weeks.
3. Increase intentional focus sessions by at least 25%.
4. Improve user-reported control score by at least 30% over baseline.

### 3.2 North Star Metrics
- Weekly Intentional Minutes Saved
- High-Risk Session Interruption Success Rate
- Impulse Purchase Deferral Rate
- 8-Week Retention for paying users

### 3.3 Guardrail Metrics
- False intervention rate below 8%
- User override frustration score below threshold
- Consent withdrawal rate trend monitored weekly

---

## 4. Stakeholders

- Product Owner: Priority, outcomes, roadmap
- Mobile Engineering: Android runtime and intervention UX
- Backend Engineering: API, policy, analytics, report services
- Data/AI Team: Risk scoring, personalization, model quality
- Security and Privacy Team: Consent, encryption, compliance
- Design Team: Low-friction onboarding, high-clarity interventions
- Customer Success: Support, playbooks, churn prevention

---

## 5. Assumptions, Constraints, and Dependencies

### 5.1 Assumptions
- Users grant explicit permissions for selected capabilities.
- Android APIs provide enough signals for coarse behavior detection.
- Users accept transparent, configurable intervention policies.

### 5.2 Constraints
- No root access and no private API usage.
- Third-party app internals are not directly controllable.
- Media capture requires explicit OS-level consent.
- Regional regulatory and app-store policy compliance is mandatory.

### 5.3 External Dependencies
- Firebase Cloud Messaging for notifications
- Optional LLM provider for purchase reality check and summary generation
- Cloud object storage for encrypted audit artifacts (opt-in)
- Payment gateway provider for subscription billing

---

## 6. High-Level System Scope

### 6.1 In Scope
- Android interventions and event capture
- SaaS backend and policy engine
- Weekly reports and behavior insights
- Subscription and organization management
- Privacy and compliance controls

### 6.2 Out of Scope (Version 1)
- iOS runtime interventions
- Browser extension parity across all desktop browsers
- Clinical diagnosis or medical treatment claims

---

## 7. Functional Requirements

## 7.1 Module A - Adaptive Scroll Limiter

### Description
Detects prolonged short-form content sessions and applies escalating intervention.

### Requirements
- FR-A1: System shall detect tracked social/video apps in foreground.
- FR-A2: System shall maintain continuous session timer per app.
- FR-A3: At policy threshold 1, system shall show soft nudge.
- FR-A4: At threshold 2, system shall show mandatory reflection overlay.
- FR-A5: At threshold 3, system shall enforce cooldown lock for configurable duration.
- FR-A6: User may override only with explicit friction step (tap sequence + reason).
- FR-A7: System shall log all interventions, overrides, and compliance actions.
- FR-A8: Thresholds shall be policy-configurable per app and per user segment.

### Acceptance Criteria
- Intervention latency from trigger to UI under 500 ms on supported devices.
- Per-app daily limits persist across app restarts and device reboot.

## 7.2 Module B - Purchase Guardian 2.0

### Description
Intercepts impulsive shopping behavior with cognitive pause and budget-aware prompts.

### Requirements
- FR-B1: System shall detect configured shopping apps/domains.
- FR-B2: On checkout intent, system shall trigger three-question reflection flow.
- FR-B3: System shall calculate price-to-time translation using user-defined income profile.
- FR-B4: System shall support defer-for-72-hours workflow with reminder.
- FR-B5: System shall provide AI-assisted reality-check message.
- FR-B6: System shall store intercept outcome: abandoned, deferred, purchased anyway.
- FR-B7: System shall optionally apply category-level spending caps.
- FR-B8: System shall support recurring purchase whitelist.

### Acceptance Criteria
- Intercept prompt appears before checkout confirmation in supported contexts.
- Deferred reminder delivery success above 98%.

## 7.3 Module C - Passive Audit and Truth Report

### Description
Provides behavior transparency with user-consented periodic snapshots and metadata.

### Requirements
- FR-C1: System shall present granular consent toggles per capture type.
- FR-C2: System shall capture screenshot every configurable interval when enabled.
- FR-C3: System shall capture short recording on configured trigger events.
- FR-C4: OCR and sensitive data redaction shall run on-device before sync.
- FR-C5: System shall upload only encrypted artifacts and metadata.
- FR-C6: User shall be able to delete any artifact and all artifacts.
- FR-C7: Weekly report shall include app usage, waste windows, and intervention impact.

### Acceptance Criteria
- Capture pause/resume controls must be available in one tap.
- Raw image retention defaults to 24 hours unless user increases limit.

## 7.4 Module D - Sleep Protection

### Description
Reduces late-night doomscrolling and protects sleep routine.

### Requirements
- FR-D1: System shall support user-defined sleep window.
- FR-D2: During sleep window, high-risk app launches trigger stricter friction.
- FR-D3: System shall allow emergency bypass with explicit reason logging.
- FR-D4: System shall surface next-day sleep impact summary.

### Acceptance Criteria
- Late-night short-video usage reduced in pilot cohorts.

## 7.5 Module E - Focus Sprint and Context Lock

### Description
Creates deep-work sessions with intentional device boundaries.

### Requirements
- FR-E1: User shall create focus sprints (15/25/50/90 min presets + custom).
- FR-E2: During sprint, non-essential apps shall be restricted by policy.
- FR-E3: Break reminders and completion summary shall be generated.
- FR-E4: Integration with calendar events shall auto-suggest sprint windows.

### Acceptance Criteria
- Sprint completion rate and distraction-block count visible in dashboard.

## 7.6 Module F - Scam and Risky Payment Guard

### Description
Adds friction to suspicious payment/OTP moments.

### Requirements
- FR-F1: System shall detect suspicious urgency patterns (limited time, OTP rush).
- FR-F2: System shall trigger scam checklist before payment continuation.
- FR-F3: System shall provide trusted-contact confirm option.
- FR-F4: System shall support high-value transfer cool-off timer.

### Acceptance Criteria
- Checklist can be completed in under 20 seconds with clear safety prompts.

## 7.7 Module G - Mood and Burnout Sentinel

### Description
Identifies unhealthy usage loops and nudges restorative actions.

### Requirements
- FR-G1: System shall compute daily overload score from multi-signal behavior.
- FR-G2: System shall provide micro-interventions (breathing, walk, hydration prompt).
- FR-G3: System shall suggest low-stimulation alternatives when overload is high.
- FR-G4: System shall never label users with clinical diagnosis.

### Acceptance Criteria
- Users can disable mood features independently from other modules.

## 7.8 Module H - Accountability Circles

### Description
Supports optional peer accountability and coaching loops.

### Requirements
- FR-H1: User shall invite accountability partners.
- FR-H2: User shall choose what metrics are shareable.
- FR-H3: Weekly commitment report shall be shareable automatically.
- FR-H4: Partner feedback prompts shall avoid shaming language.

### Acceptance Criteria
- Privacy controls available per metric and per partner.

## 7.9 Module I - Family and Youth Safety

### Description
Parent-managed boundaries for children and teenagers.

### Requirements
- FR-I1: Guardian shall configure age-appropriate policy templates.
- FR-I2: Child account shall have default restricted purchase flows.
- FR-I3: Guardian shall receive anomaly alerts for unusual late-night spikes.
- FR-I4: Child privacy shall be protected with transparent policy communication.

### Acceptance Criteria
- Family setup completes within 10 minutes for first-time users.

## 7.10 Module J - Organization/University Console

### Description
Enables institutional wellbeing programs with cohort insights.

### Requirements
- FR-J1: Admin shall manage user groups, policy bundles, and campaigns.
- FR-J2: Dashboard shall provide anonymized cohort trends.
- FR-J3: Admin shall not access personal raw artifacts by default.
- FR-J4: Organization reports shall include adoption, wellbeing trend, and intervention impact.

### Acceptance Criteria
- Tenant isolation verified by automated tests.

## 7.11 Module K - Experimentation and Policy Lab

### Description
Runs A/B tests for intervention quality and minimizes false friction.

### Requirements
- FR-K1: Product team shall define experiment variants for trigger thresholds.
- FR-K2: Assignment shall be deterministic per user.
- FR-K3: Metrics shall include compliance, override, churn risk, and satisfaction.
- FR-K4: Experiment kill-switch shall disable harmful variant instantly.

### Acceptance Criteria
- Experiment changes auditable with timestamp, owner, and reason.

---

## 8. External Interface Requirements

### 8.1 Mobile App UI
- Onboarding consent wizard with module-level toggles
- Real-time intervention overlays
- Weekly insight cards and trend view
- Data control center (export/delete/pause)

### 8.2 Admin Web Dashboard
- Tenant and role management
- Policy builder and template library
- Cohort analytics and report exports
- Billing and plan controls

### 8.3 API Interfaces
- REST API v1 with OpenAPI documentation
- Webhooks for enterprise integrations (future phase)
- FCM for mobile push notifications

### 8.4 Third-Party Integrations
- Optional LLM API for narrative insights
- Cloud storage for encrypted media
- Payment gateway for subscriptions

---

## 9. Data Requirements

### 9.1 Core Data Entities
- users
- devices
- sessions
- usage_events
- friction_events
- purchase_intercepts
- audit_snapshots
- sleep_windows
- focus_sprints
- risk_signals
- policy_assignments
- accountability_links
- tenant_groups
- subscriptions

### 9.2 Data Minimization Rules
- Collect only purpose-bound fields
- Keep raw artifacts optional and consent-gated
- Prefer metadata over raw content whenever possible

### 9.3 Retention Policy
- Raw artifacts: default 24 hours, user configurable
- Event telemetry: 12 months (consumer), configurable for enterprise
- Financial intercept metadata: 24 months for user trend continuity

### 9.4 Data Residency
- Region-aware storage for enterprise tenants where required

---

## 10. Non-Functional Requirements

### 10.1 Performance
- NFR-P1: Overlay trigger latency < 500 ms
- NFR-P2: Event ingestion API P95 < 300 ms
- NFR-P3: Weekly report generation < 60 seconds for 95% users

### 10.2 Availability and Reliability
- NFR-R1: API monthly uptime >= 99.9%
- NFR-R2: No data loss for acknowledged events
- NFR-R3: Offline event queue with retry and backoff

### 10.3 Security
- NFR-S1: Encrypt data in transit (TLS 1.2+) and at rest (AES-256)
- NFR-S2: JWT access tokens with rotation and revocation support
- NFR-S3: Role-based access control for dashboard and APIs
- NFR-S4: Immutable audit logs for admin actions

### 10.4 Privacy
- NFR-PR1: Explicit, revocable consent per capability
- NFR-PR2: Privacy mode with on-device-only analysis path
- NFR-PR3: User-initiated export and delete workflows
- NFR-PR4: Background capture indicator visibility

### 10.5 Scalability
- NFR-SC1: Support 100k MAU on baseline architecture
- NFR-SC2: Horizontal scale for ingestion and analytics services

### 10.6 Usability and Accessibility
- NFR-U1: Onboarding completion target above 80%
- NFR-U2: Intervention UI must meet WCAG contrast and readable text standards
- NFR-U3: Localization support for English and Bangla

---

## 11. Architecture and Component Design

### 11.1 Mobile Client Components
- Permission and Consent Manager
- Accessibility Event Listener
- Friction Policy Engine (on-device)
- Overlay Renderer
- Capture Controller (MediaProjection)
- Local Secure Store (Room + encrypted files)
- Sync and Retry Worker

### 11.2 Backend Components
- API Gateway
- Identity and Access Service
- Event Ingestion Service
- Policy Service
- Risk Scoring Service
- Report Generation Service
- Notification Scheduler
- Billing Service

### 11.3 Data and Analytics Stack
- PostgreSQL for transactional workloads
- Redis for cache and rate limiting
- Object storage for encrypted artifacts
- Analytics warehouse for trend analysis (phase 2)

### 11.4 Deployment Topology
- Containerized microservices (Docker)
- Managed database and cache
- Object storage with KMS keys
- CI/CD with staged environments (dev, staging, prod)

---

## 12. AI and Decisioning Requirements

### 12.1 Risk Scoring
Risk score combines time overrun, reopen frequency, late-night usage, purchase urgency, and historical compliance.

### 12.2 AI Use Cases
- Purchase reality-check sentence generation
- Weekly insight narrative generation
- High-risk pattern explanation to user

### 12.3 AI Safety Requirements
- No medical diagnosis language
- No manipulative or shaming tone
- Deterministic fallback logic when AI service is unavailable
- Prompt and output logging with PII minimization

---

## 13. Security and Privacy Controls

### 13.1 Identity and Access
- Email/password and social login options
- MFA for admin roles
- Device binding and suspicious login detection

### 13.2 Protection Controls
- Secrets managed via vault/KMS
- Structured threat model (STRIDE)
- Pen-test and dependency vulnerability scanning

### 13.3 Privacy Controls
- Consent ledger with timestamped records
- Fine-grained capture toggles
- Data processing purpose registry
- Right-to-erasure SLA <= 30 days

---

## 14. Compliance Requirements

- GDPR-aligned consent and deletion workflows
- PDPA-style transparency and purpose limitation
- Child account safeguards and guardian controls
- Data Processing Agreement support for B2B customers

---

## 15. API Requirements (Expanded)

### 15.1 Core Endpoints
- POST /auth/register
- POST /auth/login
- POST /events
- GET /events
- GET /report
- POST /purchase/analyze
- POST /purchase/intercepts

### 15.2 Additional Endpoints (Version 1.1)
- POST /policies
- GET /policies
- POST /focus/sprints
- POST /sleep/window
- POST /accountability/invite
- GET /insights/trends

### 15.3 API Quality
- OpenAPI schema coverage 100%
- Idempotency support for critical write APIs
- Standardized error contracts with trace IDs

---

## 16. Analytics, KPIs, and Reporting

### 16.1 User KPIs
- Daily intentional minutes saved
- Intervention compliance rate
- Deferred purchase conversion after 72 hours
- Sleep window adherence rate

### 16.2 Product KPIs
- Activation rate (first successful intervention within 24h)
- Day-7 and Day-30 retention
- Paid conversion and expansion revenue
- False positive intervention rate

### 16.3 Organization KPIs
- Cohort-level burnout risk trend
- Focus session completion trend
- Late-night usage reduction trend

---

## 17. Pricing and Packaging Requirements

### 17.1 Consumer Plans
- Free: One protected app, base nudges, weekly summary lite
- Pro: Full modules, adaptive policies, AI insights, 30-day history
- Family: Multi-profile, guardian controls, household dashboard

### 17.2 B2B Plans
- Institution Basic: Cohort analytics and template policies
- Institution Plus: API exports, SSO, compliance reporting, dedicated support

### 17.3 Billing
- Monthly and annual cycles
- Grace period and failed-payment recovery workflow
- Coupon/campaign support

---

## 18. Delivery Roadmap

### Phase 0 - Hackathon MVP (72 hours)
- Scroll limiter + purchase intercept + basic weekly report
- Auth, events ingestion, report API

### Phase 1 - Consumer Beta (8 weeks)
- Sleep protection, focus sprint, improved purchase guard
- Stable policy engine and privacy center

### Phase 2 - Growth and Monetization (12 weeks)
- Family mode, accountability circles, advanced dashboards
- Pricing rollout and conversion experiments

### Phase 3 - Institution Readiness (16 weeks)
- Multi-tenant admin, SSO, compliance exports, cohort analytics

---

## 19. Test Strategy and Quality Gates

### 19.1 Test Layers
- Unit tests for policy and scoring logic
- Integration tests for API contracts and database
- End-to-end tests for critical journeys
- Device matrix tests for Android versions and OEM variations

### 19.2 Quality Gates
- Block release on critical security or data-integrity defects
- Minimum 80% coverage on core policy engine
- Synthetic monitoring for APIs and report generation

---

## 20. Risks and Mitigations

1. Over-intervention causing churn  
Mitigation: personalization, cooldown logic, A/B experimentation.

2. Privacy concerns around capture features  
Mitigation: strict opt-in, local redaction, short retention defaults.

3. API and cloud cost escalation  
Mitigation: caching, model routing, fallback heuristics.

4. Platform constraints on app-level control  
Mitigation: OS-compliant overlays, policy transparency, graceful degradation.

5. Legal/regulatory uncertainty by region  
Mitigation: region-specific policy bundles and legal review workflow.

---

## 21. Open Questions

1. Should default onboarding enable any capture mode, or remain fully off by default?
2. What age threshold defines mandatory guardian policy?
3. Which LLM provider strategy is primary: single provider or abstraction layer?
4. What enterprise data residency options are mandatory for first B2B release?

---

## 22. Appendices

### 22.1 Priority Classification
- P0: Core intervention reliability, auth security, consent controls
- P1: Personalization and sleep/focus modules
- P2: Family and organization features

### 22.2 Suggested Initial SLA Targets
- API Availability: 99.9%
- Incident Response (P1): 30 minutes
- Data Deletion Request Completion: <= 30 days

### 22.3 Real-World Impact Statement
Friction Shield introduces a practical behavioral safety layer in a digital ecosystem optimized for impulsive engagement. It transforms passive device usage into accountable, intentional decision-making without removing user autonomy.
