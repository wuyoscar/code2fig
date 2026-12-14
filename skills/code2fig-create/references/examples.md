# Drawings by structure

Use these as design references. You can borrow one component, combine tools or make a new layout. The bundled sources work offline once their dependencies are available.

To copy an example, run `python3 scripts/start.py <slug> --out /path/to/new-folder` from the skill directory. It prints the commands available for that example. You can also open the linked source directly.

- `node draw.mjs` draws OSWorld in SVG. Chrome or Chromium prints the PDF.
- `pdflatex -no-shell-escape -jobname=tikz draw.tex` typesets Flow-GRPO. Its Python alternative has a different layout.
- `uv run draw.py` runs the Python drawings. Five use Chromium. Check the script header for requirements.

For checks at seven inches, `uv run scripts/proof.py /path/to/folder --width 7` inspects the SVG and PDF pair. Pass a standalone PDF path for a PDF-only check. Inspect the actual export visually in either case.

## Vector icons

For a model or provider identified in the user's material, find a matching mark in the [icon sheet](https://github.com/wuyoscar/code2fig/blob/main/icons/atlas.pdf) or list the bundled names offline. Keep model and provider identities distinct. If the right mark is unavailable, use a text label.

```sh
python3 scripts/icons.py --list
python3 scripts/icons.py openai claude-color qwen-color --out /path/to/new-marks
```

Each selection includes an editable SVG and a transparent PDF, plus credits and the license. The base name selects monochrome. Look for `-color` and `-text` variants. Preserve proportions, gradients and padding. Check the final background, especially the white letter in `kimi-color`. When inlining repeated SVGs, give each copy unique gradient IDs and update its references.

## Frameworks and system overviews · 框架与系统总览

- **isc-framework** · From prompts to agent workspaces · 从对话到智能体工作区 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/isc-framework/template/figure.pdf) · [Python](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/isc-framework/template/draw.py)
- **browsergym** · Nested browser experiment layers · 浏览器实验的嵌套架构 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/browsergym/template/figure.pdf) · [Python](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/browsergym/template/draw.py)
- **cell-synergy** · Modality fusion and information overlap · 模态融合与信息分解 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/cell-synergy/template/figure.pdf) · [Python](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/cell-synergy/template/draw.py)
- **pace** · A three-part model editing pipeline · 三段式模型编辑流程 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/pace/figure.pdf) · [Python](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/pace/draw.py)
- **agentflow** · A multi-turn system and one expanded turn · 多轮系统与单轮展开 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/agentflow/template/figure.pdf) · [Python](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/agentflow/template/draw.py)
- **cua-lite** · Rollout, render and record paths · 环境交互、渲染与记录路径 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/cua-lite/template/figure.pdf) · [Python](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/cua-lite/template/draw.py)

## Radial taxonomies and illustrated posters · 环形分类与信息海报

- **blenderworld** · A radial taxonomy of design tasks · 设计任务旭日图 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/blenderworld/template/figure.pdf) · [Python](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/blenderworld/template/draw.py)
- **airbench** · Benchmark coverage and a nested taxonomy · 分层分类与覆盖对照 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/airbench/template/figure.pdf) · [Python](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/airbench/template/draw.py)
- **epireal** · A fan of claims and a format gallery · 扇形分类与媒介样例墙 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/epireal/template/figure.pdf) · [Python](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/epireal/template/draw.py)
- **browsesafe** · One domain wheel and four page views · 站点分区与四种页面视图 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/browsesafe/template/figure.pdf) · [Python](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/browsesafe/template/draw.py)
- **site-atlas** · A semicircle with six site callouts · 半圆分层与六组站点卡片 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/site-atlas/template/figure.pdf) · [Python](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/site-atlas/template/draw.py)
- **dtap** · An environment wheel between two toolbars · 工具栏与环境环图 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/dtap/template/figure.pdf) · [Python](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/dtap/template/draw.py)

## Desktop interactions and application flows · 桌面交互与应用流程

