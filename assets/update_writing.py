"""Puts the 3 newest articles from the website's RSS feed between the writing markers in README.md.

Only links on https://mawahid.vercel.app/writing/ are accepted, and titles are escaped,
so a bad feed can't inject markup or point the profile somewhere else.
"""
import html, re, time, urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from pathlib import Path

FEED = "https://mawahid.vercel.app/writing/rss.xml"
PREFIX = "https://mawahid.vercel.app/writing/"

def fetch():
    req = urllib.request.Request(FEED, headers={"User-Agent": "profile-readme-updater"})
    return urllib.request.urlopen(req, timeout=20).read()

# The site caches the feed for an hour and serves the old copy to the first request after
# that, while it rebuilds. Ask once to wake it, wait, then read the fresh copy.
fetch()
time.sleep(20)
root = ET.fromstring(fetch())
items = []
for it in root.iter("item"):
    title, link, date = (it.findtext(k, "").strip() for k in ("title", "link", "pubDate"))
    if not (title and re.fullmatch(re.escape(PREFIX) + r"[a-z0-9-]+", link) and date):
        continue
    d = parsedate_to_datetime(date)
    safe = html.escape(title, quote=False).replace("[", "&#91;").replace("]", "&#93;")
    items.append((d, f"- [{safe}]({link}) <sub>{d:%Y-%m-%d}</sub>"))
if not items:
    raise SystemExit("no articles parsed; README left unchanged")
items.sort(key=lambda i: i[0], reverse=True)
lines = [line for _, line in items[:3]] + [f"- <sub>[all writing →](https://mawahid.vercel.app/writing) · [RSS]({FEED})</sub>"]
readme = Path(__file__).parent.parent / "README.md"
old = readme.read_text(encoding="utf-8")
if "<!-- writing starts -->" not in old:
    raise SystemExit("writing markers missing from README.md")
new = re.sub(r"(<!-- writing starts -->).*?(<!-- writing ends -->)", lambda m: m[1] + "\n" + "\n".join(lines) + "\n" + m[2], old, flags=re.S)
readme.write_text(new, encoding="utf-8")
