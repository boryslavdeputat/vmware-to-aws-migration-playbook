# 02 - Discovery


### VMware inventory sources

- vCenter inventory export (VMs, clusters, datastores, port groups)
- RVTools or PowerCLI: `Get-VM`, `Get-HardDisk`, `Get-NetworkAdapter`
- Script pattern in this repo: `scripts/Export-VMwareInventory.ps1`
- Note: VMware Tools versions; snapshots; RDM/ indep disks


## Minimum fields per VM

Name, host/cluster, OS, vCPU, RAM, disks, NIC/VLAN, owner, criticality (1-5), dependencies, license, disposition (rehost/rebuild/retire), target wave.

## Dependency rules

- Never move an app server before its database **unless** dual-write/CDC is designed  
- Identity (AD/DNS) is Wave 0/1 foundation  
- Shared file servers need explicit path (FSx/Azure Files or rebuild)  

## Output artifacts

- `inventory.csv`  
- Dependency edges CSV  
- License register  
- Network CIDR map (must not overlap cloud)  
