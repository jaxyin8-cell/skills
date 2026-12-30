#!/usr/bin/env python3
"""Print SSL certificate expiry for a domain. Usage: check_ssl.py example.com"""
import socket, ssl, sys
from datetime import datetime, timezone

def main(domain):
    ctx = ssl.create_default_context()
    with socket.create_connection((domain, 443), timeout=10) as sock:
        with ctx.wrap_socket(sock, server_hostname=domain) as tls:
            cert = tls.getpeercert()
    exp = datetime.strptime(cert["notAfter"], "%b %d %H:%M:%S %Y %Z").replace(tzinfo=timezone.utc)
    days = (exp - datetime.now(timezone.utc)).days
    issuer = dict(x[0] for x in cert.get("issuer", ())).get("organizationName", "unknown")
    print(f"{domain}: expires {exp.date()} ({days} days left), issuer {issuer}")
    if days < 7: print("CRITICAL: renew now")
    elif days < 30: print("WARNING: renew within 30 days")

if __name__ == "__main__":
    main(sys.argv[1])
