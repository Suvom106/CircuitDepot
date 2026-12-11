# CircuitDepot / 电路仓库

CircuitDepot: an open registry of reusable TapeOut circuits.

Don't build every circuit from scratch. Find a circuit, try it in the simulator, reuse it by REF — with evidence you can check.

**Find → Try → Reuse.** 11 CC0 reusable packages + 6 reference listings, checked on-chain or exhaustively tested. Publish your own package by GitHub PR.

[中文说明](README.zh-CN.md)

## Browse
Open `index.html` (GitHub Pages) or read `index.json`. 11 CC0 reusable + 6 reference listings.

## Publish a package (GitHub PR model)
1. Fork this repo.
2. Add `packages/<your-id>/<version>/manifest.json` + `README.md` + `README.zh-CN.md` + `LICENSE` (copy from `templates/`).
3. Run `python3 scripts/validate.py` and `python3 scripts/build_index.py` locally.
4. Open a pull request. CI validates manifest, SPDX license, duplicates, gate count, netlist hash.
5. Maintainer merges; the package appears in `index.json` and on the site.

Rules: versions are immutable (never edit a published version; publish a new one), yank never delete, license must be an allowed SPDX id, reference-only listings must say so.

## Verification levels
L0 listed · L1 simulated · L2 exhaustive · L3 on-chain referenced · L4 on-chain evaluated. Evidence, not a safety guarantee.

Built by @Zexo_hype
