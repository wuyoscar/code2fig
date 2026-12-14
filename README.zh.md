<a id="top"></a>

<p align="center"><img src="assets/code2fig.svg" width="100%" alt="code2fig · 用代码绘制可编辑的科研图"></p>

<p align="center">
  <a href="#reproductions"><strong>14&nbsp;张复刻</strong></a> &nbsp;·&nbsp; <a href="#gallery"><strong>36&nbsp;个模板</strong></a> &nbsp;·&nbsp; <a href="#icons"><strong>矢量图标</strong></a> &nbsp;·&nbsp; <a href="#install"><strong>安装与更新</strong></a> &nbsp;·&nbsp; <a href="README.md"><strong>English</strong></a>
</p>

<p align="center">
  从论文 PDF 复刻可编辑的图，或把你的研究想法画成方法框架图。
</p>

[![六张精选图。点击查看完整图库 PDF。](assets/overview.webp)](assets/overview.pdf)

<p align="center">
  <a href="assets/overview.pdf"><strong>完整图库&nbsp;PDF</strong></a> &nbsp;·&nbsp; <a href="examples/safepro-stages/draw.py"><strong>Python</strong></a> &nbsp;·&nbsp; <a href="examples/osworld/draw.mjs"><strong>JS</strong></a> &nbsp;·&nbsp; <a href="examples/flow-grpo/draw.tex"><strong>TikZ</strong></a>
</p>

<a id="icons"></a>

## 模型与厂商图标

[![OpenAI、Claude、Gemini、DeepSeek、Qwen、Kimi、Grok、Mistral、Copilot 和 Hugging Face](assets/models.svg)](icons/)

这里收录了 [Lobe Icons](icons/NOTICE.md) 的 **76 款透明底矢量图标**，覆盖 40 个品牌。SVG 可用于绘图，配套 PDF 可直接插入 LaTeX。创作技能自带整套图标，支持离线使用。

<p align="center">
  <a href="icons/"><strong>按名称选图标</strong></a> &nbsp;·&nbsp; <a href="icons/atlas.pdf"><strong>矢量图标&nbsp;PDF</strong></a> &nbsp;·&nbsp; <a href="skills/code2fig-create/assets/icons.zip"><strong>整包下载</strong></a>
</p>

<a id="install"></a>

## 安装与更新

在项目根目录安装两个技能。`--agent` 后可只保留你使用的客户端。

```sh
npx --yes skills@latest add wuyoscar/code2fig --skill code2fig-reproduce code2fig-create --agent codex claude-code -y
```

也可以把[安装指南](docs/install.md)和下面这句话发给 Agent。

> 请按照 wuyoscar/code2fig 的 docs/install.md 安装或更新两个技能。保留原安装位置和本地改动，完成后验证两个入口。

<details>
<summary><strong>检查版本并只更新 code2fig</strong></summary>

**已有安装** 先检查。看到 `has local changes` 时，把自定义文件备份到技能目录之外。全局安装请把下面两处 `--project` 换成 `--global`。

```sh
npx --yes skills@latest check --project --source wuyoscar/code2fig
```

确认有新版且本地改动已处理后，只更新这个仓库的技能。

```sh
npx --yes skills@latest update --project --source wuyoscar/code2fig
```

