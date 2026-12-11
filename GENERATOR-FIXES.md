# Generator fixes needed on the website
1. License: SPDX allowlist select, never default missing license to MIT; error on garbage.
2. Gate count: integer >=1 (or range), error on 0/negative/blank instead of silent pass.
3. Inputs/outputs/state: explicit errors, no silent clamping.
4. Duplicate id+version check against the 17 listed packages.
5. Output must match schema/manifest.schema.json exactly; label skeleton honestly until hex/sha256/description/author filled.
6. Download bundle: manifest.json (exact name) + README.md + README.zh-CN.md + LICENSE in packages/<id>/<version>/.
7. CTA scrolls to generator panel itself and focuses first field (mobile).
8. Category/state consistency warning (stateful + 0 state bits).
