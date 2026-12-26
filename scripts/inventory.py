#!/usr/bin/env python3
"""只读盘点技能：自研 + 系统，健康体检，输出 Markdown。零网络、不写文件。
用法: inventory.py [--json]"""
import json, os, re, sys
from pathlib import Path

ROOTS = [("自研", Path.home()/"workspace/custom-skills"), ("系统", Path("/opt/muse/skills"))]

def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---", text, re.S)
    fm = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1); fm[k.strip()] = v.strip()
    return fm

def scan():
    out = []
    for kind, root in ROOTS:
        if not root.exists(): continue
        for d in sorted(root.iterdir()):
            sk = d/"SKILL.md"
            if not d.is_dir() or not sk.exists(): continue
            text = sk.read_text(encoding="utf-8", errors="ignore")
            fm = frontmatter(text)
            files = [p for p in d.rglob("*") if p.is_file()]
            issues = []
            title = re.search(r"^# (.+)", text, re.M)
            if not fm.get("name") and not title: issues.append("缺标题")
            if not fm.get("description") and len(text.split("\n\n")[1] if "\n\n" in text else "") < 30: issues.append("缺简介")
            if len(text) < 500: issues.append("正文过短")
            if len(text) > 20000: issues.append("正文过长占上下文")
            scripts = [p.name for p in files if p.suffix in (".py", ".mjs", ".js", ".sh")]
            out.append({"kind": kind, "dir": d.name, "name": fm.get("name", d.name).strip(chr(34)),
                        "desc": (fm.get("description") or "")[:60],
                        "chars": len(text), "files": len(files), "scripts": scripts,
                        "issues": issues})
    names = {}
    for s in out: names.setdefault(s["name"], []).append(s["dir"])
    for s in out:
        if len(names[s["name"]]) > 1: s["issues"].append("同名冲突:"+",".join(names[s["name"]]))
    return out

def main():
    skills = scan()
    if "--json" in sys.argv:
        print(json.dumps(skills, ensure_ascii=False, indent=2)); return
    for kind in ("自研", "系统"):
        group = [s for s in skills if s["kind"] == kind]
        print(f"\n## {kind}技能 {len(group)} 个")
        for s in group:
            flag = " ⚠" + ";".join(s["issues"]) if s["issues"] else ""
            print(f"- {s['name']}（{s['chars']}字，{s['files']}文件{flag}）{s['desc']}")
    bad = [s for s in skills if s["issues"]]
    print(f"\n合计 {len(skills)} 个，有问题 {len(bad)} 个")

if __name__ == "__main__":
    main()
