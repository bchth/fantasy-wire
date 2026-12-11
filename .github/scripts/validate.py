#!/usr/bin/env python3
"""Structural checks for the fantasy-wire skill.

Runs in CI and locally: python .github/scripts/validate.py
Exits non-zero on the first category of failure, printing every problem found.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MD_FILES = sorted(p for p in ROOT.rglob("*.md") if ".git" not in p.parts)

problems = []


def fail(msg):
    problems.append(msg)


def slug(heading: str) -> str:
    """Approximate GitHub's heading anchor: drop punctuation, spaces become hyphens."""
    text = heading.strip().lower()
    kept = [ch for ch in text if ch.isalnum() or ch in "- "]
    return "".join(kept).replace(" ", "-")


def anchors_in(path: Path) -> set:
    out = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^(#{1,6})\s+(.*)$", line)
        if m:
            out.add(slug(m.group(2)))
    return out


def check_frontmatter():
    path = ROOT / "SKILL.md"
    if not path.exists():
        fail("SKILL.md 不存在")
        return
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        fail("SKILL.md 缺少 frontmatter")
        return
    end = text.find("\n---\n", 4)
    if end == -1:
        fail("SKILL.md frontmatter 未闭合")
        return
    body = text[4:end]
    keys = [ln.split(":", 1)[0].strip() for ln in body.splitlines() if ln.strip()]
    if set(keys) != {"name", "description"}:
        fail(f"frontmatter 只能有 name 和 description，当前为 {keys}")
    rest = text[end + 5:].lstrip("\n")
    if not rest.startswith("# "):
        fail("SKILL.md 缺少一级标题")
    if "display_name" in body:
        fail("frontmatter 含 display_name，违反跨客户端通用原则")
    m = re.search(r"^description:\s*(.+)$", body, re.M)
    if m:
        desc = m.group(1).strip()
        if len(desc) > 1024:
            fail(f"description 过长：{len(desc)} 字符")


def check_vendor_words():
    targets = [ROOT / "SKILL.md"] + list((ROOT / "references").glob("*.md"))
    banned = ["豆包", "doubao", "Doubao"]
    for p in targets:
        if not p.exists():
            continue
        text = p.read_text(encoding="utf-8")
        for word in banned:
            if word in text:
                fail(f"{p.name} 含厂商词「{word}」")


def check_fences():
    for p in MD_FILES:
        n = len(re.findall(r"^```", p.read_text(encoding="utf-8"), re.M))
        if n % 2:
            fail(f"{p.name} 的代码围栏不成对（{n} 个 ```）")


def check_links():
    for p in MD_FILES:
        text = p.read_text(encoding="utf-8")
        for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", text):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            if target.startswith("#"):
                if target[1:] not in anchors_in(p):
                    fail(f"{p.name} 锚点无效：{target}")
                continue
            file_part, _, anchor = target.partition("#")
            dest = (p.parent / file_part).resolve()
            if not dest.exists():
                fail(f"{p.name} 链接目标不存在：{target}")
            elif anchor and dest.suffix == ".md" and anchor not in anchors_in(dest):
                fail(f"{p.name} 锚点无效：{target}")


def check_versions():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    m = re.search(r"当前版本：v(\d+\.\d+\.\d+)", readme)
    if not m:
        fail("README.md 未声明「当前版本：vX.Y.Z」")
        return
    version = m.group(1)

    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    top = re.search(r"^## v(\d+\.\d+\.\d+)", changelog, re.M)
    if not top:
        fail("CHANGELOG.md 缺少版本小节")
    elif top.group(1) != version:
        fail(f"版本不一致：README v{version}，CHANGELOG v{top.group(1)}")

    en = (ROOT / "README.en.md").read_text(encoding="utf-8")
    if re.search(r"v\d+\.\d+\.\d+", en):
        fail("README.en.md 出现具体版本号，版本应只在 README.md 声明")


def check_line_budget():
    lines = len((ROOT / "SKILL.md").read_text(encoding="utf-8").splitlines())
    if lines > 140:
        fail(f"SKILL.md 行数 {lines} 超过 140，考虑把细节移到 references/")


def main():
    check_frontmatter()
    check_vendor_words()
    check_fences()
    check_links()
    check_versions()
    check_line_budget()

    if problems:
        print("校验失败：")
        for p in problems:
            print(f"  - {p}")
        return 1
    print(f"校验通过：{len(MD_FILES)} 个 Markdown 文件")
    return 0


if __name__ == "__main__":
    sys.exit(main())