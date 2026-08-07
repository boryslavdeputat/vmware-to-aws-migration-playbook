# 11 - Cost model


### Illustrative monthly cost bands (US regions, on-demand-ish, NOT a quote)

| Item | Small (50 VMs) | Mid (250 VMs) | Large (1000 VMs) |
|------|----------------|---------------|------------------|
| Compute (mixed m6i/r6i) | $4k-9k | $20k-45k | $80k-180k |
| EBS gp3 storage | $0.8k-2k | $4k-10k | $15k-40k |
| Data transfer / DX | $0.5k-2k | $2k-8k | $8k-25k |
| MGN replication (during project) | $0.5k-1.5k | $2k-6k | $8k-20k |
| FSx / shared files | $0.3k-1k | $1k-4k | $4k-15k |
| Observability (CW, logs) | $0.2k-0.8k | $1k-3k | $3k-10k |
| Support (Business) | ~$100+ or 10% | higher tier | Enterprise |

**One-time project costs:** partner/SI fees, dual-run (on-prem + cloud) for 1-3 months, training, DX install.
Use [AWS Pricing Calculator](https://calculator.aws/) and your EDP discount.


## Rightsizing rule

After 14-30 days in cloud, rightsize using actual CPU/RAM/disk metrics - on-prem peak allocations are often 2x overprovisioned.

## Scripts

`python3 scripts/cost_sketch.py --inventory out/inventory.csv --cloud aws`
