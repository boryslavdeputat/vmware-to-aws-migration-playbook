# 07 - System administrator runbook

## Daily during migration factory

1. Check replication health dashboard (AWS MGN)  
2. Clear failed agents; reinstall where needed  
3. Patch freezes: honor wave calendar  
4. Maintain inventory CSV as source of truth  

## Per-VM ready checklist

- [ ] Owner + criticality filled  
- [ ] Disk cleanup (temp, old logs)  
- [ ] No broken snapshot chain  
- [ ] Windows activation path known  
- [ ] Linux cloud-init/ssh keys plan  
- [ ] Local accounts documented  
- [ ] Agent healthy  

## After launch in cloud

- [ ] Networking: correct subnet/SG  
- [ ] Domain secure channel OK (`nltest /sc_verify:`)  
- [ ] Time sync  
- [ ] Disk letters / mount points  
- [ ] Services auto-start  
- [ ] Backup agent / policy  
- [ ] Monitoring endpoint  
