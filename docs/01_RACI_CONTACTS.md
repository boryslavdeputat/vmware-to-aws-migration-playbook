# 01 - RACI and AWS contacts

## RACI (simplified)

| Activity | Exec sponsor | PMO | Sysadmin | Network | DevOps | Security | App owner |
|----------|--------------|-----|----------|---------|--------|----------|-----------|
| Budget / vendor | A | C | I | I | I | C | I |
| Inventory | I | A | R | C | C | C | C |
| Landing zone | I | A | C | C | R | C | I |
| Tunnels / DX-ER | I | A | C | R | C | C | I |
| AD / DC design | I | A | R | C | C | A/C | C |
| Agent install | I | C | R | I | C | C | C |
| Wave cutover | A | A | R | C | R | C | A |
| Decommission | A | A | R | C | C | C | C |

R = Responsible, A = Accountable, C = Consulted, I = Informed


### Who to contact on the AWS side

| Need | Who / where | How |
|------|-------------|-----|
| New account / billing | AWS Account Manager or **AWS Support Center** | https://console.aws.amazon.com/support |
| Architecture review | **AWS Solutions Architect** (via AM or Partner) | Ask for "Migration Acceleration Program (MAP)" intro |
| Enterprise support | TAM (Technical Account Manager) if Enterprise Support | Support console -> Account and billing / TAM channel |
| Direct Connect | AWS Direct Connect partners + AWS Console DX | Order LOA-CFA via DX console; carrier cross-connect |
| MGN issues | AWS Support (Business/Enterprise recommended) | Case type: Technical -> Application Migration Service |
| Credits / MAP funding | AWS Partner or AM | MAP 2.0 assessment + migration plan submission |
| Marketplace / ISV | AWS Marketplace support | For licensed appliances |

**Practical tip for management:** open **Business Support** (or Enterprise) **before** pilot cutovers - response times matter during freezes.


## Internal escalation tree (fill in)

| Role | Name | Phone | Backup |
|------|------|-------|--------|
| Executive sponsor | | | |
| Migration PMO | | | |
| AD owner | | | |
| Network on-call | | | |
| AWS Account Manager | | | |
| Partner lead | | | |
