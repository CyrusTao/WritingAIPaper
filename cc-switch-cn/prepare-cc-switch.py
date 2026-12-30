#!/usr/bin/env python3
"""检查 WritingAIPaper 单一入口，默认只补齐缺失的目录和许可证链接。"""

import argparse
import os
from pathlib import Path
import re
import subprocess
import sys


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SKILL = HERE / "writing-ai-paper"
ENTRY = SKILL / "SKILL.md"
SOURCE = ROOT / "skills-CN"


def check_layout():
    if HERE.name != "cc-switch-cn" or not (ROOT / ".git").exists():
        sys.exit("请保留 Git 克隆中的 cc-switch-cn 目录及本脚本。")
    if SKILL.is_symlink() or ENTRY.is_symlink() or not ENTRY.is_file():
        sys.exit("请从 Git 恢复 cc-switch-cn/writing-ai-paper/SKILL.md。")
    if SOURCE.is_symlink() or not SOURCE.is_dir():
        sys.exit("请检查上游 skills-CN 目录。")
    if (ROOT / "LICENSE").is_symlink() or not (ROOT / "LICENSE").is_file():
        sys.exit("请检查仓库根目录的 LICENSE 文件。")
    config = subprocess.run(
        ["git", "config", "--bool", "--get", "core.symlinks"],
        cwd=ROOT, capture_output=True, text=True,
    )
    if config.returncode not in (0, 1):
        sys.exit(config.stderr.strip() or "无法读取 Git 配置。")
    if config.stdout.strip() == "false":
        sys.exit("Git 符号链接已禁用，请在支持符号链接的文件系统上重新克隆。")

    for folder, dirs, files in os.walk(ROOT, followlinks=False):
        if ".git" in dirs:
            dirs.remove(".git")
        path = Path(folder) / "SKILL.md"
        if "SKILL.md" in files and path != ENTRY:
            sys.exit(f"发现额外的技能入口 {path.relative_to(ROOT)}，请检查旧版或上游结构。")

    modules = {p.name for p in SOURCE.glob("*.md")
               if p.stem.lower() != "readme" and p.is_file() and not p.is_symlink()}
    if not modules:
        sys.exit("skills-CN 中没有找到中文模块。")
    text = ENTRY.read_text(encoding="utf-8")
    if not re.search(r"(?m)^name: writing-ai-paper$", text):
        sys.exit("主入口的 name 应为 writing-ai-paper。")
    indexed = set(re.findall(r"\]\(references/([^/()]+\.md)\)", text))
    if not indexed:
        sys.exit("请检查主入口中的模块索引。")
    if indexed - modules:
        sys.exit("以下指南已改名或移除，请更新 SKILL.md 中的索引：" + "、".join(sorted(indexed - modules)))
    if modules - indexed:
        print("以下新模块随目录一起安装，可补充到主入口的索引中：" + "、".join(sorted(modules - indexed)))
    return len(modules)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="只检查，不写入文件")
    args = parser.parse_args()
    count = check_layout()
    missing = []
    for link, src in [(SKILL / "references", SOURCE), (SKILL / "LICENSE", ROOT / "LICENSE")]:
        target = os.path.relpath(src, SKILL)
        if link.is_symlink() and os.readlink(link) == target:
            continue
        if link.is_symlink() or link.exists():
            sys.exit(f"存在其他文件或链接，未覆盖 {link.relative_to(ROOT)}。")
        missing.append((link, target))
    for link, target in missing:
        if not args.check:
            link.symlink_to(target, target_is_directory=(link.name == "references"))
        print(f"{'缺少' if args.check else '新增'} {link.relative_to(ROOT)} -> {target}")
    action = "缺少" if args.check else "新增"
    print(f"1 个技能入口，{count} 个中文模块，{action} {len(missing)} 个链接。")
    return 1 if args.check and missing else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except OSError as error:
        sys.exit(f"操作失败，请检查 Git 和文件权限。{error}")
