# 06 - Migration tooling and agents

## Service

**AWS Application Migration Service (MGN)**

## Agent / appliance

AWS Replication Agent (MGN) installed inside each guest OS (Windows/Linux)


### Install AWS MGN replication agent (Windows example)

1. In AWS Console open **Application Migration Service** in the target region.
2. Create **Replication settings** template: staging subnet, instance type for replication servers, EBS encryption.
3. Download Windows agent installer from MGN console (or generate install command).
4. On source VM (as Administrator):

```powershell
# Example pattern - use the exact command from your MGN console
# It includes region and activation key unique to your account
.\aws-replication-installer-init.exe --region us-east-1 --aws-access-key-id AKIA... --aws-secret-access-key ... 
# Prefer temporary credentials or SSM; never commit keys to git
```

5. Confirm agent shows **Healthy** and initial sync progresses in MGN console.
6. Configure **Launch template**: instance type, subnet, SG, IAM instance profile (SSM), EBS type gp3 encrypted.
7. Run **Test** instance in isolated subnet before any production cutover.


## Common agent prerequisites

- Outbound HTTPS to AWS endpoints (proxy exceptions as needed)  
- Correct time on source VMs  
- Free disk for snapshots/change tracking  
- Anti-virus exclusions per vendor guidance  
- Local admin for install  
- No blocked UEFI Secure Boot issues for Gen2/UEFI VMs  

## What NOT to use as primary migration

- Manual export/import for hundreds of VMs (too slow, error-prone)  
- VMware native replica alone  
- Cold copy without cutover plan  
