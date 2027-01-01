#!/usr/bin/env python3
"""AI 味检测器 · slop-check

不用大模型、不用 API Key，纯代码扫 HTML/CSS/JSX 里的「AI 味」：
紫粉渐变、emoji 图标、等权按钮、占位废话、低对比小字、重阴影、
缺毛玻璃控件层……每条规则对应 design-director 的一条铁律。

用法:
    python3 tools/slop-check.py <文件或目录> [...]
    python3 tools/slop-check.py page.html --json

退出码: 0 = 无 error 级问题; 1 = 有 error 级问题(适合进 CI / 交付闸门)。
"""
import json
import re
import sys
from pathlib import Path

# (id, 级别, 名称, 正则, 建议)
RULES = [
    ("S01", "error", "紫粉渐变", r"linear-gradient\([^)]*(#7b2ff7|#f107a3|purple|violet|fuchsia|magenta)[^)]*\)",
     "删渐变顶栏/渐变字；中性底 + 1 个品牌色，彩色只做衬底光晕"),
    ("S02", "error", "渐变字标题", r"background-clip\s*:\s*text",
     "标题用纯色大字，渐变字是 AI 味头号标志"),
    ("S03", "warn", "emoji 当图标", r"[💬🎵📕🛒🐧💰📺🏠⚙️👤🎉⭐]",
     "换实色图标/文字标 + 账号标注，emoji 只许出现在内容里"),
    ("S04", "error", "占位废话文案", r"(暂无数据|暂无更多|欢迎来到|快来下载体验|好评如潮|请输入要搜索)",
     "空状态给动作不给空白；大标题说结果不说欢迎"),
    ("S05", "warn", "重阴影卡片", r"box-shadow\s*:[^;]*(0\s+(8|1[0-9]|2[0-9])px\s+(2[0-9]|3[0-9])px)",
     "卡片用 1px 描边 + 极轻阴影；阴影只给浮动玻璃层"),
    ("S06", "warn", "全屏白转圈", r"(spinner|loading-mask|全屏加载)",
     "用对齐真实布局的骨架屏或局部 loading，<300ms 不闪"),
    ("S07", "error", "Dialog 当表单", r"<dialog[^>]*>[\s\S]{0,400}<(input|textarea|select)",
     "表单用全屏页或底部 Sheet，Dialog 只做短确认"),
    ("S08", "warn", "placeholder 当标签", r"<input[^>]*placeholder=[\"'][^\"']+[\"'](?![^>]*aria-label)",
     "字段要有常驻标签，placeholder 只放示例"),
    ("S09", "warn", "小字低对比", r"color\s*:\s*(#999|#aaa|#bbb|#ccc|lightgray|silver)\b",
     "正文对比度 ≥4.5:1；灰阶三级封顶，别用浅灰小字"),
    ("S10", "warn", "字号过小", r"font-size\s*:\s*(9|10|11)px",
     "正文 ≥13px，触控目标 ≥44pt"),
    ("S11", "warn", "高饱和多色抢戏", r"(#ff0000|#00ff00|#0000ff|#ff00ff|#00ffff)\b",
     "只留 1 个品牌色，其余中性灰阶"),
    ("S12", "error", "首启弹权限/评分", r"(requestPermission|评分|rate.?us)[\s\S]{0,120}(onload|DOMContentLoaded|mounted|useEffect\(\s*\(\)\s*=>\s*\{?\s*$)",
     "完成一次成功动作后再求权限，先 priming 再弹系统框"),
]

GLASS_HINT = re.compile(r"backdrop-filter\s*:\s*blur")
EXTS = {".html", ".htm", ".css", ".jsx", ".tsx", ".vue", ".js", ".ts"}


def check_file(path: Path):
    try:
        text = path.read_text(encoding="utf-8", errors="ignore")
    except OSError as e:
        return [{"file": str(path), "id": "IO", "level": "error",
                 "name": "读不了文件", "line": 0, "match": str(e), "fix": ""}]
    findings = []
    seen = set()
    lines = text.splitlines()
    for rid, level, name, pattern, fix in RULES:
        for m in re.finditer(pattern, text, re.I):
            line = text[:m.start()].count("\n") + 1
            if (rid, line) in seen:
                continue
            seen.add((rid, line))
            findings.append({
                "file": str(path), "id": rid, "level": level, "name": name,
                "line": line,
                "match": (lines[line - 1].strip()[:90] if line <= len(lines) else ""),
                "fix": fix,
            })
    # G01 缺毛玻璃：有导航/底栏语义却没有 backdrop-filter
    if re.search(r"(nav|tabbar|bottom-bar|底栏|导航)", text, re.I) and not GLASS_HINT.search(text):
        findings.append({
            "file": str(path), "id": "G01", "level": "warn",
            "name": "缺毛玻璃控件层", "line": 1, "match": "",
            "fix": "默认毛玻璃：彩色衬底 + 浮动玻璃顶栏/底栏（blur+saturate+高光边），内容实色；用户明示不要才关",
        })
    return findings


def main(argv):
    as_json = "--json" in argv
    targets = [a for a in argv if not a.startswith("--")]
    if not targets:
        print(__doc__)
        return 2
    files = []
    for t in targets:
        p = Path(t)
        if p.is_dir():
            files += [f for f in p.rglob("*") if f.suffix in EXTS]
        elif p.is_file():
            files.append(p)
    all_findings = []
    for f in files:
        all_findings += check_file(f)
    errors = [f for f in all_findings if f["level"] == "error"]
    if as_json:
        print(json.dumps({"files": len(files), "errors": len(errors),
                          "warnings": len(all_findings) - len(errors),
                          "findings": all_findings}, ensure_ascii=False, indent=2))
    else:
        for f in all_findings:
            mark = "✕" if f["level"] == "error" else "!"
            print(f"{mark} [{f['id']}] {f['name']}  {f['file']}:{f['line']}")
            if f["match"]:
                print(f"    {f['match']}")
            print(f"    → {f['fix']}")
        print(f"\n扫了 {len(files)} 个文件：{len(errors)} 个 error，"
              f"{len(all_findings) - len(errors)} 个 warn。"
              + ("AI 味过关 ✅" if not all_findings else "改完再扫一遍。"))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
