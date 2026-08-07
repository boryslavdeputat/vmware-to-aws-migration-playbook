# 05 - Active Directory and Domain Controllers (critical)

AD failures during cloud migration cause **company-wide** outages. Treat this workstream as Tier-0.

## Strategy options

Option A: domain controllers on EC2 in isolated VPC. Option B: AWS Managed Microsoft AD. Option C: AD Connector + on-prem residual (temporary).

### Recommended pattern for most enterprises (dual-run)

1. Build **two new DCs** in cloud (separate AZs / availability zones) in a dedicated identity subnet.  
2. Promote as additional domain controllers in the **existing domain** (not a new forest unless redesigning).  
3. Ensure **Sites and Services** has a cloud site with correct subnets.  
4. Sync intervals and bridgehead servers reviewed.  
5. Move **FSMO roles** only after cloud DCs are healthy and after a deliberate change window.  
6. Keep at least one on-prem DC until almost all members are cloud-side (or until RODC strategy decided).  
7. Decommission old DCs with metadata cleanup.

## Step-by-step (sysadmin)

### A. Prepare

- [ ] Forest/domain functional levels known  
- [ ] Healthy replication: `repadmin /showrepl`, `dcdiag`  
- [ ] Time sync strategy (NTP) documented  
- [ ] DNS AD-integrated zones inventory  
- [ ] Privileged accounts in tiered model (no daily Domain Admin use)  

### B. Cloud network for DCs

- Dedicated subnet(s), NSG/SG: allow only required AD ports from member subnets  
- No public IP on DCs  
- Backup route to on-prem via tunnel  

### C. Build DC VMs

- Size: start with 4 vCPU / 16 GB for medium estates (scale as needed)  
- Disks: OS + separate for NTDS/SYSVOL if policy requires  
- Static private IP  
- Join temporary workgroup path: install AD DS role -> promote  

### Windows promote sketch

```powershell
Install-WindowsFeature AD-Domain-Services -IncludeManagementTools
# Then promote with Install-ADDSDomainController (existing domain)
# Use secure credential prompts; do not hardcode passwords
```

### D. DNS during dual-run

- Members in cloud: primary DNS = cloud DCs, secondary = on-prem DCs  
- Members on-prem: keep existing, add cloud DC once stable  
- Conditional forwarders for cloud private zones as designed  

### E. Entra ID / Azure AD Connect (if hybrid identity)

- Do not install Connect on a DC if avoidable - use member server  
- Document staging mode for config changes  
- SSO / PTA / PHS choice signed by Security  

### F. Validation checklist

- [ ] `dcdiag` clean on new DCs  
- [ ] Replication both directions < threshold  
- [ ] SYSVOL/Netlogon shared  
- [ ] GPO applied to test OU  
- [ ] Time skew < 5 minutes  
- [ ] LDAPS works if required  
- [ ] Backup of System State / cloud snapshot policy  

### G. FSMO move (later)

```powershell
# Example after validation - plan change window
Move-ADDirectoryServerOperationMasterRole -Identity "CLOUD-DC01" -OperationMasterRole SchemaMaster,DomainNamingMaster,PDCEmulator,RIDMaster,InfrastructureMaster
```

### H. Rollback identity

If cloud DC promotion damages replication: isolate cloud site, seize roles only with AD expert, restore from backup - **have this runbook reviewed before go-live**.
