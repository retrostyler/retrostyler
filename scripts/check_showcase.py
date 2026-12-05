"""Validate local references and project evidence in the static showcase."""
from html.parser import HTMLParser
from pathlib import Path
import re

root=Path(__file__).resolve().parents[1]
class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links=[]
        self.ids=set()
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        for key in ("href","src"):
            if key in attrs: self.links.append(attrs[key])
        if "id" in attrs:
            assert attrs["id"] not in self.ids
            self.ids.add(attrs["id"])

p=Page()
p.feed((root/"docs/index.html").read_text(encoding="utf-8"))
for link in p.links:
    if link.startswith("https://"): continue
    if link.startswith("#"):
        assert link[1:] in p.ids, link
    else:
        assert (root/"docs"/link).is_file(), link
for name in ("README.md","SHOWCASE.md"):
    text=(root/name).read_text(encoding="utf-8")
    for target in re.findall(r"\]\(([^)]+)\)",text):
        if target.startswith(("https://","http://","#")): continue
        assert (root/target).exists(), target
assert sum("/actions/runs/" in link for link in p.links)==4
assert "321" in (root/"docs/index.html").read_text()
print("Showcase local references and four CI evidence links verified")
