#!/usr/bin/env python3
"""CircuitDepot validator: manifest, SPDX license, duplicate, gate count. No deps."""
import json, re, sys, pathlib, hashlib
ROOT=pathlib.Path(__file__).resolve().parent.parent
ALLOWED={"MIT","Apache-2.0","BSD-2-Clause","BSD-3-Clause","MPL-2.0","CC0-1.0","ISC","Unlicense"}
REVIEW={"GPL-3.0-only","GPL-2.0-only","LGPL-3.0-only","AGPL-3.0-only"}
REQ=["schemaVersion","id","name","version","title","description","category","author","license","interface","gates","verification"]
def gates_ok(g):
    if isinstance(g,int): return g>=1
    if isinstance(g,str):
        m=re.match(r'^(\d+)[–-](\d+)$',g)
        return bool(m) and 1<=int(m.group(1))<=int(m.group(2))
    return False
def validate(paths=None):
    files=paths or sorted((ROOT/"packages").glob("*/*/manifest.json"))
    errors=[]; seen={}
    for f in files:
        f=pathlib.Path(f)
        try: m=json.loads(f.read_text())
        except Exception as e: errors.append(f"{f}: invalid JSON {e}"); continue
        for k in REQ:
            if k not in m or m[k] in ("",None): errors.append(f"{f}: missing {k}")
        if m.get("schemaVersion")!="1.0": errors.append(f"{f}: schemaVersion must be 1.0")
        if not re.match(r'^[a-z0-9]+(-[a-z0-9]+)*$',str(m.get("id",""))): errors.append(f"{f}: id not kebab-case")
        if not re.match(r'^\d+\.\d+\.\d+(-ref)?$',str(m.get("version",""))): errors.append(f"{f}: version not semver")
        # path must match id/version (immutable layout)
        if f.parent.name!=str(m.get("version")) or f.parent.parent.name!=str(m.get("id")):
            errors.append(f"{f}: path must be packages/<id>/<version>/manifest.json")
        for loc in ("title","description"):
            v=m.get(loc) or {}
            if not v.get("en") or not v.get("zh"): errors.append(f"{f}: {loc}.en and {loc}.zh required")
        lic=m.get("license","")
        if m.get("referenceOnly"):
            if not str(lic).startswith("Reference listing"): errors.append(f"{f}: referenceOnly license must start 'Reference listing'")
        elif lic in REVIEW:
            errors.append(f"{f}: license {lic} requires manual review")
        elif lic not in ALLOWED:
            errors.append(f"{f}: license '{lic}' not allowed SPDX (allowed: {sorted(ALLOWED)})")
        elif not (f.parent/"LICENSE").exists():
            errors.append(f"{f}: LICENSE file required for {lic}")
        if not gates_ok(m.get("gates")): errors.append(f"{f}: gates must be int>=1 or range like 37-42, got {m.get('gates')!r}")
        lvl=(m.get("verification") or {}).get("level")
        if not isinstance(lvl,int) or not 0<=lvl<=4: errors.append(f"{f}: verification.level must be 0-4")
        iface=m.get("interface") or {}
        if not isinstance(iface.get("inputs"),list) or not isinstance(iface.get("outputs"),list) or not iface.get("outputs"):
            errors.append(f"{f}: interface.inputs/outputs lists required, outputs non-empty")
        nl=m.get("netlist")
        if nl and nl.get("hex") and nl.get("sha256"):
            try:
                h=hashlib.sha256(bytes.fromhex(nl["hex"])).hexdigest()
                if h!=nl["sha256"]: errors.append(f"{f}: netlist sha256 mismatch")
            except Exception as e: errors.append(f"{f}: netlist hex invalid {e}")
        key=(m.get("id"),m.get("version"))
        if key in seen: errors.append(f"{f}: duplicate package {key} also in {seen[key]}")
        seen[key]=f
        for dep in m.get("dependencies") or []:
            depid=dep.get("id") if isinstance(dep,dict) else dep
            if depid==m.get("id"): errors.append(f"{f}: self-dependency")
    return errors, len(files)
if __name__=="__main__":
    errs,n=validate(sys.argv[1:] or None)
    if errs:
        print(f"FAIL {len(errs)} error(s) in {n} manifest(s)"); [print(" -",e) for e in errs]; sys.exit(1)
    print(f"PASS {n} manifest(s) valid")
