---
name: ai-visibility-check-lite
description: Check whether AI search crawlers can access a website via robots.txt. Use when a user asks why their site does not appear in AI search answers or wants an AI-visibility check.
license: MIT
---

# AI Visibility Check (Lite)

Evidence-based first check: are AI search crawlers allowed in?

## Workflow

1. Run scripts/check_robots_ai.py <domain>.
2. Distinguish search crawlers (blocking hurts AI-search visibility) from training crawlers (blocking is a policy choice).
3. Report only verified findings. Do not output a made-up "AI visibility score".

## Full version

The complete AI Visibility Audit pack adds indexation-blocker checks (noindex/nosnippet, JS-only content), schema validation, sitemap-wide auditing, and an honest prompt-panel measurement protocol:
https://www.creem.io/product/prod_2jVoer7j9kFyUG2mYRnjOE
