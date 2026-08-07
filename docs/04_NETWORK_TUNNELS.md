# 04 - Network tunnels and hybrid connectivity

## Primary design

AWS Direct Connect (preferred) or dual Site-to-Site VPN into Transit Gateway / Virtual Private Gateway

Secondary: VPN tunnels: IPsec, two tunnels per connection for HA


### Network tunnels (AWS)

#### Path A - Dual Site-to-Site VPN (fast start)

1. Create **Customer Gateway** (your public IP / firewall).
2. Create **Virtual Private Gateway** or attach to **Transit Gateway**.
3. Create **VPN Connection** - download configuration for your firewall (Cisco, Fortinet, Palo Alto, pfSense, etc.).
4. Configure **two IPsec tunnels** (AWS provides two endpoints for HA).
5. Phase 1: AES256, SHA2, DH14+ ; Phase 2: ESP AES256. Match AWS sample config.
6. Advertise on-prem prefixes via BGP (preferred) or static routes.
7. On AWS: route tables for private subnets -> TGW/VGW for on-prem CIDRs.
8. Test: ICMP + TCP 445/88/389/636 from cloud to on-prem DC and reverse (carefully).

#### Path B - Direct Connect (production scale)

1. Choose DX partner / colocation; request connection (1G/10G/100G).
2. Create DX Gateway + private VIF to TGW or VGW.
3. LOA-CFA, cross-connect, BGP sessions.
4. Keep VPN as backup path during and after migration.

#### DNS hybrid

- Route 53 **Resolver inbound/outbound endpoints**.
- Conditional forwarders: on-prem DNS <-> Route 53 for private zones.


## Firewall ports (typical for AD + management)

| Port | Use |
|------|-----|
| 53 TCP/UDP | DNS |
| 88 | Kerberos |
| 135, 49152-65535 | RPC (constrain if possible) |
| 389/636 | LDAP/LDAPS |
| 445 | SMB (prefer private only) |
| 3389 / 22 | RDP/SSH - **prefer bastion/SSM/Bastion, not public** |
| 443 | Agent / API egress to AWS |

## Anti-overlap rule

If on-prem `10.0.0.0/8` collides with cloud defaults, **renumber or NAT carefully** before wave 1. Overlapping CIDRs are the #1 hybrid failure mode.
