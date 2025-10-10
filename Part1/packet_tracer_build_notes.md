# Packet Tracer Build Notes (Part 1)

1. Place: 1x Edge Router (ISR), 1x ASA (optional), 1x L3 switch (Core), multiple L2 access switches, APs.
2. Create VLANs: 10 Faculty, 20 Student, 30 Lab, 40 Admin, 50 Server, 60 Guest.
3. Assign SVI IPs as in `ios_edge_router.cfg`. Enable routing.
4. Apply ACLs to control inter-VLAN access and guest egress.
5. Add servers: DNS/DHCP (10.10.50.11), RADIUS/LDAP (10.10.50.15), Web/Portal (10.10.50.10).
6. Configure WLAN SSIDs: Faculty (WPA2-Enterprise 802.1X via RADIUS), Student (WPA2-PSK + client isolation), Guest (Captive Portal or PSK + ACL).
7. Test reachability and blocked paths (ping, HTTP). Capture with PT simulation mode for report screenshots.
