# code2fig

**复刻一张原图，或者从想法出发画一张新图。** 两个独立 Skill，36 个可直接运行的 Python 示例。点图查看 PDF，图下打开源码。

[English](README.md) · [安装](#install) · [选图](#gallery) · [复验记录](docs/reproduction.md) · [引用](#cite)

[![12 张框架图总览](assets/overview.webp)](assets/overview.pdf)

[ISC 源码](examples/isc-framework/draw.py) · [LITMUS 源码](examples/litmus/draw.py) · [BlenderWorld 源码](examples/blenderworld/draw.py) · [PEARL 源码](examples/pearl-tokens/draw.py)

<a id="install"></a>

## 一次安装两个技能

```sh
npx skills add wuyoscar/code2fig --skill code2fig-reproduce code2fig-create
```

| 给 Agent 什么 | 直接这样说 |
|---|---|
| 论文 PDF 和图号 | [`$code2fig-reproduce`](skills/code2fig-reproduce/SKILL.md) 复刻这篇论文的图 2，保留字形和箭头，给我代码、对照 PDF 和可编辑 PPT。 |
| 新的研究想法 | [`$code2fig-create`](skills/code2fig-create/SKILL.md) 把我这份方法描述画成三阶段框架图，上面放对照，下面展开工作区。按 7 英寸通栏交付。 |

复刻模式把原生矢量图拆成可编辑指令，保留原文件中的字体与图像资源。交付的 `draw.py` 能脱离整篇论文重画。报告核对文字和两档渲染。只有截图时，需要逐区重画并注明差异。PPT 的嵌入照片仍是图片，字体和遮罩需要单独检查。

创作模式会从安装包里的 36 份代码中挑选结构，按你的内容改写，输出 SVG 和 PDF。模板可以单独下载，不用安装 Skill。

## 直接运行

装好 [uv](https://docs.astral.sh/uv/) 后，可以在下载的脚本旁运行 `uv run draw.py`。31 张图用 Matplotlib，另外 5 张图用 PyMuPDF 和本机 Chromium 系浏览器。无需模型密钥。下面两条命令从仓库根目录运行，适用于有原生图层的论文。

```sh
uv run skills/code2fig-reproduce/scripts/layers.py paper.pdf --figure 2 --out work/fig2
uv run skills/code2fig-reproduce/scripts/powerpoint.py work/fig2/figure.pdf --render
```

第二条可选，自动导出印刷校样需要 LibreOffice。详见[操作说明](skills/code2fig-reproduce/references/workflow.md)。

[双流程图 PDF](docs/workflow/figure.pdf) · [该图的源码](docs/workflow/draw.py)

<a id="gallery"></a>

## 36 个创作模板

以下为独立绘图示例，部分图标、标签和界面做了改写。原始科学图像缺失时保留空位。要逐项还原原图，请使用论文 PDF 和复刻技能。图下的 Python 链接可直接打开代码，标题链接进入含来源和依赖的文件夹。

### 框架与系统总览

<table>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/isc-framework/figure.pdf"><img src="assets/isc-framework.webp" alt="从对话到智能体工作区" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/browsergym/figure.pdf"><img src="assets/browsergym.webp" alt="浏览器实验的嵌套架构" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/cell-synergy/figure.pdf"><img src="assets/cell-synergy.webp" alt="模态融合与信息分解" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/isc-framework/">01 · ISC · Fig. 2</a></strong><br><a href="examples/isc-framework/draw.py">源码</a> · <a href="examples/isc-framework/figure.svg">SVG</a> · <a href="examples/isc-framework/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/browsergym/">02 · BrowserGym</a></strong><br><a href="examples/browsergym/draw.py">源码</a> · <a href="examples/browsergym/figure.svg">SVG</a> · <a href="examples/browsergym/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/cell-synergy/">03 · Cell synergy</a></strong><br><a href="examples/cell-synergy/draw.py">源码</a> · <a href="examples/cell-synergy/figure.svg">SVG</a> · <a href="examples/cell-synergy/figure.pdf">PDF</a></td>
</tr>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/pace/figure.pdf"><img src="assets/pace.webp" alt="三段式模型编辑流程" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/agentflow/figure.pdf"><img src="assets/agentflow.webp" alt="多轮系统与单轮展开" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/cua-lite/figure.pdf"><img src="assets/cua-lite.webp" alt="环境交互、渲染与记录路径" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/pace/">04 · PACE</a></strong><br><a href="examples/pace/draw.py">源码</a> · <a href="examples/pace/figure.svg">SVG</a> · <a href="examples/pace/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/agentflow/">05 · AgentFlow · Fig. 2</a></strong><br><a href="examples/agentflow/draw.py">源码</a> · <a href="examples/agentflow/figure.svg">SVG</a> · <a href="examples/agentflow/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/cua-lite/">06 · CUA-Lite</a></strong><br><a href="examples/cua-lite/draw.py">源码</a> · <a href="examples/cua-lite/figure.svg">SVG</a> · <a href="examples/cua-lite/figure.pdf">PDF</a></td>
</tr>
</table>

### 环形分类与信息海报

<table>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/blenderworld/figure.pdf"><img src="assets/blenderworld.webp" alt="设计任务旭日图" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/airbench/figure.pdf"><img src="assets/airbench.webp" alt="分层分类与覆盖对照" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/epireal/figure.pdf"><img src="assets/epireal.webp" alt="扇形分类与媒介样例墙" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/blenderworld/">07 · BlenderWorld</a></strong><br><a href="examples/blenderworld/draw.py">源码</a> · <a href="examples/blenderworld/figure.svg">SVG</a> · <a href="examples/blenderworld/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/airbench/">08 · AIR-Bench</a></strong><br><a href="examples/airbench/draw.py">源码</a> · <a href="examples/airbench/figure.svg">SVG</a> · <a href="examples/airbench/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/epireal/">09 · EpiRealBench</a></strong><br><a href="examples/epireal/draw.py">源码</a> · <a href="examples/epireal/figure.svg">SVG</a> · <a href="examples/epireal/figure.pdf">PDF</a></td>
</tr>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/browsesafe/figure.pdf"><img src="assets/browsesafe.webp" alt="站点分区与四种页面视图" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/site-atlas/figure.pdf"><img src="assets/site-atlas.webp" alt="半圆分层与六组站点卡片" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/dtap/figure.pdf"><img src="assets/dtap.webp" alt="工具栏与环境环图" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/browsesafe/">10 · BrowseSafe++</a></strong><br><a href="examples/browsesafe/draw.py">源码</a> · <a href="examples/browsesafe/figure.svg">SVG</a> · <a href="examples/browsesafe/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/site-atlas/">11 · Website atlas</a></strong><br><a href="examples/site-atlas/draw.py">源码</a> · <a href="examples/site-atlas/figure.svg">SVG</a> · <a href="examples/site-atlas/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/dtap/">12 · DTAP</a></strong><br><a href="examples/dtap/draw.py">源码</a> · <a href="examples/dtap/figure.svg">SVG</a> · <a href="examples/dtap/figure.pdf">PDF</a></td>
</tr>
</table>

### 桌面交互与应用流程

<table>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/isc-agents/figure.pdf"><img src="assets/isc-agents.webp" alt="聊天回复与自主编辑" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/osworld/figure.pdf"><img src="assets/osworld.webp" alt="两条桌面轨迹与虚拟机" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/gui-agents/figure.pdf"><img src="assets/gui-agents.webp" alt="跨应用文档工作流" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/isc-agents/">13 · ISC · Fig. 1</a></strong><br><a href="examples/isc-agents/draw.py">源码</a> · <a href="examples/isc-agents/figure.svg">SVG</a> · <a href="examples/isc-agents/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/osworld/">14 · OSWorld</a></strong><br><a href="examples/osworld/draw.py">源码</a> · <a href="examples/osworld/figure.svg">SVG</a> · <a href="examples/osworld/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/gui-agents/">15 · GUI agent survey</a></strong><br><a href="examples/gui-agents/draw.py">源码</a> · <a href="examples/gui-agents/figure.svg">SVG</a> · <a href="examples/gui-agents/figure.pdf">PDF</a></td>
</tr>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/agentoccam/figure.pdf"><img src="assets/agentoccam.webp" alt="动作与观察空间对齐" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/swebench/figure.pdf"><img src="assets/swebench.webp" alt="问题、补丁与测试" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/reflexion/figure.pdf"><img src="assets/reflexion.webp" alt="三类任务的反思轨迹" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/agentoccam/">16 · AgentOccam</a></strong><br><a href="examples/agentoccam/draw.py">源码</a> · <a href="examples/agentoccam/figure.svg">SVG</a> · <a href="examples/agentoccam/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/swebench/">17 · SWE-bench</a></strong><br><a href="examples/swebench/draw.py">源码</a> · <a href="examples/swebench/figure.svg">SVG</a> · <a href="examples/swebench/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/reflexion/">18 · Reflexion</a></strong><br><a href="examples/reflexion/draw.py">源码</a> · <a href="examples/reflexion/figure.svg">SVG</a> · <a href="examples/reflexion/figure.pdf">PDF</a></td>
</tr>
</table>

### 训练、序列与表示

<table>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/pearl-tokens/figure.pdf"><img src="assets/pearl-tokens.webp" alt="缓存前缀与采样序列" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/pearl-overview/figure.pdf"><img src="assets/pearl-overview.webp" alt="行为、干预与评测" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/energy/figure.pdf"><img src="assets/energy.webp" alt="分布与等高线对照" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/pearl-tokens/">19 · PEARL · Fig. 2</a></strong><br><a href="examples/pearl-tokens/draw.py">源码</a> · <a href="examples/pearl-tokens/figure.svg">SVG</a> · <a href="examples/pearl-tokens/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/pearl-overview/">20 · PEARL · Fig. 1</a></strong><br><a href="examples/pearl-overview/draw.py">源码</a> · <a href="examples/pearl-overview/figure.svg">SVG</a> · <a href="examples/pearl-overview/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/energy/">21 · Shaping Useful Noise</a></strong><br><a href="examples/energy/draw.py">源码</a> · <a href="examples/energy/figure.svg">SVG</a> · <a href="examples/energy/figure.pdf">PDF</a></td>
</tr>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/refuse/figure.pdf"><img src="assets/refuse.webp" alt="双路特征与决策阈值" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/flow-grpo/figure.pdf"><img src="assets/flow-grpo.webp" alt="分组轨迹与反馈弧线" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/deception/figure.pdf"><img src="assets/deception.webp" alt="双轴分级金字塔" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/refuse/">22 · ReFuse</a></strong><br><a href="examples/refuse/draw.py">源码</a> · <a href="examples/refuse/figure.svg">SVG</a> · <a href="examples/refuse/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/flow-grpo/">23 · Flow-GRPO</a></strong><br><a href="examples/flow-grpo/draw.py">源码</a> · <a href="examples/flow-grpo/figure.svg">SVG</a> · <a href="examples/flow-grpo/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/deception/">24 · DeceptionBench</a></strong><br><a href="examples/deception/draw.py">源码</a> · <a href="examples/deception/figure.svg">SVG</a> · <a href="examples/deception/figure.pdf">PDF</a></td>
</tr>
</table>

### 数据集构建与人工复核

<table>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/safepro-stages/figure.pdf"><img src="assets/safepro-stages.webp" alt="蛇形阅读的六步管线" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/litmus/figure.pdf"><img src="assets/litmus.webp" alt="构建、维度与依赖关系" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/mmjailbench/figure.pdf"><img src="assets/mmjailbench.webp" alt="从基准构建到评测" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/safepro-stages/">25 · SAFE-PRO · Fig. 2</a></strong><br><a href="examples/safepro-stages/draw.py">源码</a> · <a href="examples/safepro-stages/figure.svg">SVG</a> · <a href="examples/safepro-stages/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/litmus/">26 · LITMUS</a></strong><br><a href="examples/litmus/draw.py">源码</a> · <a href="examples/litmus/figure.svg">SVG</a> · <a href="examples/litmus/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/mmjailbench/">27 · MMJailBench</a></strong><br><a href="examples/mmjailbench/draw.py">源码</a> · <a href="examples/mmjailbench/figure.svg">SVG</a> · <a href="examples/mmjailbench/figure.pdf">PDF</a></td>
</tr>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/obligation/figure.pdf"><img src="assets/obligation.webp" alt="三段式流程与人工复核" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/wildteaming/figure.pdf"><img src="assets/wildteaming.webp" alt="挖掘与组合的双栏布局" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/asb/figure.pdf"><img src="assets/asb.webp" alt="四种智能体配置对照" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/obligation/">28 · ObligationBench</a></strong><br><a href="examples/obligation/draw.py">源码</a> · <a href="examples/obligation/figure.svg">SVG</a> · <a href="examples/obligation/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/wildteaming/">29 · WildTeaming</a></strong><br><a href="examples/wildteaming/draw.py">源码</a> · <a href="examples/wildteaming/figure.svg">SVG</a> · <a href="examples/wildteaming/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/asb/">30 · ASB</a></strong><br><a href="examples/asb/draw.py">源码</a> · <a href="examples/asb/figure.svg">SVG</a> · <a href="examples/asb/figure.pdf">PDF</a></td>
</tr>
</table>

### 多面板与反馈回路

<table>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/textgrad/figure.pdf"><img src="assets/textgrad.webp" alt="语言反馈与反向传播" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/safepro-loops/figure.pdf"><img src="assets/safepro-loops.webp" alt="外层澄清与内层优化" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/gmai/figure.pdf"><img src="assets/gmai.webp" alt="人体轮廓与两侧标注" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/textgrad/">31 · TextGrad</a></strong><br><a href="examples/textgrad/draw.py">源码</a> · <a href="examples/textgrad/figure.svg">SVG</a> · <a href="examples/textgrad/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/safepro-loops/">32 · SAFE-PRO · Fig. 4</a></strong><br><a href="examples/safepro-loops/draw.py">源码</a> · <a href="examples/safepro-loops/figure.svg">SVG</a> · <a href="examples/safepro-loops/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/gmai/">33 · GMAI-MMBench</a></strong><br><a href="examples/gmai/draw.py">源码</a> · <a href="examples/gmai/figure.svg">SVG</a> · <a href="examples/gmai/figure.pdf">PDF</a></td>
</tr>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/saver/figure.pdf"><img src="assets/saver.webp" alt="五面环图与治理框架" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/webthinker/figure.pdf"><img src="assets/webthinker.webp" alt="推理、检索与写作嵌套流程" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/trustvau/figure.pdf"><img src="assets/trustvau.webp" alt="从事件描述到匹配" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/saver/">34 · SAVER</a></strong><br><a href="examples/saver/draw.py">源码</a> · <a href="examples/saver/figure.svg">SVG</a> · <a href="examples/saver/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/webthinker/">35 · WebThinker</a></strong><br><a href="examples/webthinker/draw.py">源码</a> · <a href="examples/webthinker/figure.svg">SVG</a> · <a href="examples/webthinker/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/trustvau/">36 · TrustVAU</a></strong><br><a href="examples/trustvau/draw.py">源码</a> · <a href="examples/trustvau/figure.svg">SVG</a> · <a href="examples/trustvau/figure.pdf">PDF</a></td>
</tr>
</table>

<a id="cite"></a>

## 引用与出处

每个案例都在独立文件夹标明原文或参考类型。我们的 [ISC Figure 1](examples/isc-agents/) 和 [Figure 2](examples/isc-framework/) 来自下列论文。若使用 ISC 的研究设计或结果，请引用原文。

Yutao Wu et al. [*Internal Safety Collapse in LLMs and Coding Agents*](https://arxiv.org/abs/2603.23509v2), 2026. [BibTeX](references/isc.bib) · [ISC-Bench](https://github.com/wuyoscar/ISC-Bench)

另见 [GPT Image Skill](https://github.com/wuyoscar/GPT-Image2-Skill)，用于提示词生图。
