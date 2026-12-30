#!/usr/bin/env python3
"""Lite: which AI crawlers does a site's robots.txt allow?
Usage: check_robots_ai.py example.com
Exit 2 if any search-role crawler is blocked."""
import sys, urllib.request

BOTS = {
    "OAI-SearchBot": "search", "ChatGPT-User": "search",
    "PerplexityBot": "search", "Claude-SearchBot": "search",
    "GPTBot": "training", "ClaudeBot": "training",
    "Google-Extended": "training", "CCBot": "training",
}

def parse(body):
    groups, agents = {}, []
    for line in body.splitlines():
        line = line.split("#")[0].strip()
        if not line or ":" not in line: continue
        k, v = [s.strip() for s in line.split(":", 1)]
        k = k.lower()
        if k == "user-agent":
            agents = [v]
        elif k in ("allow", "disallow") and agents:
            for a in agents: groups.setdefault(a.lower(), []).append((k, v))
    return groups

def blocked(groups, bot):
    for agent in (bot.lower(), "*"):
        rules = groups.get(agent, [])
        dis = [v for k, v in rules if k == "disallow" and v == "/"]
        allow = [v for k, v in rules if k == "allow" and v == "/"]
        if dis and not allow: return True
        if rules: return False
    return False

def main():
    if len(sys.argv) < 2:
        print(__doc__); return 1
    site = sys.argv[1]
    if not site.startswith("http"): site = "https://" + site
    try:
        req = urllib.request.Request(site.rstrip("/") + "/robots.txt",
                                     headers={"User-Agent": "ai-visibility-check-lite"})
        body = urllib.request.urlopen(req, timeout=10).read().decode("utf-8", "ignore")
        groups = parse(body)
    except Exception as e:
        print(f"robots.txt unreadable ({e}) — default allow-all"); groups = {}
    bad = 0
    for bot, role in BOTS.items():
        b = blocked(groups, bot)
        if b and role == "search": bad += 1
        print(f"{'BLOCK' if b else 'allow':6} {bot:20} [{role}]" +
              ("  <-- removes you from AI answers" if b and role == "search" else ""))
    return 2 if bad else 0

if __name__ == "__main__":
    sys.exit(main())
