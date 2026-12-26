# Skill Inventory（技能盘点）

盘点已装技能、健康体检。只读、零网络、不改任何技能文件。

## 用法
`python3 scripts/inventory.py [--json]`
- 扫自研 `~/workspace/custom-skills/` 与系统 `/opt/muse/skills/`。
- 查：缺标题/简介、正文过短/过长、同名冲突。
- 新增/删除技能后、同步仓库前、用户问「我有哪些技能」时跑一遍。
- 自研技能有问题当场修；系统技能只报告不改。
