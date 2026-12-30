# 用 CC Switch 安装和更新 WritingAIPaper 中文技能

这个 Fork 让 CC Switch 能单独安装、更新 [WritingAIPaper 的中文技能](../skills-CN/)。例如，只想做论文预审时，可以单独安装 [ai-paper-review](../skills-CN/ai-paper-review.md)，也可以按需增加 [novelty-check](../skills-CN/novelty-check.md) 和 [experiment-audit](../skills-CN/experiment-audit.md)。

**平时只需两步。** 在 GitHub 同步 Fork，然后到 CC Switch 更新已安装的技能。只要上游沿用原来的文件名和目录，就不用运行 Python，也不用重新打包 ZIP。

| 遇到的情况 | 要做什么 |
| --- | --- |
| 第一次使用，或换了一台电脑 | 在 CC Switch 添加 `CyrusTao/WritingAIPaper`，分支选 `main` |
| 作者修改了已有中文技能 | 在 GitHub 点 `Sync fork → Update branch`，然后在 CC Switch 检查更新 |
| 作者新增中文技能 | 同步 Fork，在本地拉取最新提交，运行脚本，提交并推送新增链接，再刷新仓库 |
| 作者改名或删除了技能 | 用 `--check` 找出失效的目录，核对后手动处理 |
| 作者只改了手册、README 或英文版 | 中文技能内容没变，通常不会显示可更新 |

## 为什么要保留这个目录

[上游仓库](https://github.com/hzwer/WritingAIPaper)将每个技能存成一个 Markdown 文件。CC Switch 扫描技能时查找名为 `SKILL.md` 的入口。直接添加上游仓库时，即使添加成功，也可能找不到任何可安装技能。

本 Fork 保留上游目录，用 Git 相对符号链接给每个中文技能提供独立入口。以论文预审为例，下面的路径都从仓库根目录开始。

```text
skills-CN/ai-paper-review.md                上游维护的中文原文
cc-switch-cn/ai-paper-review/
├── SKILL.md -> ../../skills-CN/ai-paper-review.md
└── LICENSE  -> ../../LICENSE
```

作者修改原文后，链接仍指向同一个文件。CC Switch 读取链接指向的实际内容，比较每个技能目录的内容变化。中英文版使用相同的技能名，所以这里只生成中文入口。

**不要直接编辑链接里的正文。** 在本地打开 `cc-switch-cn/ai-paper-review/SKILL.md` 并保存，可能同时改动上游原文。需要个人定制时，建议另存为不同名称的本地技能，避免下次更新覆盖修改。

## 首次安装

1. 确认 [Fork 的 main 分支](https://github.com/CyrusTao/WritingAIPaper/tree/main/cc-switch-cn)已经包含本目录。只在本地提交过的改动，需要先在仓库根目录运行 `git push origin main`。
2. 打开 CC Switch 的「Skills → ⋯ → 仓库管理」，添加 `CyrusTao/WritingAIPaper`，分支填 `main`。若你又 Fork 了一份，请换成自己的仓库名。
3. 在「添加 Skill → 仓库」里刷新仓库，搜索 `ai-paper-review` 等技能，按需安装，再为 Claude Code 或 Codex 启用。
4. 在「已安装」里核对来源。若同名技能之前通过 ZIP 导入，来源可能显示为「本地」。先备份个人修改，再改用本 Fork 的版本，才能跟随仓库更新。

## 日常同步

1. 打开 [CyrusTao/WritingAIPaper](https://github.com/CyrusTao/WritingAIPaper)，选择 `main`，点击 `Sync fork → Update branch`。若提示冲突，合并时保留本目录和首页的指南链接。不要选 `Discard commits`，否则可能丢掉 Fork 的改动。
2. 打开 CC Switch「已安装」，点「检查更新」后选择要更新的技能。也可以勾选几个技能直接点「更新」，CC Switch 会先检查再更新。

GitHub 上的同步只改变远端 Fork，电脑里的技能不会自动更新。日常更新已安装的技能用「检查更新」，查找新技能用「刷新仓库」。只有维护链接时才需要更新本地 Git 克隆。

## 新增、改名或删除技能时怎样维护

[prepare-cc-switch.py](prepare-cc-switch.py) 随本目录一起保存。运行时需要 Git、Python 3 和支持符号链接的文件系统。脚本只用 Python 标准库，不联网，不自动删除、覆盖、提交或推送文件。

先在 GitHub 同步 Fork，再进入本地克隆的根目录。用 `git status` 确认当前分支是 `main`，如有未提交的个人改动，请先妥善保存。

```bash
git status --short --branch
git pull --ff-only origin main
python3 cc-switch-cn/prepare-cc-switch.py --check
```

看到「缺少 0 个链接，0 个目录待核对」就可以结束。`--check` 只检查，发现问题时退出码为 1。若缺少链接，执行下面的命令补齐，再核对改动。

```bash
python3 cc-switch-cn/prepare-cc-switch.py
python3 cc-switch-cn/prepare-cc-switch.py --check
git status --short --untracked-files=all -- cc-switch-cn
```

- **新增技能**会生成一对 `SKILL.md` 和 `LICENSE` 链接。重复运行时，正确的链接会保留。
- **改名或删除**会留下待核对的旧目录。对照 [skills-CN](../skills-CN/) 核实原文件确已消失，并确认旧目录里没有个人文件，再用 `git rm -r -- cc-switch-cn/旧技能名` 移除对应目录。把“旧技能名”换成实际目录名，随后重新运行检查。
- **提示格式变化或文件冲突**时，先检查原文件的 `name`、`description` 和链接目标。若上游改用了新的目录结构，先调整脚本再继续。

检查通过且有改动时，只提交本目录。检查暂存摘要，新增的符号链接应显示为 `120000`。

```bash
git add -- cc-switch-cn
git diff --cached --summary -- cc-switch-cn
git commit -m "Sync CC Switch entries for Chinese skills" -- cc-switch-cn
git push origin main
```

推送完成后回到 CC Switch 刷新仓库。如果仍然找不到新技能，核对仓库名、分支和远端链接。可在本地运行 `git ls-tree HEAD cc-switch-cn/ai-paper-review/SKILL.md`，确认输出以 `120000` 开头。把相对路径粘贴到普通文本文件中无法创建 Git 符号链接。

## 参考

- [GitHub 官方的 Fork 同步步骤](https://docs.github.com/zh/pull-requests/how-tos/work-with-forks/syncing-a-fork)
- [CC Switch 4.0.65 的仓库管理与技能更新说明](https://github.com/farion1231/cc-switch/blob/v4.0.65/docs/user-manual/zh/3-extensions/3.3-skills.md#技能更新)
- CC Switch 4.0.65 的[技能发现逻辑](https://github.com/farion1231/cc-switch/blob/v4.0.65/src-tauri/src/services/skill/discovery.rs#L553-L576)和[解压时的链接处理](https://github.com/farion1231/cc-switch/blob/v4.0.65/src-tauri/src/services/skill/backup.rs#L315-L405)
