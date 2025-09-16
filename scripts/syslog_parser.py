# Simple Syslog Parser to count denies and auth failures
import re, sys
from collections import Counter

deny_re = re.compile(r"deny|DENY|blocked|DROP")
auth_fail_re = re.compile(r"Failed password|AUTH_FAIL|login failed", re.I)

denies = Counter()
authfails = Counter()

for line in sys.stdin:
    if deny_re.search(line):
        user = re.search(r"user=(\w+)", line)
        key = user.group(1) if user else "unknown"
        denies[key]+=1
    if auth_fail_re.search(line):
        ip = re.search(r"src=(\d+\.\d+\.\d+\.\d+)", line)
        key = ip.group(1) if ip else "unknown"
        authfails[key]+=1

print("Denied counts by user:", dict(denies))
print("Auth failures by src IP:", dict(authfails))
