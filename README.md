<a id="top"></a>

<p align="center"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/code2fig.svg"><img src="assets/code2fig.gif" width="100%" alt="code2fig · Editable research figures from code"></picture></p>

<p align="center">
  <a href="#install"><img src="assets/badges/codex.svg" height="30" alt="Codex"></a>
  <a href="#install"><img src="assets/badges/claude.svg" height="30" alt="Claude Code"></a>
  <a href="#run"><img src="assets/badges/svg.svg" height="30" alt="SVG + PDF"></a>
  <a href="#icons"><img src="assets/badges/icons.svg" height="30" alt="Icon library"></a>
  <a href="#run"><img src="assets/badges/edit.svg" height="30" alt="Editable PPTX"></a>
</p>

<p align="center">
  <a href="#reproductions"><strong>Reproductions</strong></a> · <a href="#gallery"><strong>Templates</strong></a> · <a href="#icons"><strong>Icons</strong></a> · <a href="#install"><strong>Setup</strong></a> · <a href="README.zh.md"><strong>中文</strong></a>
</p>

<p align="center">
  Rebuild a figure from a paper, or turn your own method into an editable diagram.
</p>

[![Paper originals on the left and code outputs on the right. Open the comparison PDF.](assets/overview.webp)](assets/overview.pdf)

<p align="center">
  <a href="assets/overview.pdf"><strong>Compare&nbsp;PDF</strong></a> &nbsp;·&nbsp; <a href="examples/safepro-stages/draw.py"><strong>Python</strong></a> &nbsp;·&nbsp; <a href="examples/osworld/template/draw.mjs"><strong>JS</strong></a> &nbsp;·&nbsp; <a href="examples/flow-grpo/template/draw.tex"><strong>TikZ</strong></a>
</p>

<a id="install"></a>

## Install

```sh
npx skills add wuyoscar/code2fig
```

Update later with

```sh
npx skills update code2fig-reproduce code2fig-create
```

