#!/usr/bin/env python3
"""Analyse authentication logs for brute-force patterns.
Usage: python log_analyzer.py <logfile>
Flags source IPs with many failed logins in a short window."""
import re, sys
from collections import Counter, defaultdict

FAILED = re.compile(r"Failed password.*from (\d+\.\d+\.\d+\.\d+)")
ACCEPTED = re.compile(r"Accepted password.*from (\d+\.\d+\.\d+\.\d+)")

def analyse(path, threshold=5):
    failed, accepted = Counter(), Counter()
    with open(path, errors="ignore") as f:
        for line in f:
            if m := FAILED.search(line):
                failed[m.group(1)] += 1
            elif m := ACCEPTED.search(line):
                accepted[m.group(1)] += 1
    print("Failed login attempts by source IP:")
    for ip, n in failed.most_common():
        flag = "  <-- possible brute force" if n >= threshold else ""
        print(f"  {ip}: {n}{flag}")
        if n >= threshold and accepted.get(ip):
            print(f"      WARNING: successful login from {ip} after {n} failures")
    print(f"\nTotal failed: {sum(failed.values())} | Total accepted: {sum(accepted.values())}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
    else:
        analyse(sys.argv[1])
