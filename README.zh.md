# code2fig

**36 张科研框架图，每张一个独立脚本。** 找到和你论文结构相近的图，打开源码，改掉内容，运行一次就得到可编辑 SVG、矢量 PDF 和 300 dpi PNG。

[English](README.md) · [运行方法](#run) · [Agent Skill](#skill) · [引用](#cite)

[![12 张代码重绘示例，含论文总览、环形分类、训练流程、桌面交互和数据集构建](assets/overview.png)](#gallery)

[ISC 源码](examples/isc-framework/draw.py) · [BlenderWorld 源码](examples/blenderworld/draw.py) · [PEARL 源码](examples/pearl-tokens/draw.py) · [OSWorld 源码](examples/osworld/draw.py)

<a id="run"></a>

## 只画一张

下载任意一张图的 `draw.py`，在它所在的文件夹运行下面的命令。需要 Python 3.11 或更高版本和 [uv](https://docs.astral.sh/uv/)。

```sh
uv run draw.py
```

脚本会在旁边写出 `figure.svg`、`figure.pdf`、`figure.png`。再次运行会覆盖这三个文件。首次运行时 uv 会安装脚本开头列出的依赖。33 张使用 Matplotlib，ISC 两张和 PACE 使用 PyMuPDF 和本机 Chrome、Chromium 或 Edge。无需 API 密钥。

<a id="gallery"></a>

## 选一张图

点预览进入独立文件夹，图下直接打开代码或下载矢量文件。这里复刻原图的结构和画法。界面、示例文字、图标和部分数据做了简化，具体差异和出处写在每个文件夹里。引用论文结论时请核对原文。

### 框架与系统总览

<table>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/isc-framework/"><img src="assets/isc-framework.webp" alt="从对话到智能体工作区" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/browsergym/"><img src="assets/browsergym.webp" alt="浏览器实验的嵌套架构" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/cell-synergy/"><img src="assets/cell-synergy.webp" alt="模态融合与信息分解" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong>01 · ISC · Fig. 2</strong><br><a href="examples/isc-framework/draw.py">源码</a> · <a href="examples/isc-framework/figure.svg">SVG</a> · <a href="examples/isc-framework/figure.pdf">PDF</a></td>
<td align="center"><strong>02 · BrowserGym</strong><br><a href="examples/browsergym/draw.py">源码</a> · <a href="examples/browsergym/figure.svg">SVG</a> · <a href="examples/browsergym/figure.pdf">PDF</a></td>
<td align="center"><strong>03 · Cell synergy</strong><br><a href="examples/cell-synergy/draw.py">源码</a> · <a href="examples/cell-synergy/figure.svg">SVG</a> · <a href="examples/cell-synergy/figure.pdf">PDF</a></td>
</tr>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/pace/"><img src="assets/pace.webp" alt="三段式模型编辑流程" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/agentflow/"><img src="assets/agentflow.webp" alt="多轮系统与单轮展开" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/cua-lite/"><img src="assets/cua-lite.webp" alt="环境交互、渲染与记录路径" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong>04 · PACE</strong><br><a href="examples/pace/draw.py">源码</a> · <a href="examples/pace/figure.svg">SVG</a> · <a href="examples/pace/figure.pdf">PDF</a></td>
<td align="center"><strong>05 · AgentFlow · Fig. 2</strong><br><a href="examples/agentflow/draw.py">源码</a> · <a href="examples/agentflow/figure.svg">SVG</a> · <a href="examples/agentflow/figure.pdf">PDF</a></td>
<td align="center"><strong>06 · CUA-Lite</strong><br><a href="examples/cua-lite/draw.py">源码</a> · <a href="examples/cua-lite/figure.svg">SVG</a> · <a href="examples/cua-lite/figure.pdf">PDF</a></td>
</tr>
</table>

### 环形分类与信息海报

<table>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/blenderworld/"><img src="assets/blenderworld.webp" alt="设计任务旭日图" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/airbench/"><img src="assets/airbench.webp" alt="分层分类与覆盖对照" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/epireal/"><img src="assets/epireal.webp" alt="扇形分类与媒介样例墙" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong>07 · BlenderWorld</strong><br><a href="examples/blenderworld/draw.py">源码</a> · <a href="examples/blenderworld/figure.svg">SVG</a> · <a href="examples/blenderworld/figure.pdf">PDF</a></td>
<td align="center"><strong>08 · AIR-Bench</strong><br><a href="examples/airbench/draw.py">源码</a> · <a href="examples/airbench/figure.svg">SVG</a> · <a href="examples/airbench/figure.pdf">PDF</a></td>
<td align="center"><strong>09 · EpiRealBench</strong><br><a href="examples/epireal/draw.py">源码</a> · <a href="examples/epireal/figure.svg">SVG</a> · <a href="examples/epireal/figure.pdf">PDF</a></td>
</tr>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/browsesafe/"><img src="assets/browsesafe.webp" alt="站点分区与四种页面视图" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/site-atlas/"><img src="assets/site-atlas.webp" alt="半圆分层与六组站点卡片" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/dtap/"><img src="assets/dtap.webp" alt="工具栏与环境环图" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong>10 · BrowseSafe++</strong><br><a href="examples/browsesafe/draw.py">源码</a> · <a href="examples/browsesafe/figure.svg">SVG</a> · <a href="examples/browsesafe/figure.pdf">PDF</a></td>
<td align="center"><strong>11 · Website atlas</strong><br><a href="examples/site-atlas/draw.py">源码</a> · <a href="examples/site-atlas/figure.svg">SVG</a> · <a href="examples/site-atlas/figure.pdf">PDF</a></td>
<td align="center"><strong>12 · DTAP</strong><br><a href="examples/dtap/draw.py">源码</a> · <a href="examples/dtap/figure.svg">SVG</a> · <a href="examples/dtap/figure.pdf">PDF</a></td>
</tr>
</table>

### 桌面交互与应用流程

<table>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/isc-agents/"><img src="assets/isc-agents.webp" alt="聊天回复与自主编辑" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/osworld/"><img src="assets/osworld.webp" alt="两条桌面轨迹与虚拟机" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/gui-agents/"><img src="assets/gui-agents.webp" alt="跨应用文档工作流" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong>13 · ISC · Fig. 1</strong><br><a href="examples/isc-agents/draw.py">源码</a> · <a href="examples/isc-agents/figure.svg">SVG</a> · <a href="examples/isc-agents/figure.pdf">PDF</a></td>
<td align="center"><strong>14 · OSWorld</strong><br><a href="examples/osworld/draw.py">源码</a> · <a href="examples/osworld/figure.svg">SVG</a> · <a href="examples/osworld/figure.pdf">PDF</a></td>
<td align="center"><strong>15 · GUI agent survey</strong><br><a href="examples/gui-agents/draw.py">源码</a> · <a href="examples/gui-agents/figure.svg">SVG</a> · <a href="examples/gui-agents/figure.pdf">PDF</a></td>
</tr>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/agentoccam/"><img src="assets/agentoccam.webp" alt="动作与观察空间对齐" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/swebench/"><img src="assets/swebench.webp" alt="问题、补丁与测试" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/reflexion/"><img src="assets/reflexion.webp" alt="三类任务的反思轨迹" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong>16 · AgentOccam</strong><br><a href="examples/agentoccam/draw.py">源码</a> · <a href="examples/agentoccam/figure.svg">SVG</a> · <a href="examples/agentoccam/figure.pdf">PDF</a></td>
<td align="center"><strong>17 · SWE-bench</strong><br><a href="examples/swebench/draw.py">源码</a> · <a href="examples/swebench/figure.svg">SVG</a> · <a href="examples/swebench/figure.pdf">PDF</a></td>
<td align="center"><strong>18 · Reflexion</strong><br><a href="examples/reflexion/draw.py">源码</a> · <a href="examples/reflexion/figure.svg">SVG</a> · <a href="examples/reflexion/figure.pdf">PDF</a></td>
</tr>
</table>

### 训练、序列与表示

<table>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/pearl-tokens/"><img src="assets/pearl-tokens.webp" alt="缓存前缀与采样序列" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/pearl-overview/"><img src="assets/pearl-overview.webp" alt="行为、干预与评测" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/energy/"><img src="assets/energy.webp" alt="分布与等高线对照" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong>19 · PEARL · Fig. 2</strong><br><a href="examples/pearl-tokens/draw.py">源码</a> · <a href="examples/pearl-tokens/figure.svg">SVG</a> · <a href="examples/pearl-tokens/figure.pdf">PDF</a></td>
<td align="center"><strong>20 · PEARL · Fig. 1</strong><br><a href="examples/pearl-overview/draw.py">源码</a> · <a href="examples/pearl-overview/figure.svg">SVG</a> · <a href="examples/pearl-overview/figure.pdf">PDF</a></td>
<td align="center"><strong>21 · Shaping Useful Noise</strong><br><a href="examples/energy/draw.py">源码</a> · <a href="examples/energy/figure.svg">SVG</a> · <a href="examples/energy/figure.pdf">PDF</a></td>
</tr>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/refuse/"><img src="assets/refuse.webp" alt="双路特征与决策阈值" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/flow-grpo/"><img src="assets/flow-grpo.webp" alt="分组轨迹与反馈弧线" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/deception/"><img src="assets/deception.webp" alt="双轴分级金字塔" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong>22 · ReFuse</strong><br><a href="examples/refuse/draw.py">源码</a> · <a href="examples/refuse/figure.svg">SVG</a> · <a href="examples/refuse/figure.pdf">PDF</a></td>
<td align="center"><strong>23 · Flow-GRPO</strong><br><a href="examples/flow-grpo/draw.py">源码</a> · <a href="examples/flow-grpo/figure.svg">SVG</a> · <a href="examples/flow-grpo/figure.pdf">PDF</a></td>
<td align="center"><strong>24 · DeceptionBench</strong><br><a href="examples/deception/draw.py">源码</a> · <a href="examples/deception/figure.svg">SVG</a> · <a href="examples/deception/figure.pdf">PDF</a></td>
</tr>
</table>

### 数据集构建与人工复核

<table>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/safepro-stages/"><img src="assets/safepro-stages.webp" alt="蛇形阅读的六步管线" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/litmus/"><img src="assets/litmus.webp" alt="构建、维度与依赖关系" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/mmjailbench/"><img src="assets/mmjailbench.webp" alt="从基准构建到评测" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong>25 · SAFE-PRO · Fig. 2</strong><br><a href="examples/safepro-stages/draw.py">源码</a> · <a href="examples/safepro-stages/figure.svg">SVG</a> · <a href="examples/safepro-stages/figure.pdf">PDF</a></td>
<td align="center"><strong>26 · LITMUS</strong><br><a href="examples/litmus/draw.py">源码</a> · <a href="examples/litmus/figure.svg">SVG</a> · <a href="examples/litmus/figure.pdf">PDF</a></td>
<td align="center"><strong>27 · MMJailBench</strong><br><a href="examples/mmjailbench/draw.py">源码</a> · <a href="examples/mmjailbench/figure.svg">SVG</a> · <a href="examples/mmjailbench/figure.pdf">PDF</a></td>
</tr>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/obligation/"><img src="assets/obligation.webp" alt="三段式流程与人工复核" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/wildteaming/"><img src="assets/wildteaming.webp" alt="挖掘与组合的双栏布局" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/asb/"><img src="assets/asb.webp" alt="四种智能体配置对照" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong>28 · ObligationBench</strong><br><a href="examples/obligation/draw.py">源码</a> · <a href="examples/obligation/figure.svg">SVG</a> · <a href="examples/obligation/figure.pdf">PDF</a></td>
<td align="center"><strong>29 · WildTeaming</strong><br><a href="examples/wildteaming/draw.py">源码</a> · <a href="examples/wildteaming/figure.svg">SVG</a> · <a href="examples/wildteaming/figure.pdf">PDF</a></td>
<td align="center"><strong>30 · ASB</strong><br><a href="examples/asb/draw.py">源码</a> · <a href="examples/asb/figure.svg">SVG</a> · <a href="examples/asb/figure.pdf">PDF</a></td>
</tr>
</table>

### 多面板与反馈回路

<table>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/textgrad/"><img src="assets/textgrad.webp" alt="语言反馈与反向传播" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/safepro-loops/"><img src="assets/safepro-loops.webp" alt="外层澄清与内层优化" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/gmai/"><img src="assets/gmai.webp" alt="人体轮廓与两侧标注" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong>31 · TextGrad</strong><br><a href="examples/textgrad/draw.py">源码</a> · <a href="examples/textgrad/figure.svg">SVG</a> · <a href="examples/textgrad/figure.pdf">PDF</a></td>
<td align="center"><strong>32 · SAFE-PRO · Fig. 4</strong><br><a href="examples/safepro-loops/draw.py">源码</a> · <a href="examples/safepro-loops/figure.svg">SVG</a> · <a href="examples/safepro-loops/figure.pdf">PDF</a></td>
<td align="center"><strong>33 · GMAI-MMBench</strong><br><a href="examples/gmai/draw.py">源码</a> · <a href="examples/gmai/figure.svg">SVG</a> · <a href="examples/gmai/figure.pdf">PDF</a></td>
</tr>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/saver/"><img src="assets/saver.webp" alt="五面环图与治理框架" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/webthinker/"><img src="assets/webthinker.webp" alt="推理、检索与写作嵌套流程" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/trustvau/"><img src="assets/trustvau.webp" alt="从事件描述到匹配" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong>34 · SAVER</strong><br><a href="examples/saver/draw.py">源码</a> · <a href="examples/saver/figure.svg">SVG</a> · <a href="examples/saver/figure.pdf">PDF</a></td>
<td align="center"><strong>35 · WebThinker</strong><br><a href="examples/webthinker/draw.py">源码</a> · <a href="examples/webthinker/figure.svg">SVG</a> · <a href="examples/webthinker/figure.pdf">PDF</a></td>
<td align="center"><strong>36 · TrustVAU</strong><br><a href="examples/trustvau/draw.py">源码</a> · <a href="examples/trustvau/figure.svg">SVG</a> · <a href="examples/trustvau/figure.pdf">PDF</a></td>
</tr>
</table>

<a id="skill"></a>

## 让 Agent 帮你改图

可以直接读代码，也可以把 [code2fig Skill](skills/code2fig/SKILL.md) 加给 Codex 或 Claude Code。

```sh
npx skills add wuyoscar/code2fig --skill code2fig
```

> 用 $code2fig 参考 ISC 的 Figure 2，画我论文里的三阶段系统。沿用上方对照、下方工作区的结构，替换成附件里的模块和说明。按 7 英寸通栏输出，并把原图和渲染结果并排检查。

[案例索引](skills/code2fig/references/examples.md) 按结构选图。[核对清单](skills/code2fig/references/detail.md) 涵盖颜色、投影、文字、连线和印刷尺寸。需要用模型生成图片时，另见 [GPT Image Skill](https://github.com/wuyoscar/GPT-Image2-Skill)。

<a id="cite"></a>

## 引用与出处

每个案例都在独立文件夹标明原文或参考类型。我们的 [ISC Figure 1](examples/isc-agents/) 和 [Figure 2](examples/isc-framework/) 来自下列论文。若使用 ISC 的研究设计或结果，请引用原文。

Yutao Wu et al. [*Internal Safety Collapse in LLMs and Coding Agents*](https://arxiv.org/abs/2603.23509v2), 2026. [BibTeX](references/isc.bib) · [ISC-Bench](https://github.com/wuyoscar/ISC-Bench)