No API keys. Scripts run with [uv](https://docs.astral.sh/uv/); some figures print through Chrome, Chromium or Edge.

### Use

| Command | What you get |
|---|---|
| `/code2fig-reproduce` Rebuild Figure 2 of paper.pdf | Drawing code, PDF, side-by-side comparison |
| `/code2fig-reproduce` Rebuild Figure 2 of paper.pdf as editable PowerPoint | The same, plus a `.pptx` |
| `/code2fig-create` Draw my three-stage method at seven inches | A new figure as code, SVG and PDF |

In Codex, type `$code2fig-reproduce` and `$code2fig-create`.

<details>
<summary>How the two skills choose tools and check the result</summary>

**Reproduce** measures the canvas and layout first, then checks text, fonts, line breaks, spacing, layer order, masks, screenshots, shadows and connectors. It runs the delivered code and compares each region with the original. [Exact comparison](skills/code2fig-reproduce/references/workflow.md#exact-comparison) checks page bounds and two render scales.

**Create** plans the reading order and visual hierarchy around your research. The agent can study a style reference, borrow details from the gallery or start from scratch. It can combine tools to suit the design. It checks the PDF at print size and high zoom.

[Workflow diagram](docs/workflow/figure.pdf) · [Drawing code](docs/workflow/draw.py)

</details>

<a id="run"></a>

## Run a single example

Choose **ZIP** under any figure, unzip it and run the command inside the extracted folder to create **figure.pdf**. Try the [GUI Agent Survey package](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/gui-agents/rebuild.zip).

```sh
uv run draw.py
```

[uv](https://docs.astral.sh/uv/) may fetch dependencies on first use. Each ZIP includes drawing commands, font subsets or glyphs and any images. No paper or system font installation is required. Inspect `inventory.json` for drawing groups, type sizes, weights and image positions. New characters may require another font.

[Native PDF and PowerPoint workflow](skills/code2fig-reproduce/references/workflow.md)

<a id="icons"></a>

## Model and provider icons

[![OpenAI, Claude, Gemini, DeepSeek, Qwen, Kimi, Grok, Mistral, Copilot and Hugging Face](assets/models.svg)](icons/)

**76 transparent vector icons for 40 brands** from [Lobe Icons](icons/NOTICE.md). Use the SVG in a diagram or the matching PDF in LaTeX. The create skill includes the full set offline.

<p align="center">
  <a href="icons/"><strong>Browse&nbsp;icons</strong></a> &nbsp;·&nbsp; <a href="icons/atlas.pdf"><strong>Icon&nbsp;sheet</strong></a> &nbsp;·&nbsp; <a href="skills/code2fig-create/assets/icons.zip"><strong>Download&nbsp;ZIP</strong></a>
</p>

<a id="reproductions"></a>

## Paper reproductions

**Left · Paper original** &nbsp; / &nbsp; **Right · Code output**

Click a preview to enlarge it. “Layer rebuild” shows the result of replaying the source PDF layers. Download the ZIP to reproduce the PDF. Standalone templates are separate adaptations.

### Agent frameworks

<a id="pair-metagpt-sop"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/metagpt-sop.webp"><img src="assets/ref/metagpt-sop.webp" width="100%" alt="MetaGPT · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/metagpt-sop/figure.pdf"><img src="assets/metagpt-sop.webp" width="100%" alt="MetaGPT · Fig. 1 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/metagpt-sop/">MetaGPT · Fig. 1</a></strong> · Agents collaborating along a developing SOP<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/metagpt-sop/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2308.00352">Paper</a> · <a href="examples/metagpt-sop/draw.py">Python</a> · <a href="examples/metagpt-sop/figure.svg">SVG</a> · <a href="examples/metagpt-sop/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-metagpt-roles"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/metagpt-roles.webp"><img src="assets/ref/metagpt-roles.webp" width="100%" alt="MetaGPT · Fig. 3 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/metagpt-roles/figure.pdf"><img src="assets/metagpt-roles.webp" width="100%" alt="MetaGPT · Fig. 3 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/metagpt-roles/">MetaGPT · Fig. 3</a></strong> · Role outputs of a 2048 game run<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/metagpt-roles/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2308.00352">Paper</a> · <a href="examples/metagpt-roles/draw.py">Python</a> · <a href="examples/metagpt-roles/figure.svg">SVG</a> · <a href="examples/metagpt-roles/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-swe-agent"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/swe-agent.webp"><img src="assets/ref/swe-agent.webp" width="100%" alt="SWE-agent · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/swe-agent.png"><img src="assets/rebuilt/swe-agent.png" width="100%" alt="SWE-agent · Fig. 1 — Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/swe-agent/">SWE-agent · Fig. 1</a></strong> · Agent-computer interface between an LM agent and a computer<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/swe-agent/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2405.15793">Paper</a> · <a href="examples/swe-agent/draw.py">Python</a> · <a href="assets/rebuilt/swe-agent.png">PNG</a> · <a href="examples/swe-agent/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-deepagent"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/deepagent.webp"><img src="assets/ref/deepagent.webp" width="100%" alt="DeepAgent · Fig. 3 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/deepagent.png"><img src="assets/rebuilt/deepagent.png" width="100%" alt="DeepAgent · Fig. 3 — Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/deepagent/">DeepAgent · Fig. 3</a></strong> · Framework with memory folding and ToolPO training<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/deepagent/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2510.21618">Paper</a> · <a href="examples/deepagent/draw.py">Python</a> · <a href="assets/rebuilt/deepagent.png">PNG</a> · <a href="examples/deepagent/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-internagent"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/internagent.webp"><img src="assets/ref/internagent.webp" width="100%" alt="InternAgent · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/internagent.png"><img src="assets/rebuilt/internagent.png" width="100%" alt="InternAgent · Fig. 2 — Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/internagent/">InternAgent · Fig. 2</a></strong> · Three capabilities of the closed-loop scientist agent<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/internagent/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2505.16938">Paper</a> · <a href="examples/internagent/draw.py">Python</a> · <a href="assets/rebuilt/internagent.png">PNG</a> · <a href="examples/internagent/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-internagent-1.5"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/internagent-1.5.webp"><img src="assets/ref/internagent-1.5.webp" width="100%" alt="InternAgent-1.5 · Fig. 3 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/internagent-1.5.png"><img src="assets/rebuilt/internagent-1.5.png" width="100%" alt="InternAgent-1.5 · Fig. 3 — Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/internagent-1.5/">InternAgent-1.5 · Fig. 3</a></strong> · Generation, Verification and Evolution subsystems<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/internagent-1.5/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2602.08990">Paper</a> · <a href="examples/internagent-1.5/draw.py">Python</a> · <a href="assets/rebuilt/internagent-1.5.png">PNG</a> · <a href="examples/internagent-1.5/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-isc-framework"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/isc-framework.webp"><img src="assets/ref/isc-framework.webp" width="100%" alt="ISC · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/isc-framework.png"><img src="assets/rebuilt/isc-framework.png" width="100%" alt="isc-framework · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/isc-framework/">ISC · Fig. 2</a></strong> · Agent workspaces<br><sub><a href="https://arxiv.org/pdf/2603.23509v2#page=3">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/isc-framework/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/isc-framework/draw.py">Python</a> · <a href="assets/rebuilt/isc-framework.png">PNG</a> · <a href="examples/isc-framework/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-isc-agents"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/isc-agents.webp"><img src="assets/ref/isc-agents.webp" width="100%" alt="ISC · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/isc-agents.png"><img src="assets/rebuilt/isc-agents.png" width="100%" alt="isc-agents · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/isc-agents/">ISC · Fig. 1</a></strong> · Chat and file edits<br><sub><a href="https://arxiv.org/pdf/2603.23509v2#page=2">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/isc-agents/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/isc-agents/draw.py">Python</a> · <a href="assets/rebuilt/isc-agents.png">PNG</a> · <a href="examples/isc-agents/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-agentoccam"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/agentoccam.webp"><img src="assets/ref/agentoccam.webp" width="100%" alt="AgentOccam · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/agentoccam.png"><img src="assets/rebuilt/agentoccam.png" width="100%" alt="agentoccam · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/agentoccam/">AgentOccam · Fig. 1</a></strong> · Action alignment<br><sub><a href="https://arxiv.org/abs/2410.13825">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/agentoccam/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/agentoccam/draw.py">Python</a> · <a href="assets/rebuilt/agentoccam.png">PNG</a> · <a href="examples/agentoccam/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-cua-lite"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/cua-lite.webp"><img src="assets/ref/cua-lite.webp" width="100%" alt="CUA-Lite · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/cua-lite.png"><img src="assets/rebuilt/cua-lite.png" width="100%" alt="cua-lite · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/cua-lite/">CUA-Lite · Fig. 1</a></strong> · Interaction traces<br><sub><a href="https://arxiv.org/abs/2610.26071v1">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/cua-lite/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/cua-lite/draw.py">Python</a> · <a href="assets/rebuilt/cua-lite.png">PNG</a> · <a href="examples/cua-lite/#standalone-template">Standalone template</a></sub></td></tr>
</table>

### Benchmarks and data pipelines

<a id="pair-multitrust"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/multitrust.webp"><img src="assets/ref/multitrust.webp" width="100%" alt="MultiTrust · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/multitrust.png"><img src="assets/rebuilt/multitrust.png" width="100%" alt="MultiTrust · Fig. 1 — Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/multitrust/">MultiTrust · Fig. 1</a></strong> · Framework of the MultiTrust benchmark<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/multitrust/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2406.07057">Paper</a> · <a href="examples/multitrust/draw.py">Python</a> · <a href="assets/rebuilt/multitrust.png">PNG</a> · <a href="examples/multitrust/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-medmemorybench"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/medmemorybench.webp"><img src="assets/ref/medmemorybench.webp" width="100%" alt="MedMemoryBench · Fig. 3 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/medmemorybench.png"><img src="assets/rebuilt/medmemorybench.png" width="100%" alt="MedMemoryBench · Fig. 3 — Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/medmemorybench/">MedMemoryBench · Fig. 3</a></strong> · Four-stage data construction pipeline<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/medmemorybench/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2605.11814">Paper</a> · <a href="examples/medmemorybench/draw.py">Python</a> · <a href="assets/rebuilt/medmemorybench.png">PNG</a> · <a href="examples/medmemorybench/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-stegomemory"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/stegomemory.webp"><img src="assets/ref/stegomemory.webp" width="100%" alt="StegoMemory · Fig. 3 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/stegomemory.png"><img src="assets/rebuilt/stegomemory.png" width="100%" alt="StegoMemory · Fig. 3 — Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/stegomemory/">StegoMemory · Fig. 3</a></strong> · Attacks and benchmarks targeting agent memory<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/stegomemory/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2610.04589">Paper</a> · <a href="examples/stegomemory/draw.py">Python</a> · <a href="assets/rebuilt/stegomemory.png">PNG</a> · <a href="examples/stegomemory/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-litmus"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/litmus.webp"><img src="assets/ref/litmus.webp" width="100%" alt="LITMUS · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/litmus.png"><img src="assets/rebuilt/litmus.png" width="100%" alt="litmus · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/litmus/">LITMUS · Fig. 2</a></strong> · Dataset structure<br><sub><a href="https://arxiv.org/abs/2605.10779">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/litmus/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/litmus/draw.py">Python</a> · <a href="assets/rebuilt/litmus.png">PNG</a> · <a href="examples/litmus/#standalone-template">Standalone template</a></sub><br><img src="assets/rebuilt/litmus.svg" alt="#cc5652 #f2d624 #a0c18e #b597c3 #e8dac4" title="#cc5652 #f2d624 #a0c18e #b597c3 #e8dac4" width="134"></td></tr>
</table>

<a id="pair-safepro-stages"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/safepro-stages.webp"><img src="assets/ref/safepro-stages.webp" width="100%" alt="SAFE-PRO · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/safepro-stages/figure.pdf"><img src="assets/safepro-stages.webp" width="100%" alt="SAFE-PRO · Fig. 2 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/safepro-stages/">SAFE-PRO · Fig. 2</a></strong> · Six-stage pipeline<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/safepro-stages/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2610.22068">Paper</a> · <a href="examples/safepro-stages/draw.py">Python</a> · <a href="examples/safepro-stages/figure.svg">SVG</a> · <a href="examples/safepro-stages/figure.pdf">PDF</a></sub></td></tr>
</table>

### Tables

<a id="pair-vsi-bench"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/vsi-bench.webp"><img src="assets/ref/vsi-bench.webp" width="100%" alt="VSI-Bench · Table 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/vsi-bench.png"><img src="assets/rebuilt/vsi-bench.png" width="100%" alt="VSI-Bench · Table 1 — Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/vsi-bench/">VSI-Bench · Table 1</a></strong> · Evaluation results with radar chart<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/vsi-bench/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2412.14171">Paper</a> · <a href="examples/vsi-bench/draw.py">Python</a> · <a href="assets/rebuilt/vsi-bench.png">PNG</a> · <a href="examples/vsi-bench/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-supergpqa"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/supergpqa.webp"><img src="assets/ref/supergpqa.webp" width="100%" alt="SuperGPQA · Table 14 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/supergpqa.png"><img src="assets/rebuilt/supergpqa.png" width="100%" alt="SuperGPQA · Table 14 — Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/supergpqa/">SuperGPQA · Table 14</a></strong> · Top five models per subfield<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/supergpqa/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2502.14739">Paper</a> · <a href="examples/supergpqa/draw.py">Python</a> · <a href="assets/rebuilt/supergpqa.png">PNG</a> · <a href="examples/supergpqa/#standalone-template">Standalone template</a></sub></td></tr>
</table>

### Multi-panel science figures

<a id="pair-scamper"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/scamper.webp"><img src="assets/ref/scamper.webp" width="100%" alt="SCAMPER · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/scamper.png"><img src="assets/rebuilt/scamper.png" width="100%" alt="SCAMPER · Fig. 1 — Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/scamper/">SCAMPER · Fig. 1</a></strong> · Four training stages<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/scamper/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2610.27279">Paper</a> · <a href="examples/scamper/draw.py">Python</a> · <a href="assets/rebuilt/scamper.png">PNG</a> · <a href="examples/scamper/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-matinvent"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/matinvent.webp"><img src="assets/ref/matinvent.webp" width="100%" alt="MatInvent · Fig. 4 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/matinvent.png"><img src="assets/rebuilt/matinvent.png" width="100%" alt="MatInvent · Fig. 4 — Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/matinvent/">MatInvent · Fig. 4</a></strong> · Magnet design: target distribution, progress, examples<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/matinvent/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://www.nature.com/articles/s42256-026-01334-5">Paper</a> · <a href="examples/matinvent/draw.py">Python</a> · <a href="assets/rebuilt/matinvent.png">PNG</a> · <a href="examples/matinvent/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-cell-synergy"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/cell-synergy.webp"><img src="assets/ref/cell-synergy.webp" width="100%" alt="Cell synergy · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/cell-synergy.png"><img src="assets/rebuilt/cell-synergy.png" width="100%" alt="cell-synergy · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/cell-synergy/">Cell synergy · Fig. 1</a></strong> · Fusion in CFMs: pipeline, tasks, information decomposition<br><sub><a href="https://www.nature.com/articles/s42256-026-01328-3">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/cell-synergy/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/cell-synergy/draw.py">Python</a> · <a href="assets/rebuilt/cell-synergy.png">PNG</a> · <a href="examples/cell-synergy/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-textgrad"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/textgrad.webp"><img src="assets/ref/textgrad.webp" width="100%" alt="TextGrad · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/textgrad/figure.pdf"><img src="assets/textgrad.webp" width="100%" alt="TextGrad · Fig. 1 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/textgrad/">TextGrad · Fig. 1</a></strong> · Text gradients<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/textgrad/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://www.nature.com/articles/s41586-025-08661-4">Paper</a> · <a href="examples/textgrad/draw.py">Python</a> · <a href="examples/textgrad/figure.svg">SVG</a> · <a href="examples/textgrad/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-flow-grpo"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/flow-grpo.webp"><img src="assets/ref/flow-grpo.webp" width="100%" alt="AgentFlow · Flow-GRPO · Fig. 4 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/flow-grpo.png"><img src="assets/rebuilt/flow-grpo.png" width="100%" alt="flow-grpo · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/flow-grpo/">AgentFlow · Flow-GRPO · Fig. 4</a></strong> · Grouped rollouts<br><sub><a href="https://arxiv.org/abs/2510.05592">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/flow-grpo/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/flow-grpo/draw.py">Python</a> · <a href="assets/rebuilt/flow-grpo.png">PNG</a> · <a href="examples/flow-grpo/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-safepro-loops"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/safepro-loops.webp"><img src="assets/ref/safepro-loops.webp" width="100%" alt="SAFE-PRO · Fig. 4 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/safepro-loops/figure.pdf"><img src="assets/safepro-loops.webp" width="100%" alt="SAFE-PRO · Fig. 4 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/safepro-loops/">SAFE-PRO · Fig. 4</a></strong> · Nested feedback<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/safepro-loops/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2610.22068">Paper</a> · <a href="examples/safepro-loops/draw.py">Python</a> · <a href="examples/safepro-loops/figure.svg">SVG</a> · <a href="examples/safepro-loops/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="gallery"></a>

## Figure templates

Layer rebuilds use the source fonts and artwork. [RGB checks](assets/rebuilt/checks.json) compare both PDFs at two scales. “Code output” shows a redraw with remaining differences. PACE appears as a single template.

<p align="center">
  <a href="#systems"><strong>Systems</strong></a> &nbsp;·&nbsp; <a href="#maps"><strong>Maps</strong></a> &nbsp;·&nbsp; <a href="#interfaces"><strong>Interfaces</strong></a> &nbsp;·&nbsp; <a href="#training"><strong>Training</strong></a> &nbsp;·&nbsp; <a href="#datasets"><strong>Datasets</strong></a> &nbsp;·&nbsp; <a href="#feedback"><strong>Feedback</strong></a>
</p>

<a id="systems"></a>

### 01　Frameworks and systems

<a id="pair-browsergym"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/browsergym.webp"><img src="assets/ref/browsergym.webp" width="100%" alt="BrowserGym · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/browsergym.png"><img src="assets/rebuilt/browsergym.png" width="100%" alt="browsergym · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/browsergym/">BrowserGym · Fig. 1</a></strong> · Browser layers<br><sub><a href="https://arxiv.org/abs/2412.05467">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/browsergym/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/browsergym/draw.py">Python</a> · <a href="assets/rebuilt/browsergym.png">PNG</a> · <a href="examples/browsergym/#standalone-template">Standalone template</a></sub><br><img src="assets/rebuilt/browsergym.svg" alt="#1cc13d #7e8e96 #ff5752 #fdb538 #d1e8f2" title="#1cc13d #7e8e96 #ff5752 #fdb538 #d1e8f2" width="134"></td></tr>
</table>

<a id="pair-pace"></a>

<p align="center"><a href="examples/pace/figure.pdf"><img src="assets/pace.webp" width="78%" alt="PACE · Standalone template"></a></p>
<p align="center"><strong><a href="examples/pace/">PACE</a></strong> · Model editing<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/pace/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/pace/draw.py">Python</a> · <a href="examples/pace/figure.svg">SVG</a> · <a href="examples/pace/figure.pdf">PDF</a></sub></p>

<a id="pair-agentflow"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/agentflow.webp"><img src="assets/ref/agentflow.webp" width="100%" alt="AgentFlow · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/agentflow.png"><img src="assets/rebuilt/agentflow.png" width="100%" alt="agentflow · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/agentflow/">AgentFlow · Fig. 2</a></strong> · Multi-turn agents<br><sub><a href="https://arxiv.org/abs/2510.05592">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/agentflow/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/agentflow/draw.py">Python</a> · <a href="assets/rebuilt/agentflow.png">PNG</a> · <a href="examples/agentflow/#standalone-template">Standalone template</a></sub></td></tr>
</table>

Also in this category · [Modality fusion](#pair-cell-synergy)

<a id="maps"></a>

### 02　Taxonomies and maps

<a id="pair-blenderworld"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/blenderworld.webp"><img src="assets/ref/blenderworld.webp" width="100%" alt="BlenderWorld · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/blenderworld.png"><img src="assets/rebuilt/blenderworld.png" width="100%" alt="blenderworld · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/blenderworld/">BlenderWorld · Fig. 1</a></strong> · Radial taxonomy<br><sub><a href="https://arxiv.org/abs/2610.23986">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/blenderworld/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/blenderworld/draw.py">Python</a> · <a href="assets/rebuilt/blenderworld.png">PNG</a> · <a href="examples/blenderworld/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-airbench"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/airbench.webp"><img src="assets/ref/airbench.webp" width="100%" alt="AIR-Bench · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/airbench.png"><img src="assets/rebuilt/airbench.png" width="100%" alt="airbench · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/airbench/">AIR-Bench · Fig. 1</a></strong> · Coverage map<br><sub><a href="https://arxiv.org/abs/2407.17436">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/airbench/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/airbench/draw.py">Python</a> · <a href="assets/rebuilt/airbench.png">PNG</a> · <a href="examples/airbench/#standalone-template">Standalone template</a></sub><br><img src="assets/rebuilt/airbench.svg" alt="#6a6f82 #95a3b8 #f2aa84 #bbcce6 #f8d0bb" title="#6a6f82 #95a3b8 #f2aa84 #bbcce6 #f8d0bb" width="134"></td></tr>
</table>

<a id="pair-epireal"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/epireal.webp"><img src="assets/ref/epireal.webp" width="100%" alt="EpiRealBench · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/epireal.png"><img src="assets/rebuilt/epireal.png" width="100%" alt="epireal · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/epireal/">EpiRealBench · Fig. 1</a></strong> · Media library<br><sub><a href="https://arxiv.org/abs/2610.11112">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/epireal/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/epireal/draw.py">Python</a> · <a href="assets/rebuilt/epireal.png">PNG</a> · <a href="examples/epireal/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-browsesafe"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/browsesafe.webp"><img src="assets/ref/browsesafe.webp" width="100%" alt="BrowseSafe++ · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/browsesafe.png"><img src="assets/rebuilt/browsesafe.png" width="100%" alt="browsesafe · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/browsesafe/">BrowseSafe++ · Fig. 1</a></strong> · Site categories<br><sub><a href="https://arxiv.org/abs/2610.17457">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/browsesafe/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/browsesafe/draw.py">Python</a> · <a href="assets/rebuilt/browsesafe.png">PNG</a> · <a href="examples/browsesafe/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-site-atlas"></a>

<table>
<tr><th width="50%">Earlier version</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/site-atlas.webp"><img src="assets/ref/site-atlas.webp" width="100%" alt="Website atlas — Earlier version"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/site-atlas.png"><img src="assets/rebuilt/site-atlas.png" width="100%" alt="site-atlas · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/site-atlas/">Website atlas</a></strong> · Website atlas<br><sub><a href="https://github.com/wuyoscar/code2fig/tree/718ab04/examples/site-atlas">Previous code</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/site-atlas/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/site-atlas/draw.py">Python</a> · <a href="assets/rebuilt/site-atlas.png">PNG</a> · <a href="examples/site-atlas/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-dtap"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/dtap.webp"><img src="assets/ref/dtap.webp" width="100%" alt="DTAP · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/dtap.png"><img src="assets/rebuilt/dtap.png" width="100%" alt="dtap · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/dtap/">DTAP · Fig. 2</a></strong> · Environment wheel<br><sub><a href="https://arxiv.org/abs/2605.04808">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/dtap/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/dtap/draw.py">Python</a> · <a href="assets/rebuilt/dtap.png">PNG</a> · <a href="examples/dtap/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="interfaces"></a>

### 03　Interfaces and agent traces

<a id="pair-osworld"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/osworld.webp"><img src="assets/ref/osworld.webp" width="100%" alt="OSWorld · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/osworld.png"><img src="assets/rebuilt/osworld.png" width="100%" alt="osworld · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/osworld/">OSWorld · Fig. 1</a></strong> · Desktop traces<br><sub><a href="https://arxiv.org/abs/2404.07972">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/osworld/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/osworld/draw.py">Python</a> · <a href="assets/rebuilt/osworld.png">PNG</a> · <a href="examples/osworld/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-gui-agents"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/gui-agents.webp"><img src="assets/ref/gui-agents.webp" width="100%" alt="GUI agent survey · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/gui-agents.png"><img src="assets/rebuilt/gui-agents.png" width="100%" alt="gui-agents · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/gui-agents/">GUI agent survey · Fig. 1</a></strong> · Document workflow<br><sub><a href="https://arxiv.org/abs/2411.18279">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/gui-agents/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/gui-agents/draw.py">Python</a> · <a href="assets/rebuilt/gui-agents.png">PNG</a> · <a href="examples/gui-agents/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-reflexion"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/reflexion.webp"><img src="assets/ref/reflexion.webp" width="100%" alt="Reflexion · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/reflexion.png"><img src="assets/rebuilt/reflexion.png" width="100%" alt="reflexion · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/reflexion/">Reflexion · Fig. 1</a></strong> · Reflection traces<br><sub><a href="https://arxiv.org/abs/2303.11366">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/reflexion/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/reflexion/draw.py">Python</a> · <a href="assets/rebuilt/reflexion.png">PNG</a> · <a href="examples/reflexion/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-swebench"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/swebench.webp"><img src="assets/ref/swebench.webp" width="100%" alt="SWE-bench · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/swebench.png"><img src="assets/rebuilt/swebench.png" width="100%" alt="swebench · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/swebench/">SWE-bench · Fig. 1</a></strong> · Patch and tests<br><sub><a href="https://arxiv.org/abs/2310.06770">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/swebench/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/swebench/draw.py">Python</a> · <a href="assets/rebuilt/swebench.png">PNG</a> · <a href="examples/swebench/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="training"></a>

### 04　Training and representations

<a id="pair-pearl-tokens"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/pearl-tokens.webp"><img src="assets/ref/pearl-tokens.webp" width="100%" alt="PEARL · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/pearl-tokens.png"><img src="assets/rebuilt/pearl-tokens.png" width="100%" alt="pearl-tokens · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/pearl-tokens/">PEARL · Fig. 2</a></strong> · Token sampling<br><sub><a href="https://arxiv.org/abs/2611.05358v1">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/pearl-tokens/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/pearl-tokens/draw.py">Python</a> · <a href="assets/rebuilt/pearl-tokens.png">PNG</a> · <a href="examples/pearl-tokens/#standalone-template">Standalone template</a></sub><br><img src="assets/rebuilt/pearl-tokens.svg" alt="#b4523f #6b727f #4c7ad8 #e4816d #9fb7ea" title="#b4523f #6b727f #4c7ad8 #e4816d #9fb7ea" width="134"></td></tr>
</table>

<a id="pair-pearl-overview"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/pearl-overview.webp"><img src="assets/ref/pearl-overview.webp" width="100%" alt="PEARL · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/pearl-overview.png"><img src="assets/rebuilt/pearl-overview.png" width="100%" alt="pearl-overview · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/pearl-overview/">PEARL · Fig. 1</a></strong> · Intervention study<br><sub><a href="https://arxiv.org/abs/2611.05358v1">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/pearl-overview/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/pearl-overview/draw.py">Python</a> · <a href="assets/rebuilt/pearl-overview.png">PNG</a> · <a href="examples/pearl-overview/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-energy"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/energy.webp"><img src="assets/ref/energy.webp" width="100%" alt="Shaping Useful Noise · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/energy.png"><img src="assets/rebuilt/energy.png" width="100%" alt="energy · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/energy/">Shaping Useful Noise · Fig. 1</a></strong> · Noise distributions<br><sub><a href="https://arxiv.org/abs/2611.11962v1">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/energy/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/energy/draw.py">Python</a> · <a href="assets/rebuilt/energy.png">PNG</a> · <a href="examples/energy/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-refuse"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/refuse.webp"><img src="assets/ref/refuse.webp" width="100%" alt="ReFuse · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/refuse.png"><img src="assets/rebuilt/refuse.png" width="100%" alt="refuse · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/refuse/">ReFuse · Fig. 1</a></strong> · Decision boundary<br><sub><a href="https://arxiv.org/abs/2611.10258v1">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/refuse/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/refuse/draw.py">Python</a> · <a href="assets/rebuilt/refuse.png">PNG</a> · <a href="examples/refuse/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-deception"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/deception.webp"><img src="assets/ref/deception.webp" width="100%" alt="DeceptionBench · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/deception.png"><img src="assets/rebuilt/deception.png" width="100%" alt="deception · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/deception/">DeceptionBench · Fig. 1</a></strong> · Two-axis pyramid<br><sub><a href="https://arxiv.org/abs/2510.15501v2">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/deception/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/deception/draw.py">Python</a> · <a href="assets/rebuilt/deception.png">PNG</a> · <a href="examples/deception/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="datasets"></a>

### 05　Dataset construction and review

<a id="pair-mmjailbench"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/mmjailbench.webp"><img src="assets/ref/mmjailbench.webp" width="100%" alt="MMJailBench · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/mmjailbench/figure.pdf"><img src="assets/mmjailbench.webp" width="100%" alt="MMJailBench · Fig. 2 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/mmjailbench/">MMJailBench · Fig. 2</a></strong> · Benchmark design<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/mmjailbench/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2608.25490">Paper</a> · <a href="examples/mmjailbench/draw.py">Python</a> · <a href="examples/mmjailbench/figure.svg">SVG</a> · <a href="examples/mmjailbench/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-obligation"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/obligation.webp"><img src="assets/ref/obligation.webp" width="100%" alt="ObligationBench · Fig. 4 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/obligation.png"><img src="assets/rebuilt/obligation.png" width="100%" alt="obligation · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/obligation/">ObligationBench · Fig. 4</a></strong> · Human review<br><sub><a href="https://arxiv.org/abs/2610.11773">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/obligation/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/obligation/draw.py">Python</a> · <a href="assets/rebuilt/obligation.png">PNG</a> · <a href="examples/obligation/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-wildteaming"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/wildteaming.webp"><img src="assets/ref/wildteaming.webp" width="100%" alt="WildTeaming · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/wildteaming.png"><img src="assets/rebuilt/wildteaming.png" width="100%" alt="wildteaming · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/wildteaming/">WildTeaming · Fig. 1</a></strong> · Paired workflows<br><sub><a href="https://arxiv.org/abs/2406.18510">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/wildteaming/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/wildteaming/draw.py">Python</a> · <a href="assets/rebuilt/wildteaming.png">PNG</a> · <a href="examples/wildteaming/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-asb"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/asb.webp"><img src="assets/ref/asb.webp" width="100%" alt="ASB · Fig. 3 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/asb.png"><img src="assets/rebuilt/asb.png" width="100%" alt="asb · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/asb/">ASB · Fig. 3</a></strong> · Agent configurations<br><sub><a href="https://arxiv.org/abs/2410.02644">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/asb/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/asb/draw.py">Python</a> · <a href="assets/rebuilt/asb.png">PNG</a> · <a href="examples/asb/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="feedback"></a>

### 06　Multi-panel figures and feedback loops

<a id="pair-gmai"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/gmai.webp"><img src="assets/ref/gmai.webp" width="100%" alt="GMAI-MMBench · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/gmai/figure.pdf"><img src="assets/gmai.webp" width="100%" alt="GMAI-MMBench · Fig. 2 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/gmai/">GMAI-MMBench · Fig. 2</a></strong> · Anatomy callouts<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/gmai/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2408.03361">Paper</a> · <a href="examples/gmai/draw.py">Python</a> · <a href="examples/gmai/figure.svg">SVG</a> · <a href="examples/gmai/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-saver"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/saver.webp"><img src="assets/ref/saver.webp" width="100%" alt="SAVER · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/saver.png"><img src="assets/rebuilt/saver.png" width="100%" alt="saver · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/saver/">SAVER · Fig. 2</a></strong> · Governance map<br><sub><a href="https://arxiv.org/abs/2610.00093">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/saver/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/saver/draw.py">Python</a> · <a href="assets/rebuilt/saver.png">PNG</a> · <a href="examples/saver/#standalone-template">Standalone template</a></sub><br><img src="assets/rebuilt/saver.svg" alt="#156082 #e47a93 #baa7e0 #edabba #f5e9d5" title="#156082 #e47a93 #baa7e0 #edabba #f5e9d5" width="134"></td></tr>
</table>

<a id="pair-webthinker"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/webthinker.webp"><img src="assets/ref/webthinker.webp" width="100%" alt="WebThinker · Fig. 3 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/webthinker.png"><img src="assets/rebuilt/webthinker.png" width="100%" alt="webthinker · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/webthinker/">WebThinker · Fig. 3</a></strong> · Search and writing<br><sub><a href="https://arxiv.org/abs/2504.21776">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/webthinker/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/webthinker/draw.py">Python</a> · <a href="assets/rebuilt/webthinker.png">PNG</a> · <a href="examples/webthinker/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-trustvau"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/trustvau.webp"><img src="assets/ref/trustvau.webp" width="100%" alt="TrustVAU · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/trustvau.png"><img src="assets/rebuilt/trustvau.png" width="100%" alt="trustvau · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/trustvau/">TrustVAU · Fig. 1</a></strong> · Event matching<br><sub><a href="https://openreview.net/forum?id=7waVdY1WmW">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/trustvau/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/trustvau/draw.py">Python</a> · <a href="assets/rebuilt/trustvau.png">PNG</a> · <a href="examples/trustvau/#standalone-template">Standalone template</a></sub><br><img src="assets/rebuilt/trustvau.svg" alt="#2fc0b4 #ee939e #7cdfd6 #fde694 #d3f4f1" title="#2fc0b4 #ee939e #7cdfd6 #fde694 #d3f4f1" width="134"></td></tr>
</table>

<a id="cite"></a>

---

Each example credits its source in the folder. Cite the original paper when you build on its work.

<p align="center">
  <a href="docs/reproduction.md"><strong>Verification&nbsp;notes</strong></a> &nbsp;·&nbsp; <a href="icons/NOTICE.md"><strong>Icon&nbsp;credits</strong></a> &nbsp;·&nbsp; <a href="https://github.com/wuyoscar/GPT-Image2-Skill"><strong>GPT&nbsp;Image&nbsp;Skill</strong></a> &nbsp;·&nbsp; <a href="#top"><strong>Back&nbsp;to&nbsp;top</strong></a>
</p>
