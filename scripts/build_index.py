#!/usr/bin/env python3
import json,pathlib,sys
ROOT=pathlib.Path(__file__).resolve().parent.parent
pkgs=[]
for f in sorted((ROOT/"packages").glob("*/*/manifest.json")):
    m=json.loads(f.read_text())
    pkgs.append({"id":m["id"],"version":m["version"],"title":m["title"],"category":m["category"],"level":m["verification"]["level"],"license":m["license"],"referenceOnly":bool(m.get("referenceOnly")),"path":str(f.relative_to(ROOT))})
out=json.dumps({"schemaVersion":"1.0","count":len(pkgs),"packages":pkgs},ensure_ascii=False,indent=2)+"\n"
if "--check" in sys.argv:
    if (ROOT/"index.json").read_text()!=out: print("index.json stale; run scripts/build_index.py"); sys.exit(1)
    print("index.json current")
else:
    (ROOT/"index.json").write_text(out); print(f"wrote index.json ({len(pkgs)})")
