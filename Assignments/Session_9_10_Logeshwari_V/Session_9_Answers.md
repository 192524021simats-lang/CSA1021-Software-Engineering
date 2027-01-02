# CSA10 Software Engineering — Session 9 (Part 9): Roadmap, Priorities and Release Scope
**Student:** Logeshwari V | **Register no.:** 192524439 | **Department:** B.Tech AI&DS
**Assessment:** 5 marks — Task 3(d) 1, Task 4(b) 2, Task 6(b) 2.

## Case study and planning basis
Omnichannel Order Fulfilment Platform for website, mobile app and 12 stores. Eight weeks in four two-week sprints; the payment sandbox is available only in **Week 4**, barcode scanners only in **Week 5**, and finance plus warehouse representatives have **90 minutes per week combined**. At the end of Sprint 1, a second seven-engineer team joins, the Alpha payments lead becomes unavailable, and the platform must serve **three regional warehouses** with regional tax, shipping and refund policies without moving the festival-sale deadline. This is a proposed design, not a claim that a Jira board was changed.

## Task 3(d) — Two competing-priority decisions (1 mark)
| Competing stakeholders | Options | Chosen priority | Justification and consequence |
|---|---|---|---|
| Marketing/customer experience wants fast checkout; finance/security needs payment audit and no duplicate charges. | A: launch one-click payment before reconciliation; B: persist order, validate totals, use idempotency keys and audit payment outcomes before speed enhancements. | **B — Payment correctness is Must-have; checkout speed polish is Could-have.** | A timeout must not create duplicate charges. The core order is saved before calling payment; retry uses the same key. Alpha owns the gate, with sandbox validation in Week 4. |
| Warehouse wants early scanning automation; finance wants audited refunds and customers want reliable status. | A: claim scanning completed before hardware arrives; B: use simulated/manual workflows first, then real scans from Week 5; parallelize finance-approved refund rules. | **B — Reservation accuracy and compliant refunds first, hardware acceptance only after Week 5.** | A would provide false readiness. Beta owns physical scanning and region-aware policies; a joint review uses the 90-minute stakeholder time. |

## Task 4(b) — Integration schedule and dependency chart (2 marks)
| Week / sprint | Milestone / permitted work | Explicit acceptance gate |
|---|---|---|
| W1–2 / Sprint 1 | A order persistence + idempotency, B cart/checkout UI, C inventory reservation, D tracking status; E support lookup may spill. Use mock payment and scan simulator. | Internal contract, tests, order persistence and reservation; no production payment claim. |
| W3 / Sprint 2 | Alpha documents payment adapter and mock timeout/reconciliation tests; Beta begins regional inventory and rules interfaces. | Contract tests and pairing replace missing payment expert. |
| **W4 / Sprint 2** | **Payment sandbox becomes available**; execute approved/refused/timeout/retry cases and verify zero double charges. | **GATE P:** gateway integration not Done until real sandbox tests pass. |
| **W5 / Sprint 3** | **Barcode test scanners arrive**; Beta runs physical scan, wrong-SKU, duplicate-scan and disconnect tests. | **GATE S:** scanner-dependent story not Done before real device validation. |
| W6 / Sprint 3 | End-to-end regional picking, order-status events, shipping quote and refund rules; review three regions. | Tests for every region and no inventory oversell. |
| W7–8 / Sprint 4 | Regression, privacy/RBAC, refund safety, failover/rollback, release rehearsal; defer noncritical features. | No unresolved critical security, payment or stock integrity defects at launch. |

### Dependency sequence (proposed)
```mermaid
flowchart LR
  A["A: Persist order + idempotent retry"] --> B["B: Checkout UI live submit"]
  A --> D["D: Order tracking"]
  A --> E["E: Support order lookup"]
  C["C: Atomic inventory reservation"] --> B
  B --> P["F: Payment gateway"]
  A --> P
  C --> P
  PG["WEEK 4: sandbox gate"] --> P
  C --> W["G: Warehouse scan/pick"]
  SG["WEEK 5: scanners gate"] --> W
  P --> R["H: Audited refund"]
  E --> R
  W --> D
  RR["Beta: region tax/shipping/refund rules"] --> B
  RR --> R
```
A–E are the five Sprint 1 story labels. F/G/H and regional rules are illustrative follow-on work, not original Sprint 1 commitments. Prototypes can begin earlier, but each gate blocks final acceptance. Cross-team interfaces: Alpha publishes OrderCreated/PaymentStatus; Beta publishes ReservationConfirmed, RegionalQuote and PickingStatus. Each event uses a stable order ID, schema version and duplicate-safe processing.

## Task 6(b) — Revised measurable objectives and scope boundaries (2 marks)
**Team Alpha (6 available engineers after the payment lead's absence).** Own catalogue, checkout, order persistence, payment integration, customer tracking and shared order API. Objectives: (i) zero duplicate orders or charges across repeated/concurrent timeout tests; (ii) 100% pass of critical gateway sandbox cases by end of Sprint 2 (Week 4 gate); (iii) versioned order/checkout contracts verified with Beta before Sprint 3; (iv) 100% critical RBAC and personal-data masking tests before release. Does **not** own warehouse scanners or regional policy implementation. Pair a backend developer with Beta to recover payment knowledge.

**Team Beta (7 engineers newly joining).** Own atomic region-aware inventory, three-warehouse routing, picking/scanner workflow, tax/shipping/refund rule service, secure support/refund workflow. Objectives: (i) no oversell in concurrent reservation tests; (ii) 3/3 regional tax, shipping and refund rule acceptance suites pass before release; (iii) actual scanner tests pass in Sprint 3 after Week 5; (iv) refund idempotency, permissions and audit trail verified for every region. Does **not** own card charging, checkout UI or order source-of-truth.

**Shared integration commitments.** One prioritized Product Backlog, a Product Owner, aligned two-week sprints, joint planning of dependencies, contract tests on every interface change and a shared integrated increment per sprint. Delivery deadline fixed, quality gates not waived. Weekly stakeholder allocation: 30 min clarifications, 45 min demo/review, 15 min decisions (finance + warehouse combined). Defer advanced Sales Analytics, personalized recommendations, optional support dashboards and cosmetic enhancements to protect the safe fulfilment journey.

**Measurability and limitations.** These are forward-looking targets, not observed passes. Use weekly burndown/burn-up, sprint throughput, integration-test results, failed payment retries and unresolved critical defects to decide whether to reduce scope.