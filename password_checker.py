#!/usr/bin/env python3
"""Password strength checker: entropy estimate + common-pattern warnings.
Usage: python password_checker.py  (prompts, input hidden)"""
import getpass, math, re

COMMON = {"password", "123456", "qwerty", "letmein", "admin", "welcome"}

def strength(pw):
    pool = 0
    if re.search(r"[a-z]", pw): pool += 26
    if re.search(r"[A-Z]", pw): pool += 26
    if re.search(r"\d", pw): pool += 10
    if re.search(r"[^A-Za-z0-9]", pw): pool += 32
    entropy = len(pw) * math.log2(pool) if pool else 0
    warnings = []
    if pw.lower() in COMMON: warnings.append("This is a commonly used password")
    if len(pw) < 12: warnings.append("Use at least 12 characters")
    if re.search(r"(.)\1\1", pw): warnings.append("Avoid repeated characters")
    if re.search(r"123|abc|qwerty", pw.lower()): warnings.append("Avoid keyboard sequences")
    label = "Weak" if entropy < 40 else "Fair" if entropy < 60 else "Strong" if entropy < 80 else "Very strong"
    return entropy, label, warnings

if __name__ == "__main__":
    pw = getpass.getpass("Enter password to check: ")
    e, label, w = strength(pw)
    print(f"Entropy: ~{e:.0f} bits | Strength: {label}")
    for x in w: print(" -", x)
