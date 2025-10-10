## L7 Firewall Examples (Pseudocode)
rule 100: match app == 'bittorrent' action=deny log
rule 110: match app in ['ultrasurf','psiphon','openvpn'] action=deny log
rule 120: match user.group == 'students' and time in class_hours and category in ['social_media','streaming'] action=deny log
rule 200: match user.group == 'faculty' and category == 'streaming' action=allow rate-limit 4Mbps log
