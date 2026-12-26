# skill-inventory

只读盘点 AI Agent 已装技能并做健康体检：零网络请求、不修改任何文件。

## 用法

```bash
python3 scripts/inventory.py          # Markdown 报告
python3 scripts/inventory.py --json   # JSON
```

默认扫描：
- 自研技能 `~/workspace/custom-skills/`
- 系统技能 `/opt/muse/skills/`

体检项：缺标题、缺简介、正文过短、过长占上下文、同名冲突。

适合：技能装多了记不清、同步技能仓库前体检、排查技能冲突。

## 作为 Muse 技能

把 `SKILL.md` 与 `scripts/` 放进技能目录即可，见 [SKILL.md](SKILL.md)。

MIT License.
