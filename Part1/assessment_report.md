# PART 1 — Security Assessment Report

## Scope
Campus core (Layer-3 distribution), access switches (wired), WLAN (APs/Controller or autonomous APs), Internet edge (router/ASA), DMZ, server VLANs (LDAP/RADIUS, DNS/DHCP, web, DB), endpoints (faculty, student, guest).

## Current Topology Summary
- Edge Router/Firewall -> Core L3 Switch -> Access L2 Switches -> Endpoints
- WLAN SSIDs: Faculty, Students, Guests (WPA2/WPA3-Enterprise for Faculty, WPA2-PSK for Students/Guests in baseline)
- Servers: Auth (RADIUS/LDAP), DNS/DHCP, Web (in DMZ), File/Research
- Observed controls: Basic ACLs at edge, NAT/PAT, default VLAN usage on some access ports

## Key Risks (Attack Surface)
1. **Flat VLANs enabling lateral movement** across student/faculty labs.
2. **Weak AP settings** (no client isolation on student SSID; open mDNS across VLANs).
3. **Unrestricted management plane** (SSH/HTTPS from any VLAN to network devices).
4. **Legacy services** (Telnet/SNMPv2c enabled on some devices).
5. **Missing MFA** for admin and VPN accounts.
6. **Limited logging/monitoring**; no central SIEM; logs overwritten on device rollover.
7. **Over-permissive ACLs** between VLANs; DNS recursion open to all VLANs.
8. **No egress filtering**; torrents/proxy/VPN apps allowed from student networks.

## Recommendations (Budget-Conscious)
- **VLAN segmentation by role** (Faculty, Students, Labs, Admin, Servers, DMZ, Guest).
- **Inter-VLAN ACLs** (default deny; allow only app ports).
- **Mgmt plane isolation**: out-of-band mgmt or mgmt VLAN with jump host; restrict SSH/HTTPS to IT IPs.
- **Turn off Telnet/SNMPv2c**, use SSH/SNMPv3.
- **WLAN hardening**: Client isolation on student SSID, 802.1X for faculty (WPA2-Enterprise), captive portal for Guest.
- **MFA** for admin and remote access users.
- **Central syslog (SIEM-lite)** with alerts for auth failures, port scans, IDS/IPS hits.
- **Egress filtering** and L7 blocking for P2P, unauthorized VPNs.
- **Regular patching** and config backups; version control for network configs.

## Prioritized Roadmap
1. Segmentation + ACLs (high impact/low cost)
2. Mgmt plane lockdown (SSH keys, IP restrictions)
3. Wi‑Fi hardening (802.1X + guest isolation)
4. Logging/SIEM baseline and alerting
5. Egress and content controls (DNS/L7)
6. MFA rollout for admins and faculty VPN
