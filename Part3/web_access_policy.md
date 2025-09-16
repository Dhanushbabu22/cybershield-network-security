# PART 3 — Web Access Policy

## Intent
Promote academic use while limiting distractions and high-risk traffic.

## User Groups & Time Windows
- Students (Class Hours: 09:00–17:00 Mon–Fri)
- Students (Off Hours)
- Faculty (All Hours)
- Guests (All Hours)

## Rules (Natural Language)
- Students (Class Hours): Block social media, streaming, gaming, torrents, and unauthorized VPNs; allow education, research, LMS.
- Students (Off Hours): Allow social media; still block torrents and illegal sites.
- Faculty: Allow all except illegal/malware; throttle streaming to preserve bandwidth.
- Guests: Allow HTTP/HTTPS only; block LAN access and high-risk categories.

## Enforcement
- Primary: **DNS filtering** categories (OpenDNS/Cloudflare Gateway).
- Secondary: **L7 firewall** app control for P2P/VPN apps.
- Optional Proxy: Explicit proxy for policy-by-user when directory auth is available.

## Logging & Response
- Log denied domains, categories, and user IDs to SIEM.
- Alert on repeated circumvention (>=5 blocks in 10 minutes).
- Escalation: Notify IT + Department for persistent abuse.
