# 09 - Network engineer runbook

## Build order

1. CIDR plan (no overlap)  
2. Hub network + firewall/NVA  
3. Tunnels / DX  
4. DNS hybrid  
5. Routes + failover test  
6. Packet capture on first AD authentication failures  

## Failover test

- Shut down primary tunnel; confirm secondary  
- Measure failover seconds  
- Document for CAB  

## Performance

- Baseline latency on-prem <-> cloud  
- SMB and SQL chatty apps may need redesign or placement groups  
