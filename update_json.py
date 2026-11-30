"""Parse rankings.txt -> levels.json (sorted by rank). Bad lines are skipped with a warning."""
import json, re, sys

KEYS = re.compile(r"\b(Rank|Name|Creator|TPS|CPS|Length|ID):", re.I)

def parse_line(line):
    parts = KEYS.split(line.strip())  # ['', 'Rank', '1 ', 'Name', 'X ', ...]
    data = {parts[i].lower(): parts[i + 1].strip() for i in range(1, len(parts) - 1, 2)}
    if not data.get("rank", "").isdigit() or not data.get("name"):
        return None
    out = {"rank": int(data["rank"]), "name": data["name"],
           "creator": data.get("creator", "Unknown"), "tps": data.get("tps", "?"),
           "cps": data.get("cps", "?"), "length": data.get("length", "?")}
    if data.get("id"):
        out["id"] = data["id"]
    return out

levels = []
with open("rankings.txt", encoding="utf-8") as f:
    for n, line in enumerate(f, 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        level = parse_line(line)
        if level:
            levels.append(level)
        else:
            print(f"Skipped line {n}: {line.strip()}", file=sys.stderr)

levels.sort(key=lambda l: l["rank"])
with open("levels.json", "w", encoding="utf-8") as f:
    json.dump(levels, f, indent=2, ensure_ascii=False)
    f.write("\n")
print(f"Wrote {len(levels)} levels")
