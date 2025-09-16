"""
Policy Simulator
----------------
Simulates PART 3 decisions for (user_group, time, category/app).

Run:
  python policy_simulator.py
"""
from datetime import time

CLASS_START = time(9,0)
CLASS_END   = time(17,0)

def in_class_hours(t):
    return (t >= CLASS_START and t <= CLASS_END)

def decide(user_group:str, t:time, category:str=None, app:str=None):
    ug = user_group.lower()
    if ug == "faculty":
        if app in {"bittorrent"}:
            return "DENY (illegal/P2P)"
        if category == "streaming":
            return "ALLOW (throttled)"
        return "ALLOW"
    if ug == "students":
        if app in {"bittorrent","openvpn","psiphon","wireguard"}:
            return "DENY (P2P/VPN)"
        if in_class_hours(t) and category in {"social_media","streaming","gaming"}:
            return "DENY (class hours policy)"
        if category in {"malware","phishing","botnets","cryptomining"}:
            return "DENY (security)"
        return "ALLOW"
    if ug == "guests":
        if category in {"malware","phishing","botnets","cryptomining"}:
            return "DENY (security)"
        return "ALLOW (internet only; LAN blocked)"
    return "UNKNOWN USER GROUP"

if __name__ == "__main__":
    tests = [
        ("students", time(10,30), "social_media", None),
        ("students", time(20,15), "social_media", None),
        ("students", time(14, 0), None, "bittorrent"),
        ("faculty",  time(14, 0), "streaming", None),
        ("guests",   time(12, 0), "education", None),
    ]
    for ug,t,c,app in tests:
        print(ug, t, c, app, "=>", decide(ug,t,c,app))
