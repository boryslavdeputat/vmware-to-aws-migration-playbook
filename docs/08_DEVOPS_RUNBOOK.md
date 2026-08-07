# 08 - DevOps / Platform runbook

## Platform responsibilities

- Landing zone pipelines (Terraform/Bicep/Policy)  
- Golden images / launch templates  
- Observability (metrics, logs, traces)  
- Secrets (no secrets in AMIs)  
- CI/CD runner path after migration  
- Automate validation scripts in this repo  

## Pipeline suggestion

```text
inventory.csv -> wave_planner.py -> ticket per wave ->
agent health gate -> test launch -> prod cutover ->
validate_cutover.py -> hypercare dashboard
```

## Infrastructure as code

- Store VPC/VNet, SG/NSG, IAM/RBAC as code  
- Tag every migrated resource with Wave ID  
- Drift detection weekly  
