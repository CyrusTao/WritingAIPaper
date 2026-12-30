# WritingAIPaper 中文技能

在 CC Switch 里安装一次 **`writing-ai-paper`**，就能使用从论文精读、选题、实验到审稿回复的全部中文模块。整套技能共用一个启用开关和一个更新入口。每次执行任务时，助手按需读取相关指南。

| 想做什么 | 操作 |
| --- | --- |
| 安装或换电脑 | 添加 `CyrusTao/WritingAIPaper` 的 `main` 分支，安装 `writing-ai-paper` |
| 只用某个模块 | 在对话里说「用 WritingAIPaper 的 novelty-check 核查这项贡献的创新性」 |
| 查看全部模块 | 打开[模块索引](writing-ai-paper/SKILL.md)，或让助手列出已安装版的模块 |
| 同步作者的修改和新增模块 | GitHub 同步 Fork，再到 CC Switch 更新 `writing-ai-paper` |

## 首次安装和旧版迁移

1. 打开 CC Switch 的「Skills → ⋯ → 仓库管理」，添加 `CyrusTao/WritingAIPaper`，分支选 `main`。已添加过的仓库可以直接刷新。
2. 到「添加 Skill → 仓库」中点击「刷新仓库」，按来源筛选本 Fork，搜索并安装 `writing-ai-paper`。根据需要为 Claude Code、Codex 等应用启用。
3. 打开新会话，试试「用 WritingAIPaper 列出可用模块，告诉我审查实验数字和评估论文贡献各用哪个」。对应模块应为 `experiment-audit` 和 `ai-paper-review`。

**从旧版迁移时**，新入口会单独安装，之前装过的独立技能不会自动合并。先确认新版可用，再到「已安装」按来源筛选本 Fork，停用不再需要的旧项。卸载前备份个人改动。其他仓库里的同名技能可以保留，例如独立的引用核查工具。

如果列表仍显示十几项，先看当前页面。「仓库」展示远端可安装项，请检查 [GitHub 上的 main 分支](https://github.com/CyrusTao/WritingAIPaper/tree/main/cc-switch-cn) 是否已包含 `writing-ai-paper/`，再刷新仓库。「已安装」展示本机已有项目，旧版单项需要自行停用或卸载。

## 怎样指定任务

可以描述目标，也可以直接点名模块。以下是三种常见的调用方式。

- **独立预审**　用 WritingAIPaper 的 ai-paper-review 评阅这篇论文，重点判断贡献是否成立。只给评审意见，保留原稿。
- **证据核查**　用 WritingAIPaper 检查表 3 能否支持摘要里的结论。请指出每处证据的位置，并标出仍需补充的材料。
- **组合任务**　用 WritingAIPaper 先做 novelty-check，再用 ai-paper-review 评估最接近的工作对论文贡献有什么影响。

在 Codex 中也可以输入 `$writing-ai-paper` 后接任务。如果任务只需一个模块，可以在请求中限定使用范围。各模块没有单独的开关，CC Switch 对整套技能统一启停和更新。

## 日常更新

1. 打开 [CyrusTao/WritingAIPaper](https://github.com/CyrusTao/WritingAIPaper) 的 `main` 分支，点击 `Sync fork → Update branch`。如果出现冲突，保留本目录和仓库首页的指南链接。避免选择 `Discard commits`，以免丢失 Fork 的改动。
2. 在 CC Switch「已安装」中勾选 `writing-ai-paper`，点「更新」。也可以先点「检查更新」查看可更新项。

GitHub 同步只改变远端 Fork。CC Switch 下次检查时会比较整套技能的文件内容。只改仓库首页或英文版时，中文技能通常不会提示更新。

## 为什么只保留一个 SKILL.md

[上游](https://github.com/hzwer/WritingAIPaper)把每个中文模块放在 [skills-CN/](../skills-CN/) 下的一个 Markdown 文件里。早期适配给每个模块单独建了 `SKILL.md`，CC Switch 因此列出许多独立项目。现在由一个[主入口](writing-ai-paper/SKILL.md)根据任务选择指南，仓库结构如下。

```text
skills-CN/                         上游的中文模块原文
cc-switch-cn/
├── README.md                      本指南
├── prepare-cc-switch.py           维护检查工具
└── writing-ai-paper/              CC Switch 安装这个目录
    ├── SKILL.md                   主入口与模块索引
    ├── agents/openai.yaml         Codex 显示信息
    ├── references -> ../../skills-CN
    └── LICENSE -> ../../LICENSE
```

`references` 是指向整个中文目录的 Git 相对符号链接。CC Switch 解压仓库时把链接目标复制到技能目录中，安装后的每个模块都可以直接读取。作者新增中文文件也会随目录更新，无需逐个创建链接。新模块尚未写入索引时，可以直接报出文件名，或让助手列出可用模块。

在本地 Git 克隆中，编辑 `references/` 里的文件会改动上游原文。要调整模块的选择规则，请修改 `writing-ai-paper/SKILL.md`。在 GitHub 网页上浏览原文请打开 [skills-CN/](../skills-CN/)。

## 维护者检查

日常使用无需 Python。上游调整目录、模块改名或链接异常时，在本地克隆的 `main` 分支确认个人改动已保存，再执行以下命令。脚本使用 Git 和 Python 3 标准库，在支持符号链接的文件系统上运行。

```bash
git status --short --branch
git pull --ff-only origin main
python3 cc-switch-cn/prepare-cc-switch.py --check
```

- **缺少 0 个链接** 表示模块目录和许可证链接齐全。新模块未列入索引时会单独提示，可在主入口补充一行用途和相对路径。
- **缺少链接** 时可运行 `python3 cc-switch-cn/prepare-cc-switch.py` 补齐，然后再用 `--check` 检查。脚本不会删除文件、覆盖冲突、提交或推送。
- **模块改名或删除** 时，对照 `skills-CN/` 更新主入口中的对应条目。若检测到额外的 `SKILL.md`，先核对上游目录是否变化，避免再次出现多个入口。

有维护改动时，检查差异并提交。Git 中的 `references` 和 `LICENSE` 应显示为 `120000`，普通文本文件无法代替符号链接。

```bash
git add -- cc-switch-cn
git diff --cached --stat -- cc-switch-cn
git ls-files -s -- cc-switch-cn/writing-ai-paper/references cc-switch-cn/writing-ai-paper/LICENSE
git commit -m "Update WritingAIPaper module index and links" -- cc-switch-cn
git push origin main
```

相关说明见 [GitHub 同步 Fork](https://docs.github.com/zh/pull-requests/how-tos/work-with-forks/syncing-a-fork)、[CC Switch 4.0.65 技能更新](https://github.com/farion1231/cc-switch/blob/v4.0.65/docs/user-manual/zh/3-extensions/3.3-skills.md#技能更新)、[技能发现逻辑](https://github.com/farion1231/cc-switch/blob/v4.0.65/src-tauri/src/services/skill/discovery.rs#L614-L645)和[目录链接解压逻辑](https://github.com/farion1231/cc-switch/blob/v4.0.65/src-tauri/src/services/skill/backup.rs#L315-L405)。