- **isc-agents** · Chat responses versus autonomous edits · 聊天回复与自主编辑 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/isc-agents/template/figure.pdf) · [Python](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/isc-agents/template/draw.py)
- **osworld** · Two desktop traces and a virtual machine · 两条桌面轨迹与虚拟机 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/osworld/template/figure.pdf) · [JavaScript](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/osworld/template/draw.mjs)
- **gui-agents** · Cross-application document workflow · 跨应用文档工作流 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/gui-agents/template/figure.pdf) · [Python](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/gui-agents/template/draw.py)
- **agentoccam** · Aligning actions and observations · 动作与观察空间对齐 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/agentoccam/template/figure.pdf) · [Python](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/agentoccam/template/draw.py)
- **swebench** · Issue, generated patch and tests · 问题、补丁与测试 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/swebench/template/figure.pdf) · [Python](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/swebench/template/draw.py)
- **reflexion** · Reflection across three tasks · 三类任务的反思轨迹 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/reflexion/template/figure.pdf) · [Python](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/reflexion/template/draw.py)

## Training, tokens and representations · 训练、序列与表示

- **pearl-tokens** · Cached prefixes and sampled tokens · 缓存前缀与采样序列 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/pearl-tokens/template/figure.pdf) · [Python](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/pearl-tokens/template/draw.py)
- **pearl-overview** · Behavior, intervention and evaluation · 行为、干预与评测 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/pearl-overview/template/figure.pdf) · [Python](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/pearl-overview/template/draw.py)
- **energy** · One contour envelope, two distributions · 分布与等高线对照 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/energy/template/figure.pdf) · [Python](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/energy/template/draw.py)
- **refuse** · Two feature streams and a shared threshold · 双路特征与决策阈值 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/refuse/template/figure.pdf) · [Python](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/refuse/template/draw.py)
- **flow-grpo** · Grouped rollouts with a feedback arc · 分组轨迹与反馈弧线 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/flow-grpo/template/tikz.pdf) · [TikZ](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/flow-grpo/template/draw.tex) · [Python alternative](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/flow-grpo/template/draw.py)
- **deception** · A pyramid with two independent axes · 双轴分级金字塔 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/deception/template/figure.pdf) · [Python](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/deception/template/draw.py)

## Dataset construction and review · 数据集构建与人工复核

- **safepro-stages** · Six stages read in alternating directions · 蛇形阅读的六步管线 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/safepro-stages/figure.pdf) · [Python](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/safepro-stages/draw.py)
- **litmus** · Construction, dimensions and dependencies · 构建、维度与依赖关系 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/litmus/template/figure.pdf) · [Python](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/litmus/template/draw.py)
- **mmjailbench** · From benchmark construction to evaluation · 从基准构建到评测 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/mmjailbench/figure.pdf) · [Python](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/mmjailbench/draw.py)
- **obligation** · Three parallel panels and a review lane · 三段式流程与人工复核 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/obligation/template/figure.pdf) · [Python](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/obligation/template/draw.py)
- **wildteaming** · Two-column mining and composition · 挖掘与组合的双栏布局 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/wildteaming/template/figure.pdf) · [Python](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/wildteaming/template/draw.py)
- **asb** · Four parallel agent configurations · 四种智能体配置对照 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/asb/template/figure.pdf) · [Python](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/asb/template/draw.py)

## Multi-panel diagrams and feedback loops · 多面板与反馈回路

- **textgrad** · Backpropagation with language feedback · 语言反馈与反向传播 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/textgrad/figure.pdf) · [Python](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/textgrad/draw.py)
- **safepro-loops** · Outer clarification and inner optimization · 外层澄清与内层优化 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/safepro-loops/figure.pdf) · [Python](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/safepro-loops/draw.py)
- **gmai** · Anatomy callouts across two banks · 人体轮廓与两侧标注 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/gmai/figure.pdf) · [Python](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/gmai/draw.py)
- **saver** · Five linked facets and a governance map · 五面环图与治理框架 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/saver/template/figure.pdf) · [Python](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/saver/template/draw.py)
- **webthinker** · Nested reasoning, search and writing · 推理、检索与写作嵌套流程 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/webthinker/template/figure.pdf) · [Python](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/webthinker/template/draw.py)
- **trustvau** · From event descriptions to matching · 从事件描述到匹配 · [Preview](https://github.com/wuyoscar/code2fig/blob/main/examples/trustvau/template/figure.pdf) · [Python](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/trustvau/template/draw.py)
