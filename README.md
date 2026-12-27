# Python Security Tools

A collection of hands-on security tools written in Python, built to practise the fundamentals behind vulnerability assessment and SOC detection work.

## Tools

### Port Scanner (`port_scanner.py`)
Multi-threaded TCP port scanner with service banner grabbing.
```bash
python port_scanner.py 192.168.1.10 1 1024
```
Only scan systems you own or have permission to test.

### Log Analyser (`log_analyzer.py`)
Parses authentication logs, counts failed logins per source IP, flags possible brute-force attacks and warns when a successful login follows repeated failures — the same pattern detected in my Cloud SOC lab.
```bash
python log_analyzer.py /var/log/auth.log
```

### Password Strength Checker (`password_checker.py`)
Estimates password entropy, rates strength and warns about common passwords, short length, repeats and keyboard sequences. Input is hidden.
```bash
python password_checker.py
```

## Skills demonstrated
Python, socket programming, log analysis, brute-force detection, password security, CLI tool design.
