# 00 - Executive overview (VMware -> AWS)

## Why companies migrate

- Hardware refresh / datacenter lease end  
- Elastic capacity and global regions  
- Security baseline and managed services  
- Exit aging VMware stack  

## Business outcomes to track

| KPI | Example target |
|-----|----------------|
| Apps migrated | 100% in-scope by date |
| Unplanned downtime per wave | < agreed minutes |
| Dual-run months | <= 3 |
| DR tested | 1 successful failover drill |
| Cost vs model | within +/-15% after rightsizing |

## Decision gates (management)

1. **Fund landing zone + support plan**  
2. **Approve identity design** (AD in cloud is a board-level risk if wrong)  
3. **Approve pilot success criteria**  
4. **CAB for each production wave**  
5. **Approve decommission** of on-prem cluster  

## What leadership must fund

- AWS support tier (Business/Enterprise or Azure ProDirect+)  
- Network circuit (Direct Connect) if scale requires  
- People: migration factory (PM, sysadmin, network, AD, app owners)  
- Dual-run budget  
- Partner/SI if internal capacity is insufficient  

## Communication cadence

- Weekly steering (30 min): risk, cost, schedule  
- Wave CAB: GO/NO-GO  
- Incident bridge during cutovers  
