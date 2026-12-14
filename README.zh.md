<a id="top"></a>

<p align="center"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/code2fig.svg"><img src="assets/code2fig.gif" width="100%" alt="code2fig · 用代码绘制可编辑的科研图"></picture></p>

<p align="center">
  <a href="#install"><img src="assets/badges/codex.svg" height="30" alt="Codex"></a>
  <a href="#install"><img src="assets/badges/claude.svg" height="30" alt="Claude Code"></a>
  <a href="#run"><img src="assets/badges/svg.svg" height="30" alt="SVG + PDF"></a>
  <a href="#icons"><img src="assets/badges/icons.svg" height="30" alt="Icon library"></a>
  <a href="#run"><img src="assets/badges/edit.svg" height="30" alt="Editable PPTX"></a>
</p>

<p align="center">
  <a href="#reproductions"><strong>论文复刻</strong></a> · <a href="#gallery"><strong>创作模板</strong></a> · <a href="#palettes"><strong>配色</strong></a> · <a href="#icons"><strong>图标</strong></a> · <a href="#install"><strong>安装与更新</strong></a> · <a href="README.md"><strong>English</strong></a>
</p>

<p align="center">
  从论文 PDF 复刻可编辑的图，或把你的研究想法画成方法框架图。
</p>

[![左为论文原图，右为代码生成图。点击打开完整对照 PDF。](assets/overview.webp)](assets/overview.pdf)

<p align="center">
  <a href="assets/overview.pdf"><strong>完整对照&nbsp;PDF</strong></a> &nbsp;·&nbsp; <a href="examples/safepro-stages/draw.py"><strong>Python</strong></a> &nbsp;·&nbsp; <a href="examples/osworld/draw.mjs"><strong>JS</strong></a> &nbsp;·&nbsp; <a href="examples/flow-grpo/draw.tex"><strong>TikZ</strong></a>
</p>

<a id="install"></a>

## 安装

```sh
npx skills add wuyoscar/code2fig
```

以后更新

```sh
npx skills update code2fig-reproduce code2fig-create
```

