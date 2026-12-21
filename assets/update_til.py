"""Puts the 5 newest notes from SMAWAHID/til between the til markers in README.md."""
import re, urllib.request
from pathlib import Path

SRC = "https://raw.githubusercontent.com/SMAWAHID/til/main/README.md"
text = urllib.request.urlopen(SRC, timeout=20).read().decode("utf-8")
items = re.findall(r"^- \[(.+?)\]\((\S+?\.md)\) - (\d{4}-\d{2}-\d{2})$", text, re.M)
items.sort(key=lambda i: i[2], reverse=True)
lines = [f"- [{t}](https://github.com/SMAWAHID/til/blob/main/{p}) <sub>{d}</sub>" for t, p, d in items[:5]]
readme = Path(__file__).parent.parent / "README.md"
old = readme.read_text(encoding="utf-8")
new = re.sub(r"(<!-- til starts -->).*?(<!-- til ends -->)", lambda m: m[1] + "\n" + "\n".join(lines) + "\n" + m[2], old, flags=re.S)
if not lines:
    raise SystemExit("no notes parsed; README left unchanged")
readme.write_text(new, encoding="utf-8")
