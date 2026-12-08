# 2027 update: VMware to AWS in the Broadcom and AI era

This document updates the playbook for conditions in 2027. The core kit (docs 00 to 12, checklists, runbooks) still applies. What changed is the deadline pressure, the discovery tooling, and what the landing zone has to be ready for on day one.

## 1. The exit clock is now a licensing date, not a preference

Under Broadcom, VMware licensing renewals arrive as hard deadlines with steep step-ups, and the renewal date is now the program's forcing function. Practical consequences for this playbook:

- Put the **license renewal date** on the program plan in `docs/00_EXECUTIVE_OVERVIEW.md` as a dated milestone, next to the change freezes. Waves in `docs/10_CUTOVER_AND_ROLLBACK.md` are planned backwards from it.
- Add two RACI owners in `docs/01_RACI_CONTACTS.md`: **contract position owner** (what the current agreement actually permits: portability, core counts, audit exposure) and **decommission evidence owner** (proof of removal that closes the license position).
- Decide a deliberate **stay list** early: a small set of workloads that remain on VMware for one more term is a valid outcome if it is priced and documented, not discovered by accident at cutover.
- Treat dual-run cost as a named risk in `docs/11_COST_MODEL.md`: every month of delay past the renewal date is paid twice, once to Broadcom and once to AWS.

## 2. Discovery in 2027: AWS Transform plus AI-assisted assessment

The inventory sources in `docs/02_DISCOVERY.md` (vCenter export, RVTools, `scripts/Export-VMwareInventory.ps1`) remain the ground truth. What is new is the assessment layer on top:

- Run **AWS Transform for VMware** and the Migration Evaluator early, in Wave 0, not after the business case. Feed them the same `inventory.csv` so numbers stay comparable.
- Use agentless dependency mapping (AWS Application Discovery Service or flow-log analysis) for at least 30 days before wave planning. Short snapshots miss monthly batch jobs and quarter-end dependencies.
- AI assistance is good at exactly three things here: extracting contract end dates and termination clauses from license documents, drafting dependency narratives from flow data for owner review, and flagging right-sizing candidates from utilization history. Owners still sign the dependency edges CSV; an LLM draft is an input, not evidence.
- Extend the right-sizing rule: collect 30 days of performance data per VM before disposition. ML-based sizing on 30 days beats nameplate sizing from vCenter on every wave we have costed.

## 3. Replication: agentless first, MGN where it fits

`docs/06_MIGRATION_AGENTS.md` describes the agent model. In 2027 the default order flips:

- Prefer **agentless replication** (AWS Transform / agentless MGN paths and storage-level replication) for the bulk estate: no guest agents to deploy, patch, or argue about with application owners.
- Keep the **MGN replication agent** for workloads where agentless is not supported or where continuous replication with tight cutover windows matters more than agent footprint.
- Make **test migration a formal wave gate**, not a courtesy: a workload enters a wave only after a test launch in an isolated subnet passed the validation plan, including application smoke tests.
- Keep the AD discipline from `docs/05_ACTIVE_DIRECTORY_DC.md` unchanged: cloud DCs promoted early, FSMO moves only in a deliberate window, never as part of a bulk VM wave.

## 4. Landing zone for AI workloads on AWS

The Control Tower baseline in `docs/03_LANDING_ZONE.md` needs an AI extension before the first AI workload lands, not after:

- Create a **dedicated AI workload account** (or OU) with its own SCPs, budget, and alarms. AI spend behaves differently from general compute spend and needs its own guardrails.
- Request **GPU quota early**: P and G family capacity, and capacity reservations where training is planned. Quota lead time is measured in weeks and is a Wave 0 item, on the critical path like Direct Connect.
- Model access pattern: **private endpoints only** for managed model services (Bedrock via PrivateLink), no public internet path from workload subnets. Log model calls (model ID, token counts, caller identity) to the central log archive from day one.
- Extend the tagging minimum in `docs/03_LANDING_ZONE.md` with two tags: `DataClass` (what the workload may send to a model) and `AIWorkload` (training, inference, RAG, none). Cost and audit reports split on these.
- Data placement rule: training and fine-tuning data lands in S3 with Object Lock and versioning where the data class requires it; vector stores are treated as production databases for backup and DR purposes.

## 5. Post-migration FinOps: the bill changes shape

`docs/11_COST_MODEL.md` bands still work for the migrated estate. Add three habits:

- **Savings Plans and reservations only after right-sizing stabilizes** (typically 60 to 90 days post wave). Committing on day one locks in the oversized shapes you just migrated.
- Track **cost per wave and per application** during the program, and tie the final wave payment milestone to decommission evidence, not to cutover alone.
- AI spend alarms are separate from compute alarms: token-based services can spike cost without any EC2 signal. Budget alerts on the AI account fire at 50, 80, and 100 percent, with a named human on each.

## What to change in your program plan this week

1. Add the VMware renewal date as a program milestone and re-plan waves backwards from it.
2. Start the 30-day dependency and performance collection now, even before the business case is final.
3. Add the AI account, GPU quota request, and model-call logging to the Wave 0 landing zone checklist.
4. Add `DataClass` and `AIWorkload` to the tagging standard.
5. Write the stay list down, price it, and get it signed.
