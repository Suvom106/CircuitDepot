# CircuitDepot / 电路仓库

CircuitDepot：可复用 TapeOut 电路的开放注册表。

不要每个电路都从零开始。找到电路，在模拟器里试用，通过 REF 复用 — 证据可查。

**Find → Try → Reuse。** 11 个 CC0 可复用包 + 6 个参考列表，链上检查或穷举测试。通过 GitHub PR 发布你的包。

[English](README.md)

## 浏览
打开 `index.html`（GitHub Pages）或阅读 `index.json`。17 个种子包：11 个穷举测试，6 个链上检查（参考列表）。

## 发布包（GitHub PR 模型）
1. Fork 本仓库。
2. 添加 `packages/<your-id>/<version>/manifest.json` + `README.md` + `README.zh-CN.md` + `LICENSE`（从 `templates/` 复制）。
3. 本地运行 `python3 scripts/validate.py` 和 `python3 scripts/build_index.py`。
4. 提交 Pull Request。CI 验证清单、SPDX 许可证、重复、门数、网表哈希。
5. 维护者合并后，包出现在 `index.json` 和网站上。

规则：版本不可变（不要编辑已发布版本；发布新版本），撤回不删除，许可证必须是允许的 SPDX id，参考列表必须注明。

Built by @Zexo_hype
