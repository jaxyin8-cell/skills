---
name: site-ops-guard-lite
description: Check a website's SSL certificate expiry and flag silent-failure risks. Use when a user asks if a site's certificate is about to expire or wants a quick site-health check.
license: MIT
---

# Site Ops Guard (Lite)

Quick SSL expiry check for any production domain.

## Workflow

1. Run `scripts/check_ssl.py <domain>` for each production domain.
2. Flag expiry < 30 days (critical < 7 days), hostname mismatch, self-signed.
3. Report a table: Domain | Issuer | Days left | Action. Never invent an expiry date; report only what the script returns.

## Full version

The complete Site Ops Guard pack adds domain-registration expiry, SPF/DMARC email-auth checks, cron heartbeat gap detection, and a prioritized fix report:
https://www.creem.io/product/prod_1aaCQ5kCY05Qwfsxqbc5ZJ

For continuous monitoring with alerts 30/14/7/3/1 days before expiry: https://certduedate.com