不需要 API key。脚本用 [uv](https://docs.astral.sh/uv/) 运行，部分图需要 Chrome、Chromium 或 Edge 打印。

### 使用

| 命令 | 得到什么 |
|---|---|
| `/code2fig-reproduce` 复刻 paper.pdf 的图 2 | 绘图代码、PDF、与原图的对照 |
| `/code2fig-reproduce` 复刻 paper.pdf 的图 2，导出可编辑 PPT | 同上，外加 `.pptx` |
| `/code2fig-create` 把我的三阶段方法画成 7 英寸宽的图 | 新图的代码、SVG 和 PDF |

在 Codex 里输入 `$code2fig-reproduce` 和 `$code2fig-create`。

<details>
<summary>两个技能如何选工具、检查成图</summary>

**复刻原图**　先量画布和各区块，核对文字、字体、字号、换行、间距，再检查图层顺序、蒙版、截图、阴影和连线。运行交付的代码，把生成的 PDF 与原图逐区对照。用 [精确检查](skills/code2fig-reproduce/references/workflow.md#exact-comparison) 验证页面尺寸和两档渲染。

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

<a id="palettes"></a>

## 科研图配色

从图库的 SVG 中选取颜色，点击总览打开矢量 PDF。用色板名就能指定配色，例如「用 BrowserGym 配色画一个三阶段流程图」。复刻原图时保留原色。

[![六组配色与示例图，每组五个十六进制色值](assets/palettes.svg)](assets/palettes.pdf)

[**PDF**](assets/palettes.pdf) · [**SVG**](assets/palettes.svg) · [**JSON**](skills/code2fig-create/assets/palettes.json) · [**Python**](docs/palettes.py)

[BrowserGym](examples/browsergym/figure.svg) · [SAVER](examples/saver/figure.svg) · [PEARL](examples/pearl-tokens/figure.svg) · [AIR-Bench](examples/airbench/figure.svg) · [LITMUS](examples/litmus/figure.svg) · [InternAgent](examples/internagent/figure.svg)

<a id="icons"></a>

## 模型与厂商图标

[![OpenAI、Claude、Gemini、DeepSeek、Qwen、Kimi、Grok、Mistral、Copilot 和 Hugging Face](assets/models.svg)](icons/)

这里收录了 [Lobe Icons](icons/NOTICE.md) 的 **76 款透明底矢量图标**，覆盖 40 个品牌。SVG 可用于绘图，配套 PDF 可直接插入 LaTeX。创作技能自带整套图标，支持离线使用。

<p align="center">
  <a href="icons/"><strong>按名称选图标</strong></a> &nbsp;·&nbsp; <a href="icons/atlas.pdf"><strong>矢量图标&nbsp;PDF</strong></a> &nbsp;·&nbsp; <a href="skills/code2fig-create/assets/icons.zip"><strong>整包下载</strong></a>
</p>

<a id="reproductions"></a>

## 论文图复刻

**左侧 · 论文原图**　/　**右侧 · 代码生成**

点左图放大原图，点右图打开代码生成的 PDF。点标题查看出处和复刻差异。缺少原始科学图像时保留空框。

### 智能体框架

<a id="pair-metagpt-sop"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/metagpt-sop.webp"><img src="assets/ref/metagpt-sop.webp" width="100%" alt="MetaGPT · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/metagpt-sop/figure.pdf"><img src="assets/metagpt-sop.webp" width="100%" alt="MetaGPT · 图 1 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/metagpt-sop/">MetaGPT · 图 1</a></strong> · 智能体沿开发 SOP 协作<br><sub><a href="https://arxiv.org/abs/2308.00352">论文</a> · <a href="examples/metagpt-sop/draw.py">Python</a> · <a href="examples/metagpt-sop/figure.svg">SVG</a> · <a href="examples/metagpt-sop/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-metagpt-roles"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/metagpt-roles.webp"><img src="assets/ref/metagpt-roles.webp" width="100%" alt="MetaGPT · 图 3 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/metagpt-roles/figure.pdf"><img src="assets/metagpt-roles.webp" width="100%" alt="MetaGPT · 图 3 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/metagpt-roles/">MetaGPT · 图 3</a></strong> · 2048 游戏运行中各角色的输出<br><sub><a href="https://arxiv.org/abs/2308.00352">论文</a> · <a href="examples/metagpt-roles/draw.py">Python</a> · <a href="examples/metagpt-roles/figure.svg">SVG</a> · <a href="examples/metagpt-roles/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-swe-agent"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/swe-agent.webp"><img src="assets/ref/swe-agent.webp" width="100%" alt="SWE-agent · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/swe-agent/figure.pdf"><img src="assets/swe-agent.webp" width="100%" alt="SWE-agent · 图 1 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/swe-agent/">SWE-agent · 图 1</a></strong> · LM 智能体与计算机之间的智能体-计算机接口<br><sub><a href="https://arxiv.org/abs/2405.15793">论文</a> · <a href="examples/swe-agent/draw.py">Python</a> · <a href="examples/swe-agent/figure.svg">SVG</a> · <a href="examples/swe-agent/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-deepagent"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/deepagent.webp"><img src="assets/ref/deepagent.webp" width="100%" alt="DeepAgent · 图 3 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/deepagent/figure.pdf"><img src="assets/deepagent.webp" width="100%" alt="DeepAgent · 图 3 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/deepagent/">DeepAgent · 图 3</a></strong> · 含记忆折叠与 ToolPO 训练的框架<br><sub><a href="https://arxiv.org/abs/2510.21618">论文</a> · <a href="examples/deepagent/draw.py">Python</a> · <a href="examples/deepagent/figure.svg">SVG</a> · <a href="examples/deepagent/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-internagent"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/internagent.webp"><img src="assets/ref/internagent.webp" width="100%" alt="InternAgent · 图 2 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/internagent/figure.pdf"><img src="assets/internagent.webp" width="100%" alt="InternAgent · 图 2 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/internagent/">InternAgent · 图 2</a></strong> · 闭环科学家智能体的三项能力<br><sub><a href="https://arxiv.org/abs/2505.16938">论文</a> · <a href="examples/internagent/draw.py">Python</a> · <a href="examples/internagent/figure.svg">SVG</a> · <a href="examples/internagent/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-internagent-1.5"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/internagent-1.5.webp"><img src="assets/ref/internagent-1.5.webp" width="100%" alt="InternAgent-1.5 · 图 3 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/internagent-1.5/figure.pdf"><img src="assets/internagent-1.5.webp" width="100%" alt="InternAgent-1.5 · 图 3 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/internagent-1.5/">InternAgent-1.5 · 图 3</a></strong> · 生成、验证与演化三个子系统<br><sub><a href="https://arxiv.org/abs/2602.08990">论文</a> · <a href="examples/internagent-1.5/draw.py">Python</a> · <a href="examples/internagent-1.5/figure.svg">SVG</a> · <a href="examples/internagent-1.5/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-isc-framework"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/isc-framework.webp"><img src="assets/ref/isc-framework.webp" width="100%" alt="ISC · 图 2 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/isc-framework/figure.pdf"><img src="assets/isc-framework.webp" width="100%" alt="ISC · 图 2 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/isc-framework/">ISC · 图 2</a></strong> · 智能体工作区<br><sub><a href="https://arxiv.org/pdf/2603.23509v2#page=3">论文</a> · <a href="examples/isc-framework/draw.py">Python</a> · <a href="examples/isc-framework/figure.svg">SVG</a> · <a href="examples/isc-framework/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-isc-agents"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/isc-agents.webp"><img src="assets/ref/isc-agents.webp" width="100%" alt="ISC · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/isc-agents/figure.pdf"><img src="assets/isc-agents.webp" width="100%" alt="ISC · 图 1 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/isc-agents/">ISC · 图 1</a></strong> · 对话与自主编辑<br><sub><a href="https://arxiv.org/pdf/2603.23509v2#page=2">论文</a> · <a href="examples/isc-agents/draw.py">Python</a> · <a href="examples/isc-agents/figure.svg">SVG</a> · <a href="examples/isc-agents/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-agentoccam"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/agentoccam.webp"><img src="assets/ref/agentoccam.webp" width="100%" alt="AgentOccam · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/agentoccam/figure.pdf"><img src="assets/agentoccam.webp" width="100%" alt="AgentOccam · 图 1 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/agentoccam/">AgentOccam · 图 1</a></strong> · 动作与观察空间对齐<br><sub><a href="https://arxiv.org/abs/2410.13825">论文</a> · <a href="examples/agentoccam/draw.py">Python</a> · <a href="examples/agentoccam/figure.svg">SVG</a> · <a href="examples/agentoccam/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-cua-lite"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/cua-lite.webp"><img src="assets/ref/cua-lite.webp" width="100%" alt="CUA-Lite · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/cua-lite/figure.pdf"><img src="assets/cua-lite.webp" width="100%" alt="CUA-Lite · 图 1 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/cua-lite/">CUA-Lite · 图 1</a></strong> · 环境交互轨迹<br><sub><a href="https://arxiv.org/abs/2610.26071v1">论文</a> · <a href="examples/cua-lite/draw.py">Python</a> · <a href="examples/cua-lite/figure.svg">SVG</a> · <a href="examples/cua-lite/figure.pdf">PDF</a></sub></td></tr>
</table>

### 基准与数据流程

<a id="pair-multitrust"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/multitrust.webp"><img src="assets/ref/multitrust.webp" width="100%" alt="MultiTrust · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/multitrust/figure.pdf"><img src="assets/multitrust.webp" width="100%" alt="MultiTrust · 图 1 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/multitrust/">MultiTrust · 图 1</a></strong> · MultiTrust 基准的整体框架<br><sub><a href="https://arxiv.org/abs/2406.07057">论文</a> · <a href="examples/multitrust/draw.py">Python</a> · <a href="examples/multitrust/figure.svg">SVG</a> · <a href="examples/multitrust/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-medmemorybench"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/medmemorybench.webp"><img src="assets/ref/medmemorybench.webp" width="100%" alt="MedMemoryBench · 图 3 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/medmemorybench/figure.pdf"><img src="assets/medmemorybench.webp" width="100%" alt="MedMemoryBench · 图 3 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/medmemorybench/">MedMemoryBench · 图 3</a></strong> · 四阶段数据构建流程<br><sub><a href="https://arxiv.org/abs/2605.11814">论文</a> · <a href="examples/medmemorybench/draw.py">Python</a> · <a href="examples/medmemorybench/figure.svg">SVG</a> · <a href="examples/medmemorybench/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-stegomemory"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/stegomemory.webp"><img src="assets/ref/stegomemory.webp" width="100%" alt="StegoMemory · 图 3 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/stegomemory/figure.pdf"><img src="assets/stegomemory.webp" width="100%" alt="StegoMemory · 图 3 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/stegomemory/">StegoMemory · 图 3</a></strong> · 针对智能体记忆的攻击与基准<br><sub><a href="https://arxiv.org/abs/2610.04589">论文</a> · <a href="examples/stegomemory/draw.py">Python</a> · <a href="examples/stegomemory/figure.svg">SVG</a> · <a href="examples/stegomemory/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-litmus"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/litmus.webp"><img src="assets/ref/litmus.webp" width="100%" alt="LITMUS · 图 2 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/litmus/figure.pdf"><img src="assets/litmus.webp" width="100%" alt="LITMUS · 图 2 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/litmus/">LITMUS · 图 2</a></strong> · 数据集结构<br><sub><a href="https://arxiv.org/abs/2605.10779">论文</a> · <a href="examples/litmus/draw.py">Python</a> · <a href="examples/litmus/figure.svg">SVG</a> · <a href="examples/litmus/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-safepro-stages"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/safepro-stages.webp"><img src="assets/ref/safepro-stages.webp" width="100%" alt="SAFE-PRO · 图 2 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/safepro-stages/figure.pdf"><img src="assets/safepro-stages.webp" width="100%" alt="SAFE-PRO · 图 2 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/safepro-stages/">SAFE-PRO · 图 2</a></strong> · 六阶段流程<br><sub><a href="https://arxiv.org/abs/2610.22068">论文</a> · <a href="examples/safepro-stages/draw.py">Python</a> · <a href="examples/safepro-stages/figure.svg">SVG</a> · <a href="examples/safepro-stages/figure.pdf">PDF</a></sub></td></tr>
</table>

### 表格

<a id="pair-vsi-bench"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/vsi-bench.webp"><img src="assets/ref/vsi-bench.webp" width="100%" alt="VSI-Bench · 表 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/vsi-bench/figure.pdf"><img src="assets/vsi-bench.webp" width="100%" alt="VSI-Bench · 表 1 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/vsi-bench/">VSI-Bench · 表 1</a></strong> · 评测结果与雷达图<br><sub><a href="https://arxiv.org/abs/2412.14171">论文</a> · <a href="examples/vsi-bench/draw.py">Python</a> · <a href="examples/vsi-bench/figure.svg">SVG</a> · <a href="examples/vsi-bench/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-supergpqa"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/supergpqa.webp"><img src="assets/ref/supergpqa.webp" width="100%" alt="SuperGPQA · 表 14 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/supergpqa/figure.pdf"><img src="assets/supergpqa.webp" width="100%" alt="SuperGPQA · 表 14 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/supergpqa/">SuperGPQA · 表 14</a></strong> · 各子领域前五名模型<br><sub><a href="https://arxiv.org/abs/2502.14739">论文</a> · <a href="examples/supergpqa/draw.py">Python</a> · <a href="examples/supergpqa/figure.svg">SVG</a> · <a href="examples/supergpqa/figure.pdf">PDF</a></sub></td></tr>
</table>

### 多面板科学图

<a id="pair-scamper"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/scamper.webp"><img src="assets/ref/scamper.webp" width="100%" alt="SCAMPER · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/scamper/figure.pdf"><img src="assets/scamper.webp" width="100%" alt="SCAMPER · 图 1 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/scamper/">SCAMPER · 图 1</a></strong> · 四个训练阶段<br><sub><a href="https://arxiv.org/abs/2610.27279">论文</a> · <a href="examples/scamper/draw.py">Python</a> · <a href="examples/scamper/figure.svg">SVG</a> · <a href="examples/scamper/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-matinvent"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/matinvent.webp"><img src="assets/ref/matinvent.webp" width="100%" alt="MatInvent · 图 4 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/matinvent/figure.pdf"><img src="assets/matinvent.webp" width="100%" alt="MatInvent · 图 4 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/matinvent/">MatInvent · 图 4</a></strong> · 磁体设计：目标分布、优化进程与示例结构<br><sub><a href="https://www.nature.com/articles/s42256-026-01334-5">论文</a> · <a href="examples/matinvent/draw.py">Python</a> · <a href="examples/matinvent/figure.svg">SVG</a> · <a href="examples/matinvent/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-cell-synergy"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/cell-synergy.webp"><img src="assets/ref/cell-synergy.webp" width="100%" alt="Cell synergy · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/cell-synergy/figure.pdf"><img src="assets/cell-synergy.webp" width="100%" alt="Cell synergy · 图 1 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/cell-synergy/">Cell synergy · 图 1</a></strong> · CFM 中的融合：流程、下游任务与信息分解<br><sub><a href="https://www.nature.com/articles/s42256-026-01328-3">论文</a> · <a href="examples/cell-synergy/draw.py">Python</a> · <a href="examples/cell-synergy/figure.svg">SVG</a> · <a href="examples/cell-synergy/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-textgrad"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/textgrad.webp"><img src="assets/ref/textgrad.webp" width="100%" alt="TextGrad · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/textgrad/figure.pdf"><img src="assets/textgrad.webp" width="100%" alt="TextGrad · 图 1 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/textgrad/">TextGrad · 图 1</a></strong> · 语言梯度<br><sub><a href="https://www.nature.com/articles/s41586-025-08661-4">论文</a> · <a href="examples/textgrad/draw.py">Python</a> · <a href="examples/textgrad/figure.svg">SVG</a> · <a href="examples/textgrad/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-flow-grpo"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/flow-grpo.webp"><img src="assets/ref/flow-grpo.webp" width="100%" alt="AgentFlow · Flow-GRPO · 图 4 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/flow-grpo/tikz.pdf"><img src="assets/flow-grpo.webp" width="100%" alt="AgentFlow · Flow-GRPO · 图 4 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/flow-grpo/">AgentFlow · Flow-GRPO · 图 4</a></strong> · 分组轨迹与反馈<br><sub><a href="https://arxiv.org/abs/2510.05592">论文</a> · <a href="examples/flow-grpo/draw.tex">TikZ</a> · <a href="examples/flow-grpo/draw.py">Python 版</a> · <a href="examples/flow-grpo/tikz.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-safepro-loops"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/safepro-loops.webp"><img src="assets/ref/safepro-loops.webp" width="100%" alt="SAFE-PRO · 图 4 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/safepro-loops/figure.pdf"><img src="assets/safepro-loops.webp" width="100%" alt="SAFE-PRO · 图 4 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/safepro-loops/">SAFE-PRO · 图 4</a></strong> · 双层反馈<br><sub><a href="https://arxiv.org/abs/2610.22068">论文</a> · <a href="examples/safepro-loops/draw.py">Python</a> · <a href="examples/safepro-loops/figure.svg">SVG</a> · <a href="examples/safepro-loops/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="gallery"></a>

## 论文图模板

这些模板借鉴参考图的布局，文字、图标和示例内容可能有改写。左侧展示参考图，右侧是实际代码输出。网站图谱展示两个设计版本，PACE 暂无可核实的公开原图。

需要保留原图中的窗口、字体和图层时，使用原论文 PDF。例如 [GUI Agent Survey](examples/gui-agents/#reproduce-from-the-original-pdf) 的分层复刻命令。右侧仍展示独立模板的实际输出。

<p align="center">
  <a href="#systems"><strong>框架</strong></a> &nbsp;·&nbsp; <a href="#maps"><strong>图谱</strong></a> &nbsp;·&nbsp; <a href="#interfaces"><strong>交互</strong></a> &nbsp;·&nbsp; <a href="#training"><strong>训练</strong></a> &nbsp;·&nbsp; <a href="#datasets"><strong>数据集</strong></a> &nbsp;·&nbsp; <a href="#feedback"><strong>反馈</strong></a>
</p>

<a id="systems"></a>

### 01　框架与系统

<a id="pair-browsergym"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/browsergym.webp"><img src="assets/ref/browsergym.webp" width="100%" alt="BrowserGym · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/browsergym/figure.pdf"><img src="assets/browsergym.webp" width="100%" alt="BrowserGym · 图 1 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/browsergym/">BrowserGym · 图 1</a></strong> · 浏览器嵌套架构<br><sub><a href="https://arxiv.org/abs/2412.05467">论文</a> · <a href="examples/browsergym/draw.py">Python</a> · <a href="examples/browsergym/figure.svg">SVG</a> · <a href="examples/browsergym/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-pace"></a>

<table>
<tr><th width="50%">参考图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle">截图未公开<br><sub>尚未确认论文出处</sub></td>
<td align="center" valign="middle"><a href="examples/pace/figure.pdf"><img src="assets/pace.webp" width="100%" alt="PACE — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/pace/">PACE</a></strong> · 三段式模型编辑流程<br><sub><a href="examples/pace/draw.py">Python</a> · <a href="examples/pace/figure.svg">SVG</a> · <a href="examples/pace/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-agentflow"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/agentflow.webp"><img src="assets/ref/agentflow.webp" width="100%" alt="AgentFlow · 图 2 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/agentflow/figure.pdf"><img src="assets/agentflow.webp" width="100%" alt="AgentFlow · 图 2 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/agentflow/">AgentFlow · 图 2</a></strong> · 多轮交互<br><sub><a href="https://arxiv.org/abs/2510.05592">论文</a> · <a href="examples/agentflow/draw.py">Python</a> · <a href="examples/agentflow/figure.svg">SVG</a> · <a href="examples/agentflow/figure.pdf">PDF</a></sub></td></tr>
</table>

同类模板 · [模态融合与信息分解](#pair-cell-synergy)

<a id="maps"></a>

### 02　分类与图谱

<a id="pair-blenderworld"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/blenderworld.webp"><img src="assets/ref/blenderworld.webp" width="100%" alt="BlenderWorld · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/blenderworld/figure.pdf"><img src="assets/blenderworld.webp" width="100%" alt="BlenderWorld · 图 1 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/blenderworld/">BlenderWorld · 图 1</a></strong> · 设计任务旭日图<br><sub><a href="https://arxiv.org/abs/2610.23986">论文</a> · <a href="examples/blenderworld/draw.py">Python</a> · <a href="examples/blenderworld/figure.svg">SVG</a> · <a href="examples/blenderworld/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-airbench"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/airbench.webp"><img src="assets/ref/airbench.webp" width="100%" alt="AIR-Bench · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/airbench/figure.pdf"><img src="assets/airbench.webp" width="100%" alt="AIR-Bench · 图 1 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/airbench/">AIR-Bench · 图 1</a></strong> · 分层分类与覆盖对照<br><sub><a href="https://arxiv.org/abs/2407.17436">论文</a> · <a href="examples/airbench/draw.py">Python</a> · <a href="examples/airbench/figure.svg">SVG</a> · <a href="examples/airbench/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-epireal"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/epireal.webp"><img src="assets/ref/epireal.webp" width="100%" alt="EpiRealBench · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/epireal/figure.pdf"><img src="assets/epireal.webp" width="100%" alt="EpiRealBench · 图 1 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/epireal/">EpiRealBench · 图 1</a></strong> · 媒介样例墙<br><sub><a href="https://arxiv.org/abs/2610.11112">论文</a> · <a href="examples/epireal/draw.py">Python</a> · <a href="examples/epireal/figure.svg">SVG</a> · <a href="examples/epireal/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-browsesafe"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/browsesafe.webp"><img src="assets/ref/browsesafe.webp" width="100%" alt="BrowseSafe++ · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/browsesafe/figure.pdf"><img src="assets/browsesafe.webp" width="100%" alt="BrowseSafe++ · 图 1 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/browsesafe/">BrowseSafe++ · 图 1</a></strong> · 站点分区与四种页面视图<br><sub><a href="https://arxiv.org/abs/2610.17457">论文</a> · <a href="examples/browsesafe/draw.py">Python</a> · <a href="examples/browsesafe/figure.svg">SVG</a> · <a href="examples/browsesafe/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-site-atlas"></a>

<table>
<tr><th width="50%">早期版本</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/site-atlas.webp"><img src="assets/ref/site-atlas.webp" width="100%" alt="Website atlas — 早期版本"></a></td>
<td align="center" valign="middle"><a href="examples/site-atlas/figure.pdf"><img src="assets/site-atlas.webp" width="100%" alt="Website atlas — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/site-atlas/">Website atlas</a></strong> · 网站图谱<br><sub><a href="https://github.com/wuyoscar/code2fig/tree/718ab04/examples/site-atlas">早期源码</a> · <a href="examples/site-atlas/draw.py">Python</a> · <a href="examples/site-atlas/figure.svg">SVG</a> · <a href="examples/site-atlas/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-dtap"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/dtap.webp"><img src="assets/ref/dtap.webp" width="100%" alt="DTAP · 图 2 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/dtap/figure.pdf"><img src="assets/dtap.webp" width="100%" alt="DTAP · 图 2 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/dtap/">DTAP · 图 2</a></strong> · 环境与工具栏<br><sub><a href="https://arxiv.org/abs/2605.04808">论文</a> · <a href="examples/dtap/draw.py">Python</a> · <a href="examples/dtap/figure.svg">SVG</a> · <a href="examples/dtap/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="interfaces"></a>

### 03　界面与智能体轨迹

<a id="pair-osworld"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/osworld.webp"><img src="assets/ref/osworld.webp" width="100%" alt="OSWorld · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/osworld/figure.pdf"><img src="assets/osworld.webp" width="100%" alt="OSWorld · 图 1 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/osworld/">OSWorld · 图 1</a></strong> · 桌面操作轨迹<br><sub><a href="https://arxiv.org/abs/2404.07972">论文</a> · <a href="examples/osworld/draw.mjs">JavaScript</a> · <a href="examples/osworld/figure.svg">SVG</a> · <a href="examples/osworld/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-gui-agents"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/gui-agents.webp"><img src="assets/ref/gui-agents.webp" width="100%" alt="GUI agent survey · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/gui-agents/figure.pdf"><img src="assets/gui-agents.webp" width="100%" alt="GUI agent survey · 图 1 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/gui-agents/">GUI agent survey · 图 1</a></strong> · 跨应用文档工作流<br><sub><a href="https://arxiv.org/abs/2411.18279">论文</a> · <a href="examples/gui-agents/draw.py">Python</a> · <a href="examples/gui-agents/figure.svg">SVG</a> · <a href="examples/gui-agents/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-reflexion"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/reflexion.webp"><img src="assets/ref/reflexion.webp" width="100%" alt="Reflexion · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/reflexion/figure.pdf"><img src="assets/reflexion.webp" width="100%" alt="Reflexion · 图 1 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/reflexion/">Reflexion · 图 1</a></strong> · 三类任务的反思轨迹<br><sub><a href="https://arxiv.org/abs/2303.11366">论文</a> · <a href="examples/reflexion/draw.py">Python</a> · <a href="examples/reflexion/figure.svg">SVG</a> · <a href="examples/reflexion/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-swebench"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/swebench.webp"><img src="assets/ref/swebench.webp" width="100%" alt="SWE-bench · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/swebench/figure.pdf"><img src="assets/swebench.webp" width="100%" alt="SWE-bench · 图 1 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/swebench/">SWE-bench · 图 1</a></strong> · 问题、补丁与测试<br><sub><a href="https://arxiv.org/abs/2310.06770">论文</a> · <a href="examples/swebench/draw.py">Python</a> · <a href="examples/swebench/figure.svg">SVG</a> · <a href="examples/swebench/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="training"></a>

### 04　训练与表示

<a id="pair-pearl-tokens"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/pearl-tokens.webp"><img src="assets/ref/pearl-tokens.webp" width="100%" alt="PEARL · 图 2 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/pearl-tokens/figure.pdf"><img src="assets/pearl-tokens.webp" width="100%" alt="PEARL · 图 2 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/pearl-tokens/">PEARL · 图 2</a></strong> · 缓存前缀与采样序列<br><sub><a href="https://arxiv.org/abs/2611.05358v1">论文</a> · <a href="examples/pearl-tokens/draw.py">Python</a> · <a href="examples/pearl-tokens/figure.svg">SVG</a> · <a href="examples/pearl-tokens/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-pearl-overview"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/pearl-overview.webp"><img src="assets/ref/pearl-overview.webp" width="100%" alt="PEARL · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/pearl-overview/figure.pdf"><img src="assets/pearl-overview.webp" width="100%" alt="PEARL · 图 1 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/pearl-overview/">PEARL · 图 1</a></strong> · 行为、干预与评测<br><sub><a href="https://arxiv.org/abs/2611.05358v1">论文</a> · <a href="examples/pearl-overview/draw.py">Python</a> · <a href="examples/pearl-overview/figure.svg">SVG</a> · <a href="examples/pearl-overview/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-energy"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/energy.webp"><img src="assets/ref/energy.webp" width="100%" alt="Shaping Useful Noise · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/energy/figure.pdf"><img src="assets/energy.webp" width="100%" alt="Shaping Useful Noise · 图 1 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/energy/">Shaping Useful Noise · 图 1</a></strong> · 分布与等高线对照<br><sub><a href="https://arxiv.org/abs/2611.11962v1">论文</a> · <a href="examples/energy/draw.py">Python</a> · <a href="examples/energy/figure.svg">SVG</a> · <a href="examples/energy/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-refuse"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/refuse.webp"><img src="assets/ref/refuse.webp" width="100%" alt="ReFuse · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/refuse/figure.pdf"><img src="assets/refuse.webp" width="100%" alt="ReFuse · 图 1 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/refuse/">ReFuse · 图 1</a></strong> · 双路特征与决策阈值<br><sub><a href="https://arxiv.org/abs/2611.10258v1">论文</a> · <a href="examples/refuse/draw.py">Python</a> · <a href="examples/refuse/figure.svg">SVG</a> · <a href="examples/refuse/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-deception"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/deception.webp"><img src="assets/ref/deception.webp" width="100%" alt="DeceptionBench · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/deception/figure.pdf"><img src="assets/deception.webp" width="100%" alt="DeceptionBench · 图 1 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/deception/">DeceptionBench · 图 1</a></strong> · 双轴分级金字塔<br><sub><a href="https://arxiv.org/abs/2510.15501v2">论文</a> · <a href="examples/deception/draw.py">Python</a> · <a href="examples/deception/figure.svg">SVG</a> · <a href="examples/deception/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="datasets"></a>

### 05　数据集构建与审核

<a id="pair-mmjailbench"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/mmjailbench.webp"><img src="assets/ref/mmjailbench.webp" width="100%" alt="MMJailBench · 图 2 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/mmjailbench/figure.pdf"><img src="assets/mmjailbench.webp" width="100%" alt="MMJailBench · 图 2 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/mmjailbench/">MMJailBench · 图 2</a></strong> · 基准构建与评测<br><sub><a href="https://arxiv.org/abs/2608.25490">论文</a> · <a href="examples/mmjailbench/draw.py">Python</a> · <a href="examples/mmjailbench/figure.svg">SVG</a> · <a href="examples/mmjailbench/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-obligation"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/obligation.webp"><img src="assets/ref/obligation.webp" width="100%" alt="ObligationBench · 图 4 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/obligation/figure.pdf"><img src="assets/obligation.webp" width="100%" alt="ObligationBench · 图 4 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/obligation/">ObligationBench · 图 4</a></strong> · 并行人工复核<br><sub><a href="https://arxiv.org/abs/2610.11773">论文</a> · <a href="examples/obligation/draw.py">Python</a> · <a href="examples/obligation/figure.svg">SVG</a> · <a href="examples/obligation/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-wildteaming"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/wildteaming.webp"><img src="assets/ref/wildteaming.webp" width="100%" alt="WildTeaming · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/wildteaming/figure.pdf"><img src="assets/wildteaming.webp" width="100%" alt="WildTeaming · 图 1 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/wildteaming/">WildTeaming · 图 1</a></strong> · 挖掘与组合的双栏布局<br><sub><a href="https://arxiv.org/abs/2406.18510">论文</a> · <a href="examples/wildteaming/draw.py">Python</a> · <a href="examples/wildteaming/figure.svg">SVG</a> · <a href="examples/wildteaming/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-asb"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/asb.webp"><img src="assets/ref/asb.webp" width="100%" alt="ASB · 图 3 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/asb/figure.pdf"><img src="assets/asb.webp" width="100%" alt="ASB · 图 3 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/asb/">ASB · 图 3</a></strong> · 四种智能体配置对照<br><sub><a href="https://arxiv.org/abs/2410.02644">论文</a> · <a href="examples/asb/draw.py">Python</a> · <a href="examples/asb/figure.svg">SVG</a> · <a href="examples/asb/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="feedback"></a>

### 06　多面板图与反馈回路

<a id="pair-gmai"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/gmai.webp"><img src="assets/ref/gmai.webp" width="100%" alt="GMAI-MMBench · 图 2 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/gmai/figure.pdf"><img src="assets/gmai.webp" width="100%" alt="GMAI-MMBench · 图 2 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/gmai/">GMAI-MMBench · 图 2</a></strong> · 人体轮廓标注<br><sub><a href="https://arxiv.org/abs/2408.03361">论文</a> · <a href="examples/gmai/draw.py">Python</a> · <a href="examples/gmai/figure.svg">SVG</a> · <a href="examples/gmai/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-saver"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/saver.webp"><img src="assets/ref/saver.webp" width="100%" alt="SAVER · 图 2 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/saver/figure.pdf"><img src="assets/saver.webp" width="100%" alt="SAVER · 图 2 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/saver/">SAVER · 图 2</a></strong> · 治理框架<br><sub><a href="https://arxiv.org/abs/2610.00093">论文</a> · <a href="examples/saver/draw.py">Python</a> · <a href="examples/saver/figure.svg">SVG</a> · <a href="examples/saver/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-webthinker"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/webthinker.webp"><img src="assets/ref/webthinker.webp" width="100%" alt="WebThinker · 图 3 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/webthinker/figure.pdf"><img src="assets/webthinker.webp" width="100%" alt="WebThinker · 图 3 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/webthinker/">WebThinker · 图 3</a></strong> · 推理、检索与写作嵌套流程<br><sub><a href="https://arxiv.org/abs/2504.21776">论文</a> · <a href="examples/webthinker/draw.py">Python</a> · <a href="examples/webthinker/figure.svg">SVG</a> · <a href="examples/webthinker/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-trustvau"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/trustvau.webp"><img src="assets/ref/trustvau.webp" width="100%" alt="TrustVAU · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/trustvau/figure.pdf"><img src="assets/trustvau.webp" width="100%" alt="TrustVAU · 图 1 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/trustvau/">TrustVAU · 图 1</a></strong> · 从描述到匹配<br><sub><a href="https://openreview.net/forum?id=7waVdY1WmW">论文</a> · <a href="examples/trustvau/draw.py">Python</a> · <a href="examples/trustvau/figure.svg">SVG</a> · <a href="examples/trustvau/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="cite"></a>

---

论文出处和引用信息见各图的案例页。使用原研究的方法或结果时，请引用对应论文。

<p align="center">
  <a href="docs/reproduction.md"><strong>复验记录</strong></a> &nbsp;·&nbsp; <a href="icons/NOTICE.md"><strong>图标来源</strong></a> &nbsp;·&nbsp; <a href="https://github.com/wuyoscar/GPT-Image2-Skill"><strong>GPT&nbsp;Image&nbsp;Skill</strong></a> &nbsp;·&nbsp; <a href="#top"><strong>回到顶部</strong></a>
</p>
