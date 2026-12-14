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
  <a href="#reproductions"><strong>论文复刻</strong></a> · <a href="#gallery"><strong>创作模板</strong></a> · <a href="#icons"><strong>图标</strong></a> · <a href="#install"><strong>安装与更新</strong></a> · <a href="README.md"><strong>English</strong></a>
</p>

<p align="center">
  从论文 PDF 复刻可编辑的图，或把你的研究想法画成方法框架图。
</p>

[![左为论文原图，右为代码生成图。点击打开完整对照 PDF。](assets/overview.webp)](assets/overview.pdf)

<p align="center">
  <a href="assets/overview.pdf"><strong>完整对照&nbsp;PDF</strong></a> &nbsp;·&nbsp; <a href="examples/safepro-stages/draw.py"><strong>Python</strong></a> &nbsp;·&nbsp; <a href="examples/osworld/template/draw.mjs"><strong>JS</strong></a> &nbsp;·&nbsp; <a href="examples/flow-grpo/template/draw.tex"><strong>TikZ</strong></a>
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

每张图下方都有 **ZIP**。解压后进入同名文件夹，运行下面的命令生成 **figure.pdf**。例如 [GUI Agent Survey 单图包](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/gui-agents/rebuild.zip)。

```sh
uv run draw.py
```

