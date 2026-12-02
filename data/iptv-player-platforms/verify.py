"""Checks iptv-player-platforms.json. Usage: python verify.py [--links]"""
import json, sys, urllib.request
from pathlib import Path

STATUSES = {"yes", "no", "unverified", "in testing"}
data = json.loads((Path(__file__).parent / "iptv-player-platforms.json").read_text(encoding="utf-8"))
ids = [p["id"] for p in data["platforms"]]
errors, urls = [], set()
for player in data["players"]:
    for pid in ids:
        cell = player["cells"].get(pid)
        if cell is None:
            errors.append(f"{player['name']}: missing {pid}")
        elif cell["status"] not in STATUSES:
            errors.append(f"{player['name']} / {pid}: bad status {cell['status']!r}")
        elif cell["source"]:
            urls.add(cell["source"])
if "--links" in sys.argv:
    for url in sorted(urls):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            code = urllib.request.urlopen(req, timeout=20).status
        except Exception as e:
            code = getattr(e, "code", type(e).__name__)
        if code != 200:
            errors.append(f"{url}: {code}")
print(f"{len(data['players'])} players, {len(ids)} platforms, {len(urls)} source URLs")
print("\n".join(errors) or "OK")
sys.exit(1 if errors else 0)
