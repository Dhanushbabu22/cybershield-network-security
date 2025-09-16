# PART 2 — Secure Hybrid Access Architecture

## Goal
Enable remote faculty to access internal services securely while keeping internal apps off the public internet.

## Chosen Approach
- **Remote Access VPN (SSL/IPsec) on ASA or IOS** for faculty.
- **Zero Trust checks**: MFA (TOTP), device posture (optional), role-based authorization.
- **Split tunneling**: Only college subnets go through VPN; internet goes direct to reduce load.

## Authentication Flow
1. User connects to VPN gateway.
2. Auth via RADIUS (backed by LDAP/AD) + MFA.
3. Post-auth, dynamic ACL/group-policy assigns access to specific app VLANs.
4. Logging to SIEM; anomalous access triggers alert.

## Fallback
- Backup RADIUS node; local admin accounts for emergency.
- Full-tunnel policy can be switched on during incidents.