手动复制的版本可能没有更新记录，请先[核对安装位置](docs/install.md#find-the-active-copy)。

</details>

### 试着画第一张图

| 给 Agent 什么 | 直接这样说 |
|---|---|
| 论文 PDF 和图号 | [`$code2fig-reproduce`](skills/code2fig-reproduce/SKILL.md) 复刻这篇论文的图 2，保留字形和箭头，给我代码、对照 PDF 和可编辑 PPT。 |
| 新的研究想法 | [`$code2fig-create`](skills/code2fig-create/SKILL.md) 把我的方法画成三阶段框架图，从图标库取用 Claude 和 Gemini 的标志，按 7 英寸通栏排版。 |

<details>
<summary>两个技能如何选工具、检查成图</summary>

**复刻原图**　先看全图，再放大每个区域，记下配色、字体、图标内部细节、虚线、箭头和阴影。Agent 据此选择工具，尽量保留原始路径和字体。最后运行交付的源码，逐项对照原图，标明替代和缺失。只有截图时无法恢复全部原始信息，PPT 中的照片仍是图片。

**创作新图**　先梳理研究内容和阅读顺序。有风格参考时，提取可借鉴的视觉细节。也可以从零设计，自由组合工具，在印刷尺寸和放大视图下检查导出的 PDF。

[双流程图 PDF](docs/workflow/figure.pdf) · [该图的源码](docs/workflow/draw.py)

</details>

<a id="run"></a>

## 直接运行单张图

下载所选案例的源码，在文件所在目录运行。无需模型密钥。

| 源码与工具 | 运行命令 |
|---|---|
| [OSWorld · 桌面与虚线路径](examples/osworld/draw.mjs)<br>Node.js 和 Chrome 或 Chromium | `node draw.mjs` |
| [Flow-GRPO · 公式与回环](examples/flow-grpo/draw.tex)<br>[LaTeX 和 TikZ](examples/flow-grpo/) | `pdflatex -no-shell-escape -jobname=tikz draw.tex` |
| [SAFE-PRO · 反馈与采样树](examples/safepro-loops/draw.py)<br>[uv](https://docs.astral.sh/uv/) 自动加载 Python 依赖 | `uv run draw.py` |

<details>
<summary>浏览器依赖、原生 PDF 复刻和可编辑 PPT</summary>

全部[论文图复刻](#reproductions)和以下 4 个模板要借 Chrome、Chromium 或 Edge 打印 PDF：[智能体工作区](examples/isc-framework/)、[对话与自主编辑](examples/isc-agents/)、[PACE](examples/pace/) 和 [LITMUS](examples/litmus/)。`uv run` 不会安装浏览器，缺少浏览器时只输出 SVG。复刻原生矢量图时，可以在仓库根目录运行下面的命令。

```sh
uv run skills/code2fig-reproduce/scripts/layers.py paper.pdf --figure 2 --out work/fig2
uv run skills/code2fig-reproduce/scripts/powerpoint.py work/fig2/figure.pdf --render
```

第二条可选，自动导出印刷校样需要 LibreOffice。详见[操作说明](skills/code2fig-reproduce/references/workflow.md)。

</details>

<a id="reproductions"></a>

## 论文图复刻

每行左边是论文原图，右边是一个脚本重画的结果。脚本不读论文，也不嵌入论文里的图片；照片等科学图像留作空框。和原图的其余差别写在各自的案例页。

### 智能体框架

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码重画</th></tr>
<tr>
<td align="center" valign="middle"><a href="https://arxiv.org/abs/2308.00352"><img src="assets/ref/metagpt-sop.webp" alt="MetaGPT 图 1, original" width="100%"></a></td>
<td align="center" valign="middle"><a href="examples/metagpt-sop/figure.pdf"><img src="assets/metagpt-sop.webp" alt="MetaGPT 图 1, rebuild" width="100%"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/metagpt-sop/">MetaGPT · 图 1</a></strong> · 智能体沿开发 SOP 协作<br><sub><a href="https://arxiv.org/abs/2308.00352">论文</a> · <a href="examples/metagpt-sop/draw.py">代码</a> · <a href="examples/metagpt-sop/figure.svg">SVG</a> · <a href="examples/metagpt-sop/figure.pdf">PDF</a></sub></td></tr>
<tr>
<td align="center" valign="middle"><a href="https://arxiv.org/abs/2308.00352"><img src="assets/ref/metagpt-roles.webp" alt="MetaGPT 图 3, original" width="100%"></a></td>
<td align="center" valign="middle"><a href="examples/metagpt-roles/figure.pdf"><img src="assets/metagpt-roles.webp" alt="MetaGPT 图 3, rebuild" width="100%"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/metagpt-roles/">MetaGPT · 图 3</a></strong> · 2048 游戏运行中各角色的输出<br><sub><a href="https://arxiv.org/abs/2308.00352">论文</a> · <a href="examples/metagpt-roles/draw.py">代码</a> · <a href="examples/metagpt-roles/figure.svg">SVG</a> · <a href="examples/metagpt-roles/figure.pdf">PDF</a></sub></td></tr>
<tr>
<td align="center" valign="middle"><a href="https://arxiv.org/abs/2405.15793"><img src="assets/ref/swe-agent.webp" alt="SWE-agent 图 1, original" width="100%"></a></td>
<td align="center" valign="middle"><a href="examples/swe-agent/figure.pdf"><img src="assets/swe-agent.webp" alt="SWE-agent 图 1, rebuild" width="100%"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/swe-agent/">SWE-agent · 图 1</a></strong> · LM 智能体与计算机之间的智能体-计算机接口<br><sub><a href="https://arxiv.org/abs/2405.15793">论文</a> · <a href="examples/swe-agent/draw.py">代码</a> · <a href="examples/swe-agent/figure.svg">SVG</a> · <a href="examples/swe-agent/figure.pdf">PDF</a></sub></td></tr>
<tr>
<td align="center" valign="middle"><a href="https://arxiv.org/abs/2510.21618"><img src="assets/ref/deepagent.webp" alt="DeepAgent 图 3, original" width="100%"></a></td>
<td align="center" valign="middle"><a href="examples/deepagent/figure.pdf"><img src="assets/deepagent.webp" alt="DeepAgent 图 3, rebuild" width="100%"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/deepagent/">DeepAgent · 图 3</a></strong> · 含记忆折叠与 ToolPO 训练的框架<br><sub><a href="https://arxiv.org/abs/2510.21618">论文</a> · <a href="examples/deepagent/draw.py">代码</a> · <a href="examples/deepagent/figure.svg">SVG</a> · <a href="examples/deepagent/figure.pdf">PDF</a></sub></td></tr>
<tr>
<td align="center" valign="middle"><a href="https://arxiv.org/abs/2505.16938"><img src="assets/ref/internagent.webp" alt="InternAgent 图 2, original" width="100%"></a></td>
<td align="center" valign="middle"><a href="examples/internagent/figure.pdf"><img src="assets/internagent.webp" alt="InternAgent 图 2, rebuild" width="100%"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/internagent/">InternAgent · 图 2</a></strong> · 闭环科学家智能体的三项能力<br><sub><a href="https://arxiv.org/abs/2505.16938">论文</a> · <a href="examples/internagent/draw.py">代码</a> · <a href="examples/internagent/figure.svg">SVG</a> · <a href="examples/internagent/figure.pdf">PDF</a></sub></td></tr>
<tr>
<td align="center" valign="middle"><a href="https://arxiv.org/abs/2602.08990"><img src="assets/ref/internagent-1.5.webp" alt="InternAgent-1.5 图 3, original" width="100%"></a></td>
<td align="center" valign="middle"><a href="examples/internagent-1.5/figure.pdf"><img src="assets/internagent-1.5.webp" alt="InternAgent-1.5 图 3, rebuild" width="100%"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/internagent-1.5/">InternAgent-1.5 · 图 3</a></strong> · 生成、验证与演化三个子系统<br><sub><a href="https://arxiv.org/abs/2602.08990">论文</a> · <a href="examples/internagent-1.5/draw.py">代码</a> · <a href="examples/internagent-1.5/figure.svg">SVG</a> · <a href="examples/internagent-1.5/figure.pdf">PDF</a></sub></td></tr>
</table>

### 基准与数据流程

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码重画</th></tr>
<tr>
<td align="center" valign="middle"><a href="https://arxiv.org/abs/2406.07057"><img src="assets/ref/multitrust.webp" alt="MultiTrust 图 1, original" width="100%"></a></td>
<td align="center" valign="middle"><a href="examples/multitrust/figure.pdf"><img src="assets/multitrust.webp" alt="MultiTrust 图 1, rebuild" width="100%"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/multitrust/">MultiTrust · 图 1</a></strong> · MultiTrust 基准的整体框架<br><sub><a href="https://arxiv.org/abs/2406.07057">论文</a> · <a href="examples/multitrust/draw.py">代码</a> · <a href="examples/multitrust/figure.svg">SVG</a> · <a href="examples/multitrust/figure.pdf">PDF</a></sub></td></tr>
<tr>
<td align="center" valign="middle"><a href="https://arxiv.org/abs/2605.11814"><img src="assets/ref/medmemorybench.webp" alt="MedMemoryBench 图 3, original" width="100%"></a></td>
<td align="center" valign="middle"><a href="examples/medmemorybench/figure.pdf"><img src="assets/medmemorybench.webp" alt="MedMemoryBench 图 3, rebuild" width="100%"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/medmemorybench/">MedMemoryBench · 图 3</a></strong> · 四阶段数据构建流程<br><sub><a href="https://arxiv.org/abs/2605.11814">论文</a> · <a href="examples/medmemorybench/draw.py">代码</a> · <a href="examples/medmemorybench/figure.svg">SVG</a> · <a href="examples/medmemorybench/figure.pdf">PDF</a></sub></td></tr>
<tr>
<td align="center" valign="middle"><a href="https://arxiv.org/abs/2610.04589"><img src="assets/ref/stegomemory.webp" alt="StegoMemory 图 3, original" width="100%"></a></td>
<td align="center" valign="middle"><a href="examples/stegomemory/figure.pdf"><img src="assets/stegomemory.webp" alt="StegoMemory 图 3, rebuild" width="100%"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/stegomemory/">StegoMemory · 图 3</a></strong> · 针对智能体记忆的攻击与基准<br><sub><a href="https://arxiv.org/abs/2610.04589">论文</a> · <a href="examples/stegomemory/draw.py">代码</a> · <a href="examples/stegomemory/figure.svg">SVG</a> · <a href="examples/stegomemory/figure.pdf">PDF</a></sub></td></tr>
</table>

### 表格

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码重画</th></tr>
<tr>
<td align="center" valign="middle"><a href="https://arxiv.org/abs/2412.14171"><img src="assets/ref/vsi-bench.webp" alt="VSI-Bench 表 1, original" width="100%"></a></td>
<td align="center" valign="middle"><a href="examples/vsi-bench/figure.pdf"><img src="assets/vsi-bench.webp" alt="VSI-Bench 表 1, rebuild" width="100%"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/vsi-bench/">VSI-Bench · 表 1</a></strong> · 评测结果与雷达图<br><sub><a href="https://arxiv.org/abs/2412.14171">论文</a> · <a href="examples/vsi-bench/draw.py">代码</a> · <a href="examples/vsi-bench/figure.svg">SVG</a> · <a href="examples/vsi-bench/figure.pdf">PDF</a></sub></td></tr>
<tr>
<td align="center" valign="middle"><a href="https://arxiv.org/abs/2502.14739"><img src="assets/ref/supergpqa.webp" alt="SuperGPQA 表 14, original" width="100%"></a></td>
<td align="center" valign="middle"><a href="examples/supergpqa/figure.pdf"><img src="assets/supergpqa.webp" alt="SuperGPQA 表 14, rebuild" width="100%"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/supergpqa/">SuperGPQA · 表 14</a></strong> · 各子领域前五名模型<br><sub><a href="https://arxiv.org/abs/2502.14739">论文</a> · <a href="examples/supergpqa/draw.py">代码</a> · <a href="examples/supergpqa/figure.svg">SVG</a> · <a href="examples/supergpqa/figure.pdf">PDF</a></sub></td></tr>
</table>

### 多面板科学图

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码重画</th></tr>
<tr>
<td align="center" valign="middle"><a href="https://arxiv.org/abs/2610.27279"><img src="assets/ref/scamper.webp" alt="SCAMPER 图 1, original" width="100%"></a></td>
<td align="center" valign="middle"><a href="examples/scamper/figure.pdf"><img src="assets/scamper.webp" alt="SCAMPER 图 1, rebuild" width="100%"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/scamper/">SCAMPER · 图 1</a></strong> · 四个训练阶段<br><sub><a href="https://arxiv.org/abs/2610.27279">论文</a> · <a href="examples/scamper/draw.py">代码</a> · <a href="examples/scamper/figure.svg">SVG</a> · <a href="examples/scamper/figure.pdf">PDF</a></sub></td></tr>
<tr>
<td align="center" valign="middle"><a href="https://www.nature.com/articles/s42256-026-01334-5"><img src="assets/ref/matinvent.webp" alt="MatInvent 图 4, original" width="100%"></a></td>
<td align="center" valign="middle"><a href="examples/matinvent/figure.pdf"><img src="assets/matinvent.webp" alt="MatInvent 图 4, rebuild" width="100%"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/matinvent/">MatInvent · 图 4</a></strong> · 磁体设计：目标分布、优化进程与示例结构<br><sub><a href="https://www.nature.com/articles/s42256-026-01334-5">论文</a> · <a href="examples/matinvent/draw.py">代码</a> · <a href="examples/matinvent/figure.svg">SVG</a> · <a href="examples/matinvent/figure.pdf">PDF</a></sub></td></tr>
<tr>
<td align="center" valign="middle"><a href="https://www.nature.com/articles/s42256-026-01328-3"><img src="assets/ref/cell-synergy.webp" alt="Cell synergy 图 1, original" width="100%"></a></td>
<td align="center" valign="middle"><a href="examples/cell-synergy/figure.pdf"><img src="assets/cell-synergy.webp" alt="Cell synergy 图 1, rebuild" width="100%"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/cell-synergy/">Cell synergy · 图 1</a></strong> · CFM 中的融合：流程、下游任务与信息分解<br><sub><a href="https://www.nature.com/articles/s42256-026-01328-3">论文</a> · <a href="examples/cell-synergy/draw.py">代码</a> · <a href="examples/cell-synergy/figure.svg">SVG</a> · <a href="examples/cell-synergy/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="gallery"></a>

## 论文图模板

点预览看高清 PDF，点标题进入[案例文件夹](examples/)，查看论文出处、依赖和绘图说明。部分文字、图标和界面做过改写，缺少原始科学图像时保留空位。

<p align="center">
  <a href="#systems"><strong>框架</strong></a> &nbsp;·&nbsp; <a href="#maps"><strong>图谱</strong></a> &nbsp;·&nbsp; <a href="#interfaces"><strong>交互</strong></a> &nbsp;·&nbsp; <a href="#training"><strong>训练</strong></a> &nbsp;·&nbsp; <a href="#datasets"><strong>数据集</strong></a> &nbsp;·&nbsp; <a href="#feedback"><strong>反馈</strong></a>
</p>

<a id="systems"></a>

### 01　框架与系统

<table>
<tr>
<td width="37%" align="center"><a href="examples/browsergym/figure.pdf"><img width="100%" src="assets/browsergym.webp" alt="浏览器实验的嵌套架构"></a></td>
<td width="32%" align="center"><a href="examples/cell-synergy/figure.pdf"><img width="100%" src="assets/cell-synergy.webp" alt="模态融合与信息分解"></a></td>
<td width="31%" align="center"><a href="examples/isc-framework/figure.pdf"><img width="100%" src="assets/isc-framework.webp" alt="从对话到智能体工作区"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/browsergym/">浏览器嵌套架构</a></strong><br><sub><a href="examples/browsergym/draw.py">源码</a> · <a href="examples/browsergym/figure.svg">SVG</a> · <a href="examples/browsergym/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/cell-synergy/">模态融合与信息分解</a></strong><br><sub><a href="examples/cell-synergy/draw.py">源码</a> · <a href="examples/cell-synergy/figure.svg">SVG</a> · <a href="examples/cell-synergy/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/isc-framework/">智能体工作区</a></strong><br><sub><a href="examples/isc-framework/draw.py">源码</a> · <a href="examples/isc-framework/figure.svg">SVG</a> · <a href="examples/isc-framework/figure.pdf">PDF</a></sub></td>
</tr>
</table>

<table>
<tr>
<td width="27%" align="center"><a href="examples/pace/figure.pdf"><img width="100%" src="assets/pace.webp" alt="三段式模型编辑流程"></a></td>
<td width="32%" align="center"><a href="examples/agentflow/figure.pdf"><img width="100%" src="assets/agentflow.webp" alt="多轮系统与单轮展开"></a></td>
<td width="41%" align="center"><a href="examples/cua-lite/figure.pdf"><img width="100%" src="assets/cua-lite.webp" alt="环境交互、渲染与记录路径"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/pace/">三段式模型编辑流程</a></strong><br><sub><a href="examples/pace/draw.py">源码</a> · <a href="examples/pace/figure.svg">SVG</a> · <a href="examples/pace/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/agentflow/">多轮交互</a></strong><br><sub><a href="examples/agentflow/draw.py">源码</a> · <a href="examples/agentflow/figure.svg">SVG</a> · <a href="examples/agentflow/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/cua-lite/">环境交互轨迹</a></strong><br><sub><a href="examples/cua-lite/draw.py">源码</a> · <a href="examples/cua-lite/figure.svg">SVG</a> · <a href="examples/cua-lite/figure.pdf">PDF</a></sub></td>
</tr>
</table>

<a id="maps"></a>

### 02　分类与图谱

<table>
<tr>
<td width="35%" align="center"><a href="examples/blenderworld/figure.pdf"><img width="100%" src="assets/blenderworld.webp" alt="设计任务旭日图"></a></td>
<td width="33%" align="center"><a href="examples/airbench/figure.pdf"><img width="100%" src="assets/airbench.webp" alt="分层分类与覆盖对照"></a></td>
<td width="32%" align="center"><a href="examples/epireal/figure.pdf"><img width="100%" src="assets/epireal.webp" alt="扇形分类与媒介样例墙"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/blenderworld/">设计任务旭日图</a></strong><br><sub><a href="examples/blenderworld/draw.py">源码</a> · <a href="examples/blenderworld/figure.svg">SVG</a> · <a href="examples/blenderworld/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/airbench/">分层分类与覆盖对照</a></strong><br><sub><a href="examples/airbench/draw.py">源码</a> · <a href="examples/airbench/figure.svg">SVG</a> · <a href="examples/airbench/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/epireal/">媒介样例墙</a></strong><br><sub><a href="examples/epireal/draw.py">源码</a> · <a href="examples/epireal/figure.svg">SVG</a> · <a href="examples/epireal/figure.pdf">PDF</a></sub></td>
</tr>
</table>

<table>
<tr>
<td width="34%" align="center"><a href="examples/browsesafe/figure.pdf"><img width="100%" src="assets/browsesafe.webp" alt="站点分区与四种页面视图"></a></td>
<td width="30%" align="center"><a href="examples/site-atlas/figure.pdf"><img width="100%" src="assets/site-atlas.webp" alt="半圆分层与六组站点卡片"></a></td>
<td width="36%" align="center"><a href="examples/dtap/figure.pdf"><img width="100%" src="assets/dtap.webp" alt="工具栏与环境环图"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/browsesafe/">站点分区与四种页面视图</a></strong><br><sub><a href="examples/browsesafe/draw.py">源码</a> · <a href="examples/browsesafe/figure.svg">SVG</a> · <a href="examples/browsesafe/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/site-atlas/">网站图谱</a></strong><br><sub><a href="examples/site-atlas/draw.py">源码</a> · <a href="examples/site-atlas/figure.svg">SVG</a> · <a href="examples/site-atlas/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/dtap/">环境与工具栏</a></strong><br><sub><a href="examples/dtap/draw.py">源码</a> · <a href="examples/dtap/figure.svg">SVG</a> · <a href="examples/dtap/figure.pdf">PDF</a></sub></td>
</tr>
</table>

<a id="interfaces"></a>

### 03　界面与智能体轨迹

<table>
<tr>
<td width="31%" align="center"><a href="examples/osworld/figure.pdf"><img width="100%" src="assets/osworld.webp" alt="两条桌面轨迹与虚拟机"></a></td>
<td width="35%" align="center"><a href="examples/gui-agents/figure.pdf"><img width="100%" src="assets/gui-agents.webp" alt="跨应用文档工作流"></a></td>
<td width="34%" align="center"><a href="examples/isc-agents/figure.pdf"><img width="100%" src="assets/isc-agents.webp" alt="聊天回复与自主编辑"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/osworld/">桌面操作轨迹</a></strong><br><sub><a href="examples/osworld/draw.mjs">JS</a> · <a href="examples/osworld/figure.svg">SVG</a> · <a href="examples/osworld/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/gui-agents/">跨应用文档工作流</a></strong><br><sub><a href="examples/gui-agents/draw.py">源码</a> · <a href="examples/gui-agents/figure.svg">SVG</a> · <a href="examples/gui-agents/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/isc-agents/">对话与自主编辑</a></strong><br><sub><a href="examples/isc-agents/draw.py">源码</a> · <a href="examples/isc-agents/figure.svg">SVG</a> · <a href="examples/isc-agents/figure.pdf">PDF</a></sub></td>
</tr>
</table>

<table>
<tr>
<td width="33%" align="center"><a href="examples/agentoccam/figure.pdf"><img width="100%" src="assets/agentoccam.webp" alt="动作与观察空间对齐"></a></td>
<td width="25%" align="center"><a href="examples/reflexion/figure.pdf"><img width="100%" src="assets/reflexion.webp" alt="三类任务的反思轨迹"></a></td>
<td width="42%" align="center"><a href="examples/swebench/figure.pdf"><img width="100%" src="assets/swebench.webp" alt="问题、补丁与测试"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/agentoccam/">动作与观察空间对齐</a></strong><br><sub><a href="examples/agentoccam/draw.py">源码</a> · <a href="examples/agentoccam/figure.svg">SVG</a> · <a href="examples/agentoccam/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/reflexion/">三类任务的反思轨迹</a></strong><br><sub><a href="examples/reflexion/draw.py">源码</a> · <a href="examples/reflexion/figure.svg">SVG</a> · <a href="examples/reflexion/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/swebench/">问题、补丁与测试</a></strong><br><sub><a href="examples/swebench/draw.py">源码</a> · <a href="examples/swebench/figure.svg">SVG</a> · <a href="examples/swebench/figure.pdf">PDF</a></sub></td>
</tr>
</table>

<a id="training"></a>

### 04　训练与表示

<table>
<tr>
<td width="29%" align="center"><a href="examples/pearl-tokens/figure.pdf"><img width="100%" src="assets/pearl-tokens.webp" alt="缓存前缀与采样序列"></a></td>
<td width="36%" align="center"><a href="examples/pearl-overview/figure.pdf"><img width="100%" src="assets/pearl-overview.webp" alt="行为、干预与评测"></a></td>
<td width="35%" align="center"><a href="examples/energy/figure.pdf"><img width="100%" src="assets/energy.webp" alt="分布与等高线对照"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/pearl-tokens/">缓存前缀与采样序列</a></strong><br><sub><a href="examples/pearl-tokens/draw.py">源码</a> · <a href="examples/pearl-tokens/figure.svg">SVG</a> · <a href="examples/pearl-tokens/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/pearl-overview/">行为、干预与评测</a></strong><br><sub><a href="examples/pearl-overview/draw.py">源码</a> · <a href="examples/pearl-overview/figure.svg">SVG</a> · <a href="examples/pearl-overview/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/energy/">分布与等高线对照</a></strong><br><sub><a href="examples/energy/draw.py">源码</a> · <a href="examples/energy/figure.svg">SVG</a> · <a href="examples/energy/figure.pdf">PDF</a></sub></td>
</tr>
</table>

<table>
<tr>
<td width="32%" align="center"><a href="examples/refuse/figure.pdf"><img width="100%" src="assets/refuse.webp" alt="双路特征与决策阈值"></a></td>
<td width="40%" align="center"><a href="examples/flow-grpo/tikz.pdf"><img width="100%" src="assets/flow-grpo.webp" alt="分组轨迹与反馈弧线"></a></td>
<td width="28%" align="center"><a href="examples/deception/figure.pdf"><img width="100%" src="assets/deception.webp" alt="双轴分级金字塔"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/refuse/">双路特征与决策阈值</a></strong><br><sub><a href="examples/refuse/draw.py">源码</a> · <a href="examples/refuse/figure.svg">SVG</a> · <a href="examples/refuse/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/flow-grpo/">分组轨迹与反馈</a></strong><br><sub><a href="examples/flow-grpo/draw.tex">TikZ</a> · <a href="examples/flow-grpo/">Python</a> · <a href="examples/flow-grpo/tikz.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/deception/">双轴分级金字塔</a></strong><br><sub><a href="examples/deception/draw.py">源码</a> · <a href="examples/deception/figure.svg">SVG</a> · <a href="examples/deception/figure.pdf">PDF</a></sub></td>
</tr>
</table>

<a id="datasets"></a>

### 05　数据集构建与审核

<table>
<tr>
<td width="32%" align="center"><a href="examples/safepro-stages/figure.pdf"><img width="100%" src="assets/safepro-stages.webp" alt="蛇形阅读的六步管线"></a></td>
<td width="27%" align="center"><a href="examples/litmus/figure.pdf"><img width="100%" src="assets/litmus.webp" alt="构建、维度与依赖关系"></a></td>
<td width="41%" align="center"><a href="examples/mmjailbench/figure.pdf"><img width="100%" src="assets/mmjailbench.webp" alt="从基准构建到评测"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/safepro-stages/">六阶段流程</a></strong><br><sub><a href="examples/safepro-stages/draw.py">源码</a> · <a href="examples/safepro-stages/figure.svg">SVG</a> · <a href="examples/safepro-stages/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/litmus/">数据集结构</a></strong><br><sub><a href="examples/litmus/draw.py">源码</a> · <a href="examples/litmus/figure.svg">SVG</a> · <a href="examples/litmus/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/mmjailbench/">基准构建与评测</a></strong><br><sub><a href="examples/mmjailbench/draw.py">源码</a> · <a href="examples/mmjailbench/figure.svg">SVG</a> · <a href="examples/mmjailbench/figure.pdf">PDF</a></sub></td>
</tr>
</table>

<table>
<tr>
<td width="36%" align="center"><a href="examples/obligation/figure.pdf"><img width="100%" src="assets/obligation.webp" alt="三段式流程与人工复核"></a></td>
<td width="31%" align="center"><a href="examples/wildteaming/figure.pdf"><img width="100%" src="assets/wildteaming.webp" alt="挖掘与组合的双栏布局"></a></td>
<td width="33%" align="center"><a href="examples/asb/figure.pdf"><img width="100%" src="assets/asb.webp" alt="四种智能体配置对照"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/obligation/">并行人工复核</a></strong><br><sub><a href="examples/obligation/draw.py">源码</a> · <a href="examples/obligation/figure.svg">SVG</a> · <a href="examples/obligation/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/wildteaming/">挖掘与组合的双栏布局</a></strong><br><sub><a href="examples/wildteaming/draw.py">源码</a> · <a href="examples/wildteaming/figure.svg">SVG</a> · <a href="examples/wildteaming/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/asb/">四种智能体配置对照</a></strong><br><sub><a href="examples/asb/draw.py">源码</a> · <a href="examples/asb/figure.svg">SVG</a> · <a href="examples/asb/figure.pdf">PDF</a></sub></td>
</tr>
</table>

<a id="feedback"></a>

### 06　多面板图与反馈回路

<table>
<tr>
<td width="28%" align="center"><a href="examples/textgrad/figure.pdf"><img width="100%" src="assets/textgrad.webp" alt="语言反馈与反向传播"></a></td>
<td width="31%" align="center"><a href="examples/safepro-loops/figure.pdf"><img width="100%" src="assets/safepro-loops.webp" alt="外层澄清与内层优化"></a></td>
<td width="41%" align="center"><a href="examples/gmai/figure.pdf"><img width="100%" src="assets/gmai.webp" alt="人体轮廓与两侧标注"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/textgrad/">语言梯度</a></strong><br><sub><a href="examples/textgrad/draw.py">源码</a> · <a href="examples/textgrad/figure.svg">SVG</a> · <a href="examples/textgrad/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/safepro-loops/">双层反馈</a></strong><br><sub><a href="examples/safepro-loops/draw.py">源码</a> · <a href="examples/safepro-loops/figure.svg">SVG</a> · <a href="examples/safepro-loops/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/gmai/">人体轮廓标注</a></strong><br><sub><a href="examples/gmai/draw.py">源码</a> · <a href="examples/gmai/figure.svg">SVG</a> · <a href="examples/gmai/figure.pdf">PDF</a></sub></td>
</tr>
</table>

<table>
<tr>
<td width="26%" align="center"><a href="examples/saver/figure.pdf"><img width="100%" src="assets/saver.webp" alt="五面环图与治理框架"></a></td>
<td width="37%" align="center"><a href="examples/webthinker/figure.pdf"><img width="100%" src="assets/webthinker.webp" alt="推理、检索与写作嵌套流程"></a></td>
<td width="37%" align="center"><a href="examples/trustvau/figure.pdf"><img width="100%" src="assets/trustvau.webp" alt="从事件描述到匹配"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/saver/">治理框架</a></strong><br><sub><a href="examples/saver/draw.py">源码</a> · <a href="examples/saver/figure.svg">SVG</a> · <a href="examples/saver/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/webthinker/">推理、检索与写作嵌套流程</a></strong><br><sub><a href="examples/webthinker/draw.py">源码</a> · <a href="examples/webthinker/figure.svg">SVG</a> · <a href="examples/webthinker/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/trustvau/">从描述到匹配</a></strong><br><sub><a href="examples/trustvau/draw.py">源码</a> · <a href="examples/trustvau/figure.svg">SVG</a> · <a href="examples/trustvau/figure.pdf">PDF</a></sub></td>
</tr>
</table>

<a id="cite"></a>

---

论文出处和引用信息见各图的案例页。使用原研究的方法或结果时，请引用对应论文。

<p align="center">
  <a href="docs/reproduction.md"><strong>复验记录</strong></a> &nbsp;·&nbsp; <a href="icons/NOTICE.md"><strong>图标来源</strong></a> &nbsp;·&nbsp; <a href="https://github.com/wuyoscar/GPT-Image2-Skill"><strong>GPT&nbsp;Image&nbsp;Skill</strong></a> &nbsp;·&nbsp; <a href="#top"><strong>回到顶部</strong></a>
</p>
