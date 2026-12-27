#!/usr/bin/env python3
"""Simple TCP port scanner for authorised lab use only.
Usage: python port_scanner.py <host> [start_port] [end_port]
Only scan systems you own or have permission to test."""
import socket, sys
from concurrent.futures import ThreadPoolExecutor

def check(host, port):
    s = socket.socket()
    s.settimeout(0.5)
    try:
        if s.connect_ex((host, port)) == 0:
            try:
                banner = s.recv(1024).decode(errors="ignore").strip()
            except OSError:
                banner = ""
            return port, banner
    finally:
        s.close()
    return None

def main():
    if len(sys.argv) < 2:
        print(__doc__); return
    host = sys.argv[1]
    start = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    end = int(sys.argv[3]) if len(sys.argv) > 3 else 1024
    ip = socket.gethostbyname(host)
    print(f"Scanning {host} ({ip}) ports {start}-{end}")
    with ThreadPoolExecutor(max_workers=100) as ex:
        for result in ex.map(lambda p: check(ip, p), range(start, end + 1)):
            if result:
                port, banner = result
                print(f"  {port}/tcp open" + (f"  {banner[:80]}" if banner else ""))

if __name__ == "__main__":
    main()
