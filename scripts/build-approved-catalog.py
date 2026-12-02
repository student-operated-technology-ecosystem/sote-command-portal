import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "knowledge" / "approved"
domains = {"F1 Race Control", "ACE Operations", "Technician Field Guide", "SOTE Infrastructure (public-safe)"}
items = []
for p in sorted(root.glob("KA-*.md")):
    text = p.read_text(encoding="utf-8")
    def meta(key):
        m = re.search(r"^\*\*" + re.escape(key) + r":\*\*[^\S\r\n]*(.+)$", text, re.M)
        return m.group(1).strip() if m else ""
    domain = meta("Domain")
    expected = "Fictional simulation" if domain == "F1 Race Control" else "Public-safe reference"
    if not re.fullmatch(r"KA-[a-zA-Z0-9-]{8,80}\.md", p.name) or meta("ID") != p.stem or meta("Status") != "Approved" or domain not in domains or meta("Environment") != expected:
        raise SystemExit(f"Invalid publication metadata: {p.name}")
    items.append({"type": "file", "name": p.name})
(root / "catalog.json").write_text(json.dumps(items, indent=2) + "\n", encoding="utf-8")
