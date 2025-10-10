# Split Tunneling Notes

- Allowed corporate subnets (example): 10.10.10.0/24 (Faculty), 10.10.50.0/24 (Servers).
- Block known VPN/P2P apps on egress to reduce exfiltration paths.
- During incidents, disable split-tunnel and push full-tunnel via group-policy.