[uv](https://docs.astral.sh/uv/) 首次可能联网安装依赖。字体子集、图像和绘制指令都在包内，无需下载论文或另装字体。打开 `inventory.json` 查看各组命令、字号、字重和图像坐标。新增字符可能需要另选字体。

[原生 PDF 与 PPT 操作说明](skills/code2fig-reproduce/references/workflow.md)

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

点击图片放大。标为「分层复刻」的右图来自原始 PDF 图层，下载 ZIP 即可在本地生成 PDF。独立模板另列，可能简化细节。

### 智能体框架

<a id="pair-metagpt-sop"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/metagpt-sop.webp"><img src="assets/ref/metagpt-sop.webp" width="100%" alt="MetaGPT · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/metagpt-sop/figure.pdf"><img src="assets/metagpt-sop.webp" width="100%" alt="MetaGPT · 图 1 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/metagpt-sop/">MetaGPT · 图 1</a></strong> · 智能体沿开发 SOP 协作<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/metagpt-sop/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2308.00352">论文</a> · <a href="examples/metagpt-sop/draw.py">Python</a> · <a href="examples/metagpt-sop/figure.svg">SVG</a> · <a href="examples/metagpt-sop/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-metagpt-roles"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/metagpt-roles.webp"><img src="assets/ref/metagpt-roles.webp" width="100%" alt="MetaGPT · 图 3 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/metagpt-roles/figure.pdf"><img src="assets/metagpt-roles.webp" width="100%" alt="MetaGPT · 图 3 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/metagpt-roles/">MetaGPT · 图 3</a></strong> · 2048 游戏运行中各角色的输出<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/metagpt-roles/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2308.00352">论文</a> · <a href="examples/metagpt-roles/draw.py">Python</a> · <a href="examples/metagpt-roles/figure.svg">SVG</a> · <a href="examples/metagpt-roles/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-swe-agent"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/swe-agent.webp"><img src="assets/ref/swe-agent.webp" width="100%" alt="SWE-agent · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/swe-agent.png"><img src="assets/rebuilt/swe-agent.png" width="100%" alt="SWE-agent · 图 1 — 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/swe-agent/">SWE-agent · 图 1</a></strong> · LM 智能体与计算机之间的智能体-计算机接口<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/swe-agent/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2405.15793">论文</a> · <a href="examples/swe-agent/draw.py">Python</a> · <a href="assets/rebuilt/swe-agent.png">PNG</a> · <a href="examples/swe-agent/#standalone-template">独立模板</a></sub></td></tr>
</table>

<a id="pair-deepagent"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/deepagent.webp"><img src="assets/ref/deepagent.webp" width="100%" alt="DeepAgent · 图 3 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/deepagent.png"><img src="assets/rebuilt/deepagent.png" width="100%" alt="DeepAgent · 图 3 — 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/deepagent/">DeepAgent · 图 3</a></strong> · 含记忆折叠与 ToolPO 训练的框架<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/deepagent/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2510.21618">论文</a> · <a href="examples/deepagent/draw.py">Python</a> · <a href="assets/rebuilt/deepagent.png">PNG</a> · <a href="examples/deepagent/#standalone-template">独立模板</a></sub></td></tr>
</table>

<a id="pair-internagent"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/internagent.webp"><img src="assets/ref/internagent.webp" width="100%" alt="InternAgent · 图 2 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/internagent.png"><img src="assets/rebuilt/internagent.png" width="100%" alt="InternAgent · 图 2 — 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/internagent/">InternAgent · 图 2</a></strong> · 闭环科学家智能体的三项能力<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/internagent/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2505.16938">论文</a> · <a href="examples/internagent/draw.py">Python</a> · <a href="assets/rebuilt/internagent.png">PNG</a> · <a href="examples/internagent/#standalone-template">独立模板</a></sub></td></tr>
</table>

<a id="pair-internagent-1.5"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/internagent-1.5.webp"><img src="assets/ref/internagent-1.5.webp" width="100%" alt="InternAgent-1.5 · 图 3 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/internagent-1.5.png"><img src="assets/rebuilt/internagent-1.5.png" width="100%" alt="InternAgent-1.5 · 图 3 — 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/internagent-1.5/">InternAgent-1.5 · 图 3</a></strong> · 生成、验证与演化三个子系统<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/internagent-1.5/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2602.08990">论文</a> · <a href="examples/internagent-1.5/draw.py">Python</a> · <a href="assets/rebuilt/internagent-1.5.png">PNG</a> · <a href="examples/internagent-1.5/#standalone-template">独立模板</a></sub></td></tr>
</table>

<a id="pair-isc-framework"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/isc-framework.webp"><img src="assets/ref/isc-framework.webp" width="100%" alt="ISC · 图 2 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/isc-framework.png"><img src="assets/rebuilt/isc-framework.png" width="100%" alt="isc-framework · 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/isc-framework/">ISC · 图 2</a></strong> · 智能体工作区<br><sub><a href="https://arxiv.org/pdf/2603.23509v2#page=3">论文</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/isc-framework/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/isc-framework/draw.py">Python</a> · <a href="assets/rebuilt/isc-framework.png">PNG</a> · <a href="examples/isc-framework/#standalone-template">独立模板</a></sub></td></tr>
</table>

<a id="pair-isc-agents"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/isc-agents.webp"><img src="assets/ref/isc-agents.webp" width="100%" alt="ISC · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/isc-agents.png"><img src="assets/rebuilt/isc-agents.png" width="100%" alt="isc-agents · 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/isc-agents/">ISC · 图 1</a></strong> · 对话与自主编辑<br><sub><a href="https://arxiv.org/pdf/2603.23509v2#page=2">论文</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/isc-agents/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/isc-agents/draw.py">Python</a> · <a href="assets/rebuilt/isc-agents.png">PNG</a> · <a href="examples/isc-agents/#standalone-template">独立模板</a></sub></td></tr>
</table>

<a id="pair-agentoccam"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/agentoccam.webp"><img src="assets/ref/agentoccam.webp" width="100%" alt="AgentOccam · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/agentoccam.png"><img src="assets/rebuilt/agentoccam.png" width="100%" alt="agentoccam · 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/agentoccam/">AgentOccam · 图 1</a></strong> · 动作与观察空间对齐<br><sub><a href="https://arxiv.org/abs/2410.13825">论文</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/agentoccam/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/agentoccam/draw.py">Python</a> · <a href="assets/rebuilt/agentoccam.png">PNG</a> · <a href="examples/agentoccam/#standalone-template">独立模板</a></sub></td></tr>
</table>

<a id="pair-cua-lite"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/cua-lite.webp"><img src="assets/ref/cua-lite.webp" width="100%" alt="CUA-Lite · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/cua-lite.png"><img src="assets/rebuilt/cua-lite.png" width="100%" alt="cua-lite · 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/cua-lite/">CUA-Lite · 图 1</a></strong> · 环境交互轨迹<br><sub><a href="https://arxiv.org/abs/2610.26071v1">论文</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/cua-lite/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/cua-lite/draw.py">Python</a> · <a href="assets/rebuilt/cua-lite.png">PNG</a> · <a href="examples/cua-lite/#standalone-template">独立模板</a></sub></td></tr>
</table>

### 基准与数据流程

<a id="pair-multitrust"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/multitrust.webp"><img src="assets/ref/multitrust.webp" width="100%" alt="MultiTrust · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/multitrust.png"><img src="assets/rebuilt/multitrust.png" width="100%" alt="MultiTrust · 图 1 — 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/multitrust/">MultiTrust · 图 1</a></strong> · MultiTrust 基准的整体框架<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/multitrust/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2406.07057">论文</a> · <a href="examples/multitrust/draw.py">Python</a> · <a href="assets/rebuilt/multitrust.png">PNG</a> · <a href="examples/multitrust/#standalone-template">独立模板</a></sub></td></tr>
</table>

<a id="pair-medmemorybench"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/medmemorybench.webp"><img src="assets/ref/medmemorybench.webp" width="100%" alt="MedMemoryBench · 图 3 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/medmemorybench.png"><img src="assets/rebuilt/medmemorybench.png" width="100%" alt="MedMemoryBench · 图 3 — 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/medmemorybench/">MedMemoryBench · 图 3</a></strong> · 四阶段数据构建流程<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/medmemorybench/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2605.11814">论文</a> · <a href="examples/medmemorybench/draw.py">Python</a> · <a href="assets/rebuilt/medmemorybench.png">PNG</a> · <a href="examples/medmemorybench/#standalone-template">独立模板</a></sub></td></tr>
</table>

<a id="pair-stegomemory"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/stegomemory.webp"><img src="assets/ref/stegomemory.webp" width="100%" alt="StegoMemory · 图 3 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/stegomemory.png"><img src="assets/rebuilt/stegomemory.png" width="100%" alt="StegoMemory · 图 3 — 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/stegomemory/">StegoMemory · 图 3</a></strong> · 针对智能体记忆的攻击与基准<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/stegomemory/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2610.04589">论文</a> · <a href="examples/stegomemory/draw.py">Python</a> · <a href="assets/rebuilt/stegomemory.png">PNG</a> · <a href="examples/stegomemory/#standalone-template">独立模板</a></sub></td></tr>
</table>

<a id="pair-litmus"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/litmus.webp"><img src="assets/ref/litmus.webp" width="100%" alt="LITMUS · 图 2 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/litmus.png"><img src="assets/rebuilt/litmus.png" width="100%" alt="litmus · 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/litmus/">LITMUS · 图 2</a></strong> · 数据集结构<br><sub><a href="https://arxiv.org/abs/2605.10779">论文</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/litmus/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/litmus/draw.py">Python</a> · <a href="assets/rebuilt/litmus.png">PNG</a> · <a href="examples/litmus/#standalone-template">独立模板</a></sub><br><img src="assets/rebuilt/litmus.svg" alt="#cc5652 #f2d624 #a0c18e #b597c3 #e8dac4" title="#cc5652 #f2d624 #a0c18e #b597c3 #e8dac4" width="134"></td></tr>
</table>

<a id="pair-safepro-stages"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/safepro-stages.webp"><img src="assets/ref/safepro-stages.webp" width="100%" alt="SAFE-PRO · 图 2 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/safepro-stages/figure.pdf"><img src="assets/safepro-stages.webp" width="100%" alt="SAFE-PRO · 图 2 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/safepro-stages/">SAFE-PRO · 图 2</a></strong> · 六阶段流程<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/safepro-stages/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2610.22068">论文</a> · <a href="examples/safepro-stages/draw.py">Python</a> · <a href="examples/safepro-stages/figure.svg">SVG</a> · <a href="examples/safepro-stages/figure.pdf">PDF</a></sub></td></tr>
</table>

### 表格

<a id="pair-vsi-bench"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/vsi-bench.webp"><img src="assets/ref/vsi-bench.webp" width="100%" alt="VSI-Bench · 表 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/vsi-bench.png"><img src="assets/rebuilt/vsi-bench.png" width="100%" alt="VSI-Bench · 表 1 — 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/vsi-bench/">VSI-Bench · 表 1</a></strong> · 评测结果与雷达图<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/vsi-bench/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2412.14171">论文</a> · <a href="examples/vsi-bench/draw.py">Python</a> · <a href="assets/rebuilt/vsi-bench.png">PNG</a> · <a href="examples/vsi-bench/#standalone-template">独立模板</a></sub></td></tr>
</table>

<a id="pair-supergpqa"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/supergpqa.webp"><img src="assets/ref/supergpqa.webp" width="100%" alt="SuperGPQA · 表 14 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/supergpqa.png"><img src="assets/rebuilt/supergpqa.png" width="100%" alt="SuperGPQA · 表 14 — 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/supergpqa/">SuperGPQA · 表 14</a></strong> · 各子领域前五名模型<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/supergpqa/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2502.14739">论文</a> · <a href="examples/supergpqa/draw.py">Python</a> · <a href="assets/rebuilt/supergpqa.png">PNG</a> · <a href="examples/supergpqa/#standalone-template">独立模板</a></sub></td></tr>
</table>

### 多面板科学图

<a id="pair-scamper"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/scamper.webp"><img src="assets/ref/scamper.webp" width="100%" alt="SCAMPER · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/scamper.png"><img src="assets/rebuilt/scamper.png" width="100%" alt="SCAMPER · 图 1 — 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/scamper/">SCAMPER · 图 1</a></strong> · 四个训练阶段<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/scamper/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2610.27279">论文</a> · <a href="examples/scamper/draw.py">Python</a> · <a href="assets/rebuilt/scamper.png">PNG</a> · <a href="examples/scamper/#standalone-template">独立模板</a></sub></td></tr>
</table>

<a id="pair-matinvent"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/matinvent.webp"><img src="assets/ref/matinvent.webp" width="100%" alt="MatInvent · 图 4 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/matinvent.png"><img src="assets/rebuilt/matinvent.png" width="100%" alt="MatInvent · 图 4 — 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/matinvent/">MatInvent · 图 4</a></strong> · 磁体设计：目标分布、优化进程与示例结构<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/matinvent/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://www.nature.com/articles/s42256-026-01334-5">论文</a> · <a href="examples/matinvent/draw.py">Python</a> · <a href="assets/rebuilt/matinvent.png">PNG</a> · <a href="examples/matinvent/#standalone-template">独立模板</a></sub></td></tr>
</table>

<a id="pair-cell-synergy"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/cell-synergy.webp"><img src="assets/ref/cell-synergy.webp" width="100%" alt="Cell synergy · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/cell-synergy.png"><img src="assets/rebuilt/cell-synergy.png" width="100%" alt="cell-synergy · 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/cell-synergy/">Cell synergy · 图 1</a></strong> · CFM 中的融合：流程、下游任务与信息分解<br><sub><a href="https://www.nature.com/articles/s42256-026-01328-3">论文</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/cell-synergy/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/cell-synergy/draw.py">Python</a> · <a href="assets/rebuilt/cell-synergy.png">PNG</a> · <a href="examples/cell-synergy/#standalone-template">独立模板</a></sub></td></tr>
</table>

<a id="pair-textgrad"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/textgrad.webp"><img src="assets/ref/textgrad.webp" width="100%" alt="TextGrad · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/textgrad/figure.pdf"><img src="assets/textgrad.webp" width="100%" alt="TextGrad · 图 1 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/textgrad/">TextGrad · 图 1</a></strong> · 语言梯度<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/textgrad/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://www.nature.com/articles/s41586-025-08661-4">论文</a> · <a href="examples/textgrad/draw.py">Python</a> · <a href="examples/textgrad/figure.svg">SVG</a> · <a href="examples/textgrad/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-flow-grpo"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/flow-grpo.webp"><img src="assets/ref/flow-grpo.webp" width="100%" alt="AgentFlow · Flow-GRPO · 图 4 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/flow-grpo.png"><img src="assets/rebuilt/flow-grpo.png" width="100%" alt="flow-grpo · 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/flow-grpo/">AgentFlow · Flow-GRPO · 图 4</a></strong> · 分组轨迹与反馈<br><sub><a href="https://arxiv.org/abs/2510.05592">论文</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/flow-grpo/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/flow-grpo/draw.py">Python</a> · <a href="assets/rebuilt/flow-grpo.png">PNG</a> · <a href="examples/flow-grpo/#standalone-template">独立模板</a></sub></td></tr>
</table>

<a id="pair-safepro-loops"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/safepro-loops.webp"><img src="assets/ref/safepro-loops.webp" width="100%" alt="SAFE-PRO · 图 4 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="examples/safepro-loops/figure.pdf"><img src="assets/safepro-loops.webp" width="100%" alt="SAFE-PRO · 图 4 — 代码生成"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/safepro-loops/">SAFE-PRO · 图 4</a></strong> · 双层反馈<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/safepro-loops/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2610.22068">论文</a> · <a href="examples/safepro-loops/draw.py">Python</a> · <a href="examples/safepro-loops/figure.svg">SVG</a> · <a href="examples/safepro-loops/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="gallery"></a>

## 论文图模板

「分层复刻」使用原文件中的字体和图像，已在两档尺寸下核对 [RGB 像素](assets/rebuilt/checks.json)。「代码生成」是仍有差异的重绘版。PACE 仅展示模板。

<p align="center">
  <a href="#systems"><strong>框架</strong></a> &nbsp;·&nbsp; <a href="#maps"><strong>图谱</strong></a> &nbsp;·&nbsp; <a href="#interfaces"><strong>交互</strong></a> &nbsp;·&nbsp; <a href="#training"><strong>训练</strong></a> &nbsp;·&nbsp; <a href="#datasets"><strong>数据集</strong></a> &nbsp;·&nbsp; <a href="#feedback"><strong>反馈</strong></a>
</p>

<a id="systems"></a>

### 01　框架与系统

<a id="pair-browsergym"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/browsergym.webp"><img src="assets/ref/browsergym.webp" width="100%" alt="BrowserGym · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/browsergym.png"><img src="assets/rebuilt/browsergym.png" width="100%" alt="browsergym · 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/browsergym/">BrowserGym · 图 1</a></strong> · 浏览器嵌套架构<br><sub><a href="https://arxiv.org/abs/2412.05467">论文</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/browsergym/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/browsergym/draw.py">Python</a> · <a href="assets/rebuilt/browsergym.png">PNG</a> · <a href="examples/browsergym/#standalone-template">独立模板</a></sub><br><img src="assets/rebuilt/browsergym.svg" alt="#1cc13d #7e8e96 #ff5752 #fdb538 #d1e8f2" title="#1cc13d #7e8e96 #ff5752 #fdb538 #d1e8f2" width="134"></td></tr>
</table>

<a id="pair-pace"></a>

<p align="center"><a href="examples/pace/figure.pdf"><img src="assets/pace.webp" width="78%" alt="PACE · 独立模板"></a></p>
<p align="center"><strong><a href="examples/pace/">PACE</a></strong> · 三段式模型编辑流程<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/pace/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/pace/draw.py">Python</a> · <a href="examples/pace/figure.svg">SVG</a> · <a href="examples/pace/figure.pdf">PDF</a></sub></p>

<a id="pair-agentflow"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/agentflow.webp"><img src="assets/ref/agentflow.webp" width="100%" alt="AgentFlow · 图 2 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/agentflow.png"><img src="assets/rebuilt/agentflow.png" width="100%" alt="agentflow · 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/agentflow/">AgentFlow · 图 2</a></strong> · 多轮交互<br><sub><a href="https://arxiv.org/abs/2510.05592">论文</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/agentflow/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/agentflow/draw.py">Python</a> · <a href="assets/rebuilt/agentflow.png">PNG</a> · <a href="examples/agentflow/#standalone-template">独立模板</a></sub></td></tr>
</table>

同类模板 · [模态融合与信息分解](#pair-cell-synergy)

<a id="maps"></a>

### 02　分类与图谱

<a id="pair-blenderworld"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/blenderworld.webp"><img src="assets/ref/blenderworld.webp" width="100%" alt="BlenderWorld · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/blenderworld.png"><img src="assets/rebuilt/blenderworld.png" width="100%" alt="blenderworld · 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/blenderworld/">BlenderWorld · 图 1</a></strong> · 设计任务旭日图<br><sub><a href="https://arxiv.org/abs/2610.23986">论文</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/blenderworld/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/blenderworld/draw.py">Python</a> · <a href="assets/rebuilt/blenderworld.png">PNG</a> · <a href="examples/blenderworld/#standalone-template">独立模板</a></sub></td></tr>
</table>

<a id="pair-airbench"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/airbench.webp"><img src="assets/ref/airbench.webp" width="100%" alt="AIR-Bench · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/airbench.png"><img src="assets/rebuilt/airbench.png" width="100%" alt="airbench · 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/airbench/">AIR-Bench · 图 1</a></strong> · 分层分类与覆盖对照<br><sub><a href="https://arxiv.org/abs/2407.17436">论文</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/airbench/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/airbench/draw.py">Python</a> · <a href="assets/rebuilt/airbench.png">PNG</a> · <a href="examples/airbench/#standalone-template">独立模板</a></sub><br><img src="assets/rebuilt/airbench.svg" alt="#6a6f82 #95a3b8 #f2aa84 #bbcce6 #f8d0bb" title="#6a6f82 #95a3b8 #f2aa84 #bbcce6 #f8d0bb" width="134"></td></tr>
</table>

<a id="pair-epireal"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/epireal.webp"><img src="assets/ref/epireal.webp" width="100%" alt="EpiRealBench · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/epireal.png"><img src="assets/rebuilt/epireal.png" width="100%" alt="epireal · 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/epireal/">EpiRealBench · 图 1</a></strong> · 媒介样例墙<br><sub><a href="https://arxiv.org/abs/2610.11112">论文</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/epireal/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/epireal/draw.py">Python</a> · <a href="assets/rebuilt/epireal.png">PNG</a> · <a href="examples/epireal/#standalone-template">独立模板</a></sub></td></tr>
</table>

<a id="pair-browsesafe"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/browsesafe.webp"><img src="assets/ref/browsesafe.webp" width="100%" alt="BrowseSafe++ · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/browsesafe.png"><img src="assets/rebuilt/browsesafe.png" width="100%" alt="browsesafe · 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/browsesafe/">BrowseSafe++ · 图 1</a></strong> · 站点分区与四种页面视图<br><sub><a href="https://arxiv.org/abs/2610.17457">论文</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/browsesafe/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/browsesafe/draw.py">Python</a> · <a href="assets/rebuilt/browsesafe.png">PNG</a> · <a href="examples/browsesafe/#standalone-template">独立模板</a></sub></td></tr>
</table>

<a id="pair-site-atlas"></a>

<table>
<tr><th width="50%">早期版本</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/site-atlas.webp"><img src="assets/ref/site-atlas.webp" width="100%" alt="Website atlas — 早期版本"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/site-atlas.png"><img src="assets/rebuilt/site-atlas.png" width="100%" alt="site-atlas · 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/site-atlas/">Website atlas</a></strong> · 网站图谱<br><sub><a href="https://github.com/wuyoscar/code2fig/tree/718ab04/examples/site-atlas">早期源码</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/site-atlas/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/site-atlas/draw.py">Python</a> · <a href="assets/rebuilt/site-atlas.png">PNG</a> · <a href="examples/site-atlas/#standalone-template">独立模板</a></sub></td></tr>
</table>

<a id="pair-dtap"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/dtap.webp"><img src="assets/ref/dtap.webp" width="100%" alt="DTAP · 图 2 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/dtap.png"><img src="assets/rebuilt/dtap.png" width="100%" alt="dtap · 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/dtap/">DTAP · 图 2</a></strong> · 环境与工具栏<br><sub><a href="https://arxiv.org/abs/2605.04808">论文</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/dtap/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/dtap/draw.py">Python</a> · <a href="assets/rebuilt/dtap.png">PNG</a> · <a href="examples/dtap/#standalone-template">独立模板</a></sub></td></tr>
</table>

<a id="interfaces"></a>

### 03　界面与智能体轨迹

<a id="pair-osworld"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/osworld.webp"><img src="assets/ref/osworld.webp" width="100%" alt="OSWorld · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/osworld.png"><img src="assets/rebuilt/osworld.png" width="100%" alt="osworld · 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/osworld/">OSWorld · 图 1</a></strong> · 桌面操作轨迹<br><sub><a href="https://arxiv.org/abs/2404.07972">论文</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/osworld/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/osworld/draw.py">Python</a> · <a href="assets/rebuilt/osworld.png">PNG</a> · <a href="examples/osworld/#standalone-template">独立模板</a></sub></td></tr>
</table>

<a id="pair-gui-agents"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/gui-agents.webp"><img src="assets/ref/gui-agents.webp" width="100%" alt="GUI agent survey · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/gui-agents.png"><img src="assets/rebuilt/gui-agents.png" width="100%" alt="gui-agents · 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/gui-agents/">GUI agent survey · 图 1</a></strong> · 跨应用文档工作流<br><sub><a href="https://arxiv.org/abs/2411.18279">论文</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/gui-agents/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/gui-agents/draw.py">Python</a> · <a href="assets/rebuilt/gui-agents.png">PNG</a> · <a href="examples/gui-agents/#standalone-template">独立模板</a></sub></td></tr>
</table>

<a id="pair-reflexion"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/reflexion.webp"><img src="assets/ref/reflexion.webp" width="100%" alt="Reflexion · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/reflexion.png"><img src="assets/rebuilt/reflexion.png" width="100%" alt="reflexion · 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/reflexion/">Reflexion · 图 1</a></strong> · 三类任务的反思轨迹<br><sub><a href="https://arxiv.org/abs/2303.11366">论文</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/reflexion/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/reflexion/draw.py">Python</a> · <a href="assets/rebuilt/reflexion.png">PNG</a> · <a href="examples/reflexion/#standalone-template">独立模板</a></sub></td></tr>
</table>

<a id="pair-swebench"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/swebench.webp"><img src="assets/ref/swebench.webp" width="100%" alt="SWE-bench · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/swebench.png"><img src="assets/rebuilt/swebench.png" width="100%" alt="swebench · 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/swebench/">SWE-bench · 图 1</a></strong> · 问题、补丁与测试<br><sub><a href="https://arxiv.org/abs/2310.06770">论文</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/swebench/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/swebench/draw.py">Python</a> · <a href="assets/rebuilt/swebench.png">PNG</a> · <a href="examples/swebench/#standalone-template">独立模板</a></sub></td></tr>
</table>

<a id="training"></a>

### 04　训练与表示

<a id="pair-pearl-tokens"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/pearl-tokens.webp"><img src="assets/ref/pearl-tokens.webp" width="100%" alt="PEARL · 图 2 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/pearl-tokens.png"><img src="assets/rebuilt/pearl-tokens.png" width="100%" alt="pearl-tokens · 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/pearl-tokens/">PEARL · 图 2</a></strong> · 缓存前缀与采样序列<br><sub><a href="https://arxiv.org/abs/2611.05358v1">论文</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/pearl-tokens/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/pearl-tokens/draw.py">Python</a> · <a href="assets/rebuilt/pearl-tokens.png">PNG</a> · <a href="examples/pearl-tokens/#standalone-template">独立模板</a></sub><br><img src="assets/rebuilt/pearl-tokens.svg" alt="#b4523f #6b727f #4c7ad8 #e4816d #9fb7ea" title="#b4523f #6b727f #4c7ad8 #e4816d #9fb7ea" width="134"></td></tr>
</table>

<a id="pair-pearl-overview"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/pearl-overview.webp"><img src="assets/ref/pearl-overview.webp" width="100%" alt="PEARL · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/pearl-overview.png"><img src="assets/rebuilt/pearl-overview.png" width="100%" alt="pearl-overview · 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/pearl-overview/">PEARL · 图 1</a></strong> · 行为、干预与评测<br><sub><a href="https://arxiv.org/abs/2611.05358v1">论文</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/pearl-overview/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/pearl-overview/draw.py">Python</a> · <a href="assets/rebuilt/pearl-overview.png">PNG</a> · <a href="examples/pearl-overview/#standalone-template">独立模板</a></sub></td></tr>
</table>

<a id="pair-energy"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/energy.webp"><img src="assets/ref/energy.webp" width="100%" alt="Shaping Useful Noise · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/energy.png"><img src="assets/rebuilt/energy.png" width="100%" alt="energy · 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/energy/">Shaping Useful Noise · 图 1</a></strong> · 分布与等高线对照<br><sub><a href="https://arxiv.org/abs/2611.11962v1">论文</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/energy/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/energy/draw.py">Python</a> · <a href="assets/rebuilt/energy.png">PNG</a> · <a href="examples/energy/#standalone-template">独立模板</a></sub></td></tr>
</table>

<a id="pair-refuse"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/refuse.webp"><img src="assets/ref/refuse.webp" width="100%" alt="ReFuse · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/refuse.png"><img src="assets/rebuilt/refuse.png" width="100%" alt="refuse · 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/refuse/">ReFuse · 图 1</a></strong> · 双路特征与决策阈值<br><sub><a href="https://arxiv.org/abs/2611.10258v1">论文</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/refuse/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/refuse/draw.py">Python</a> · <a href="assets/rebuilt/refuse.png">PNG</a> · <a href="examples/refuse/#standalone-template">独立模板</a></sub></td></tr>
</table>

<a id="pair-deception"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/deception.webp"><img src="assets/ref/deception.webp" width="100%" alt="DeceptionBench · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/deception.png"><img src="assets/rebuilt/deception.png" width="100%" alt="deception · 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/deception/">DeceptionBench · 图 1</a></strong> · 双轴分级金字塔<br><sub><a href="https://arxiv.org/abs/2510.15501v2">论文</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/deception/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/deception/draw.py">Python</a> · <a href="assets/rebuilt/deception.png">PNG</a> · <a href="examples/deception/#standalone-template">独立模板</a></sub></td></tr>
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
<tr><td colspan="2" align="center"><strong><a href="examples/mmjailbench/">MMJailBench · 图 2</a></strong> · 基准构建与评测<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/mmjailbench/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2608.25490">论文</a> · <a href="examples/mmjailbench/draw.py">Python</a> · <a href="examples/mmjailbench/figure.svg">SVG</a> · <a href="examples/mmjailbench/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-obligation"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/obligation.webp"><img src="assets/ref/obligation.webp" width="100%" alt="ObligationBench · 图 4 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/obligation.png"><img src="assets/rebuilt/obligation.png" width="100%" alt="obligation · 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/obligation/">ObligationBench · 图 4</a></strong> · 并行人工复核<br><sub><a href="https://arxiv.org/abs/2610.11773">论文</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/obligation/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/obligation/draw.py">Python</a> · <a href="assets/rebuilt/obligation.png">PNG</a> · <a href="examples/obligation/#standalone-template">独立模板</a></sub></td></tr>
</table>

<a id="pair-wildteaming"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/wildteaming.webp"><img src="assets/ref/wildteaming.webp" width="100%" alt="WildTeaming · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/wildteaming.png"><img src="assets/rebuilt/wildteaming.png" width="100%" alt="wildteaming · 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/wildteaming/">WildTeaming · 图 1</a></strong> · 挖掘与组合的双栏布局<br><sub><a href="https://arxiv.org/abs/2406.18510">论文</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/wildteaming/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/wildteaming/draw.py">Python</a> · <a href="assets/rebuilt/wildteaming.png">PNG</a> · <a href="examples/wildteaming/#standalone-template">独立模板</a></sub></td></tr>
</table>

<a id="pair-asb"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/asb.webp"><img src="assets/ref/asb.webp" width="100%" alt="ASB · 图 3 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/asb.png"><img src="assets/rebuilt/asb.png" width="100%" alt="asb · 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/asb/">ASB · 图 3</a></strong> · 四种智能体配置对照<br><sub><a href="https://arxiv.org/abs/2410.02644">论文</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/asb/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/asb/draw.py">Python</a> · <a href="assets/rebuilt/asb.png">PNG</a> · <a href="examples/asb/#standalone-template">独立模板</a></sub></td></tr>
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
<tr><td colspan="2" align="center"><strong><a href="examples/gmai/">GMAI-MMBench · 图 2</a></strong> · 人体轮廓标注<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/gmai/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2408.03361">论文</a> · <a href="examples/gmai/draw.py">Python</a> · <a href="examples/gmai/figure.svg">SVG</a> · <a href="examples/gmai/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-saver"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/saver.webp"><img src="assets/ref/saver.webp" width="100%" alt="SAVER · 图 2 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/saver.png"><img src="assets/rebuilt/saver.png" width="100%" alt="saver · 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/saver/">SAVER · 图 2</a></strong> · 治理框架<br><sub><a href="https://arxiv.org/abs/2610.00093">论文</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/saver/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/saver/draw.py">Python</a> · <a href="assets/rebuilt/saver.png">PNG</a> · <a href="examples/saver/#standalone-template">独立模板</a></sub><br><img src="assets/rebuilt/saver.svg" alt="#156082 #e47a93 #baa7e0 #edabba #f5e9d5" title="#156082 #e47a93 #baa7e0 #edabba #f5e9d5" width="134"></td></tr>
</table>

<a id="pair-webthinker"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/webthinker.webp"><img src="assets/ref/webthinker.webp" width="100%" alt="WebThinker · 图 3 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/webthinker.png"><img src="assets/rebuilt/webthinker.png" width="100%" alt="webthinker · 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/webthinker/">WebThinker · 图 3</a></strong> · 推理、检索与写作嵌套流程<br><sub><a href="https://arxiv.org/abs/2504.21776">论文</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/webthinker/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/webthinker/draw.py">Python</a> · <a href="assets/rebuilt/webthinker.png">PNG</a> · <a href="examples/webthinker/#standalone-template">独立模板</a></sub></td></tr>
</table>

<a id="pair-trustvau"></a>

<table>
<tr><th width="50%">论文原图</th><th width="50%">分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/trustvau.webp"><img src="assets/ref/trustvau.webp" width="100%" alt="TrustVAU · 图 1 — 论文原图"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/trustvau.png"><img src="assets/rebuilt/trustvau.png" width="100%" alt="trustvau · 分层复刻"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/trustvau/">TrustVAU · 图 1</a></strong> · 从描述到匹配<br><sub><a href="https://openreview.net/forum?id=7waVdY1WmW">论文</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/trustvau/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/trustvau/draw.py">Python</a> · <a href="assets/rebuilt/trustvau.png">PNG</a> · <a href="examples/trustvau/#standalone-template">独立模板</a></sub><br><img src="assets/rebuilt/trustvau.svg" alt="#2fc0b4 #ee939e #7cdfd6 #fde694 #d3f4f1" title="#2fc0b4 #ee939e #7cdfd6 #fde694 #d3f4f1" width="134"></td></tr>
</table>

<a id="cite"></a>

---

论文出处和引用信息见各图的案例页。使用原研究的方法或结果时，请引用对应论文。

<p align="center">
  <a href="docs/reproduction.md"><strong>复验记录</strong></a> &nbsp;·&nbsp; <a href="icons/NOTICE.md"><strong>图标来源</strong></a> &nbsp;·&nbsp; <a href="https://github.com/wuyoscar/GPT-Image2-Skill"><strong>GPT&nbsp;Image&nbsp;Skill</strong></a> &nbsp;·&nbsp; <a href="#top"><strong>回到顶部</strong></a>
</p>
