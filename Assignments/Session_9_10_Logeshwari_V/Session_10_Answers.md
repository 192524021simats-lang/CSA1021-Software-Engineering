# CSA10 Software Engineering — Session 10 (Part 10): Decisions, Risks and Ethics
**Student:** Logeshwari V | **Register no.:** 192524439 | **Department:** B.Tech AI&DS
**Assessment:** 5 marks — Task 7(a) 2, Task 7(b) 2, Task 7(c) 1.

## Evidence context
Use the **assigned Part 7 Sprint 1 scenario** (10 working days; 24 committed points). Story A order persistence 5, B checkout UI 5, C inventory API 8, D tracking 3 and E support lookup 3. According to the scenario, B finishes Day 6, A Day 8, D Day 9 and C Day 10; E never starts. Thus **21/24 = 87.5%** points finish, 3 points spill over. Inclusive start-to-Done times: A 8d, B 6d, C 10d, D 7d; average **7.75 days**. C waits on DBA approval Days 2–3 (2 days) and a sole reviewer Day 8 (1 day). These are **scenario-derived simulation values, not a live project export**.

## Task 7(a) — Most protective management decision; change of assumptions (2 marks)
**Most protective decision: prioritize a small, safe, end-to-end order flow and define strict Done gates for payment idempotency and stock reservation before adding optional features.** This places A and C ahead of cosmetic checkout and analytics work. The Day 5 mock payment timeout exposed duplicate orders: a feature could look fast while directly harming customers. Fixing the idempotency-key bug before completing A on Day 8 protected the core journey, prevented unsafe payment retries and avoided downstream reconciliation problems. By contrast, E's 3-point spillover did not prevent safe order creation or fulfilment and was correctly left unfinished.

**How the simulation changed delivery assumptions.** Before Sprint 1 there was zero historical velocity. Planning 24 points was a hypothesis, not a reliable promise. The prescribed replay achieved 21 Done (87.5%), but C took 10 days and blocked on DBA and reviewer approvals; D returned for warehouse wording changes on Day 7; E was unstarted. For Sprint 2, forecast using cautious observed throughput only as a provisional guide, with explicit slack for gateway sandbox availability and integration testing. Pre-approve schema/contracts during refinement, establish a backup reviewer and conduct a 30-minute warehouse terminology review early. Track completion, WIP and blocker age, not story-point throughput alone. Re-estimate work after team and scope changes rather than equating a new team to automatic doubled velocity.

## Task 7(b) — Remaining scaled-delivery risks and ethical concern (2 marks)
| Remaining risk | Probability / impact | Accountable mitigation and verification |
|---|---|---|
| Missing Alpha payment lead + Week 4 gateway availability | High / critical | Pair Alpha/Beta backend engineers, document payment state machine, mock retries, verify sandbox timeout/decline/concurrent retry cases, escalate outstanding charge-integrity failure immediately. |
| Three regions with different tax, shipping and refund rules | High / high | Region configuration versions, finance approval within 90-minute weekly stakeholder window; 3/3 regional acceptance suites and audited refund limits. |
| New Beta coordination and mismatched APIs | Medium–high / high | One backlog, cross-team contract tests, schema versioning, shared CI and a weekly dependency review. |
| Scanner hardware arriving only Week 5 | High schedule / medium–high impact | Simulators before gate, physical device testing from Week 5, rollback to controlled manual picking only if explicitly approved and safe. |
| Fixed festival deadline and unplanned spillover | High / high | WIP limits, realistic capacity reserve, prioritize Must-haves, defer analytics/dashboard polish; do not hide incomplete stories or waive Done checks. |

**Ethical concern: privacy of synthetic customer/order data.** Even 'test' datasets may contain copied real addresses, contact information or payment metadata. Apply data minimization and explicit classification; generate **fully synthetic** names, registration/order IDs, addresses and phone data; never use real card numbers or CVV; mask sensitive fields in dashboards and logs; use scoped access with least-privilege RBAC; encrypt at rest and in transit; use limited retention and automated deletion; audit support/finance lookups. Require an automated CI check that scans logs/fixtures for card patterns, secrets and personal data. If a violation occurs, disable access, purge the dataset under policy and investigate. **Developer workload ethics:** avoid deadline-driven overtime as a substitute for removing scope; review load and protect sustainable working hours.

## Task 7(c) — Empirical next steps for a live engineering team (1 mark)
1. Validate stakeholder expectations and three regional rule examples; record decisions/owners and the 90-minute-per-week engagement budget.
2. Import/confirm issues, dependencies and baseline estimates in the actual starter project tool; verify access to repository, CI and synthetic test environment. Do not claim unrun tests or fabricated screenshots.
3. Run a short proof-of-concept: persisted order -> atomic inventory reservation -> gateway mock timeout + duplicate retry -> tracking update; audit for zero duplicate payments or oversell.
4. After Week 4/5 gates, execute real sandbox and scanner test suites; validate security, privacy, role-based access and rollback readiness across all three regions.
5. Compare **actual** Sprint 2 throughput/cycle time/blocked time against simulation (21 points, 7.75d mean, 3 explicit waiting days) and revise scope, risk register, WIP limits and release forecast with measured results. No launch if high-severity payment, inventory, privacy or regional-refund defects remain.

**Evidence boundary:** This is a reasoned reflection based on the uploaded exercise and its prescribed scenario, not a claim of a real sprint, deployed system or approved stakeholder sign-off.