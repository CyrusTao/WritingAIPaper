#!/usr/bin/env python3
"""为本 Fork 的中文技能维护 CC Switch 入口。用法见同目录 README.md。"""

import argparse
import os
from pathlib import Path
import re
import subprocess
import sys


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SOURCE = ROOT / "skills-CN"
LICENSE = ROOT / "LICENSE"


def validate_source(md):
    """只接受当前上游的单文件格式，避免误把普通说明文档当作技能。"""
    if md.is_symlink() or not md.is_file() or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", md.stem):
        sys.exit(f"请检查源文件名或类型：{md}")
    text = md.read_text(encoding="utf-8-sig")
    header, separator, _ = text.partition("\n---\n")
    if not separator or not header.startswith("---\n"):
        sys.exit(f"{md.name} 缺少完整的 Markdown 元数据，请检查上游格式。")
    name = re.search(r"(?m)^name:[ \t]*(.+)$", header)
    if not name or name.group(1).strip().strip("\"'") != md.stem:
        sys.exit(f"{md.name} 的 name 应与文件名去掉 .md 后一致，请检查上游格式。")
    if not re.search(r"(?m)^description:[ \t]*\S", header):
        sys.exit(f"{md.name} 缺少 description，请检查上游格式。")


def plan_links():
    if HERE.name != "cc-switch-cn" or not (ROOT / ".git").exists():
        sys.exit("请在 WritingAIPaper 的 Git 克隆中保留 cc-switch-cn 目录及本脚本。")
    if SOURCE.is_symlink() or not SOURCE.is_dir() or LICENSE.is_symlink() or not LICENSE.is_file():
        sys.exit("请检查仓库根目录下的 skills-CN 目录和 LICENSE 文件。")
    config = subprocess.run(
        ["git", "config", "--bool", "--get", "core.symlinks"],
        cwd=ROOT, capture_output=True, text=True,
    )
    if config.returncode not in (0, 1):
        sys.exit(config.stderr.strip() or "无法读取 Git 配置。")
    if config.stdout.strip() == "false":
        sys.exit("Git 符号链接已禁用。请在支持符号链接的文件系统上重新克隆仓库。")

    names = set()
    missing = []
    for md in sorted(SOURCE.glob("*.md")):
        if md.stem.lower() == "readme":
            continue
        validate_source(md)
        names.add(md.stem)
        folder = HERE / md.stem
        if folder.is_symlink() or (folder.exists() and not folder.is_dir()):
            sys.exit(f"目录冲突，未写入文件：{folder}")
        for link, src in [(folder / "SKILL.md", md), (folder / "LICENSE", LICENSE)]:
            target = os.path.relpath(src, folder)
            if link.is_symlink() and os.readlink(link) == target:
                continue
            if link.is_symlink() or link.exists():
                sys.exit(f"已存在不同的文件或链接，未覆盖：{link}")
            missing.append((link, target))

    if not names:
        sys.exit("未找到中文技能，请检查上游目录结构。")
    stale = sorted(p for p in HERE.iterdir()
                   if p.name not in names and p.name != "__pycache__"
                   and (p.is_dir() or p.is_symlink()))
    return len(names), missing, stale


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="只检查链接，不写入文件")
    args = parser.parse_args()
    count, missing, stale = plan_links()
    for link, target in missing:
        if not args.check:
            link.parent.mkdir(exist_ok=True)
            link.symlink_to(target)
        print(f"{'缺少' if args.check else '新增'} {link.relative_to(ROOT)} -> {target}")
    for path in stale:
        print(f"请核对上游是否改名或删除了该技能，已保留 {path.relative_to(ROOT)}")
    action = "缺少" if args.check else "新增"
    print(f"共 {count} 个中文技能，{action} {len(missing)} 个链接，{len(stale)} 个目录待核对。")
    if missing and not args.check:
        print("请用 git status --short -- cc-switch-cn 检查改动，确认后提交并推送。")
    return 1 if stale or (args.check and missing) else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except OSError as error:
        sys.exit(f"操作失败，请检查 Git 和文件权限。{error}")
