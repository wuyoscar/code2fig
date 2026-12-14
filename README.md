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
  <a href="#reproductions"><strong>Reproductions</strong></a> · <a href="#gallery"><strong>Templates</strong></a> · <a href="#palettes"><strong>Palettes</strong></a> · <a href="#icons"><strong>Icons</strong></a> · <a href="#install"><strong>Setup</strong></a> · <a href="README.zh.md"><strong>中文</strong></a>
</p>

<p align="center">
  Rebuild a figure from a paper, or turn your own method into an editable diagram.
</p>

[![Paper originals on the left and code outputs on the right. Open the comparison PDF.](assets/overview.webp)](assets/overview.pdf)

<p align="center">
  <a href="assets/overview.pdf"><strong>Compare&nbsp;PDF</strong></a> &nbsp;·&nbsp; <a href="examples/safepro-stages/draw.py"><strong>Python</strong></a> &nbsp;·&nbsp; <a href="examples/osworld/draw.mjs"><strong>JS</strong></a> &nbsp;·&nbsp; <a href="examples/flow-grpo/draw.tex"><strong>TikZ</strong></a>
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

Download the source for one example and run it in its own folder. No model credentials are required.

| Source and tools | Command |
|---|---|
| [OSWorld · desktop traces](examples/osworld/draw.mjs)<br>Node.js and Chrome or Chromium | `node draw.mjs` |
| [Flow-GRPO · equations and feedback](examples/flow-grpo/draw.tex)<br>[LaTeX and TikZ](examples/flow-grpo/) | `pdflatex -no-shell-escape -jobname=tikz draw.tex` |
| [SAFE-PRO · sampling tree](examples/safepro-loops/draw.py)<br>[uv](https://docs.astral.sh/uv/) loads Python dependencies | `uv run draw.py` |

<details>
<summary>Browser requirements and the native PDF workflow</summary>

All [paper reproductions](#reproductions) and four templates print their PDF through Chrome, Chromium or Edge. The templates are [Agent workspaces](examples/isc-framework/), [Chat and file edits](examples/isc-agents/), [PACE](examples/pace/) and [LITMUS](examples/litmus/). `uv run` does not install the browser. Without one they write only the SVG. For a paper with native vector figures, run the following from a checkout.

```sh
uv run skills/code2fig-reproduce/scripts/layers.py paper.pdf --figure 2 --out work/fig2
uv run skills/code2fig-reproduce/scripts/powerpoint.py work/fig2/figure.pdf --render
```

The second command is optional. Automated slide printing requires LibreOffice. See [workflow and limitations](skills/code2fig-reproduce/references/workflow.md).

</details>

<a id="palettes"></a>

## Figure palettes

These colors come from the gallery SVGs. Click the sheet for a vector PDF, or ask the create skill to “draw a three-stage pipeline with the BrowserGym palette.” Reproductions keep their original colors.

[![Six figure palettes with illustrated examples and five hex values each](assets/palettes.svg)](assets/palettes.pdf)

[**PDF**](assets/palettes.pdf) · [**SVG**](assets/palettes.svg) · [**JSON**](skills/code2fig-create/assets/palettes.json) · [**Python**](docs/palettes.py)

[BrowserGym](examples/browsergym/figure.svg) · [SAVER](examples/saver/figure.svg) · [PEARL](examples/pearl-tokens/figure.svg) · [AIR-Bench](examples/airbench/figure.svg) · [LITMUS](examples/litmus/figure.svg) · [InternAgent](examples/internagent/figure.svg)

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

Select the left preview to enlarge the reference or the right to open the generated PDF. Each title opens the source notes and differences. Missing scientific images are left blank.

### Agent frameworks

<a id="pair-metagpt-sop"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/metagpt-sop.webp"><img src="assets/ref/metagpt-sop.webp" width="100%" alt="MetaGPT · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/metagpt-sop/figure.pdf"><img src="assets/metagpt-sop.webp" width="100%" alt="MetaGPT · Fig. 1 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/metagpt-sop/">MetaGPT · Fig. 1</a></strong> · Agents collaborating along a developing SOP<br><sub><a href="https://arxiv.org/abs/2308.00352">Paper</a> · <a href="examples/metagpt-sop/draw.py">Python</a> · <a href="examples/metagpt-sop/figure.svg">SVG</a> · <a href="examples/metagpt-sop/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-metagpt-roles"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/metagpt-roles.webp"><img src="assets/ref/metagpt-roles.webp" width="100%" alt="MetaGPT · Fig. 3 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/metagpt-roles/figure.pdf"><img src="assets/metagpt-roles.webp" width="100%" alt="MetaGPT · Fig. 3 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/metagpt-roles/">MetaGPT · Fig. 3</a></strong> · Role outputs of a 2048 game run<br><sub><a href="https://arxiv.org/abs/2308.00352">Paper</a> · <a href="examples/metagpt-roles/draw.py">Python</a> · <a href="examples/metagpt-roles/figure.svg">SVG</a> · <a href="examples/metagpt-roles/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-swe-agent"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/swe-agent.webp"><img src="assets/ref/swe-agent.webp" width="100%" alt="SWE-agent · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/swe-agent/figure.pdf"><img src="assets/swe-agent.webp" width="100%" alt="SWE-agent · Fig. 1 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/swe-agent/">SWE-agent · Fig. 1</a></strong> · Agent-computer interface between an LM agent and a computer<br><sub><a href="https://arxiv.org/abs/2405.15793">Paper</a> · <a href="examples/swe-agent/draw.py">Python</a> · <a href="examples/swe-agent/figure.svg">SVG</a> · <a href="examples/swe-agent/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-deepagent"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/deepagent.webp"><img src="assets/ref/deepagent.webp" width="100%" alt="DeepAgent · Fig. 3 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/deepagent/figure.pdf"><img src="assets/deepagent.webp" width="100%" alt="DeepAgent · Fig. 3 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/deepagent/">DeepAgent · Fig. 3</a></strong> · Framework with memory folding and ToolPO training<br><sub><a href="https://arxiv.org/abs/2510.21618">Paper</a> · <a href="examples/deepagent/draw.py">Python</a> · <a href="examples/deepagent/figure.svg">SVG</a> · <a href="examples/deepagent/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-internagent"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/internagent.webp"><img src="assets/ref/internagent.webp" width="100%" alt="InternAgent · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/internagent/figure.pdf"><img src="assets/internagent.webp" width="100%" alt="InternAgent · Fig. 2 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/internagent/">InternAgent · Fig. 2</a></strong> · Three capabilities of the closed-loop scientist agent<br><sub><a href="https://arxiv.org/abs/2505.16938">Paper</a> · <a href="examples/internagent/draw.py">Python</a> · <a href="examples/internagent/figure.svg">SVG</a> · <a href="examples/internagent/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-internagent-1.5"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/internagent-1.5.webp"><img src="assets/ref/internagent-1.5.webp" width="100%" alt="InternAgent-1.5 · Fig. 3 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/internagent-1.5/figure.pdf"><img src="assets/internagent-1.5.webp" width="100%" alt="InternAgent-1.5 · Fig. 3 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/internagent-1.5/">InternAgent-1.5 · Fig. 3</a></strong> · Generation, Verification and Evolution subsystems<br><sub><a href="https://arxiv.org/abs/2602.08990">Paper</a> · <a href="examples/internagent-1.5/draw.py">Python</a> · <a href="examples/internagent-1.5/figure.svg">SVG</a> · <a href="examples/internagent-1.5/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-isc-framework"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/isc-framework.webp"><img src="assets/ref/isc-framework.webp" width="100%" alt="ISC · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/isc-framework/figure.pdf"><img src="assets/isc-framework.webp" width="100%" alt="ISC · Fig. 2 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/isc-framework/">ISC · Fig. 2</a></strong> · Agent workspaces<br><sub><a href="https://arxiv.org/pdf/2603.23509v2#page=3">Paper</a> · <a href="examples/isc-framework/draw.py">Python</a> · <a href="examples/isc-framework/figure.svg">SVG</a> · <a href="examples/isc-framework/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-isc-agents"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/isc-agents.webp"><img src="assets/ref/isc-agents.webp" width="100%" alt="ISC · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/isc-agents/figure.pdf"><img src="assets/isc-agents.webp" width="100%" alt="ISC · Fig. 1 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/isc-agents/">ISC · Fig. 1</a></strong> · Chat and file edits<br><sub><a href="https://arxiv.org/pdf/2603.23509v2#page=2">Paper</a> · <a href="examples/isc-agents/draw.py">Python</a> · <a href="examples/isc-agents/figure.svg">SVG</a> · <a href="examples/isc-agents/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-agentoccam"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/agentoccam.webp"><img src="assets/ref/agentoccam.webp" width="100%" alt="AgentOccam · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/agentoccam/figure.pdf"><img src="assets/agentoccam.webp" width="100%" alt="AgentOccam · Fig. 1 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/agentoccam/">AgentOccam · Fig. 1</a></strong> · Action alignment<br><sub><a href="https://arxiv.org/abs/2410.13825">Paper</a> · <a href="examples/agentoccam/draw.py">Python</a> · <a href="examples/agentoccam/figure.svg">SVG</a> · <a href="examples/agentoccam/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-cua-lite"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/cua-lite.webp"><img src="assets/ref/cua-lite.webp" width="100%" alt="CUA-Lite · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/cua-lite/figure.pdf"><img src="assets/cua-lite.webp" width="100%" alt="CUA-Lite · Fig. 1 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/cua-lite/">CUA-Lite · Fig. 1</a></strong> · Interaction traces<br><sub><a href="https://arxiv.org/abs/2610.26071v1">Paper</a> · <a href="examples/cua-lite/draw.py">Python</a> · <a href="examples/cua-lite/figure.svg">SVG</a> · <a href="examples/cua-lite/figure.pdf">PDF</a></sub></td></tr>
</table>

### Benchmarks and data pipelines

<a id="pair-multitrust"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/multitrust.webp"><img src="assets/ref/multitrust.webp" width="100%" alt="MultiTrust · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/multitrust/figure.pdf"><img src="assets/multitrust.webp" width="100%" alt="MultiTrust · Fig. 1 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/multitrust/">MultiTrust · Fig. 1</a></strong> · Framework of the MultiTrust benchmark<br><sub><a href="https://arxiv.org/abs/2406.07057">Paper</a> · <a href="examples/multitrust/draw.py">Python</a> · <a href="examples/multitrust/figure.svg">SVG</a> · <a href="examples/multitrust/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-medmemorybench"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/medmemorybench.webp"><img src="assets/ref/medmemorybench.webp" width="100%" alt="MedMemoryBench · Fig. 3 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/medmemorybench/figure.pdf"><img src="assets/medmemorybench.webp" width="100%" alt="MedMemoryBench · Fig. 3 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/medmemorybench/">MedMemoryBench · Fig. 3</a></strong> · Four-stage data construction pipeline<br><sub><a href="https://arxiv.org/abs/2605.11814">Paper</a> · <a href="examples/medmemorybench/draw.py">Python</a> · <a href="examples/medmemorybench/figure.svg">SVG</a> · <a href="examples/medmemorybench/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-stegomemory"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/stegomemory.webp"><img src="assets/ref/stegomemory.webp" width="100%" alt="StegoMemory · Fig. 3 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/stegomemory/figure.pdf"><img src="assets/stegomemory.webp" width="100%" alt="StegoMemory · Fig. 3 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/stegomemory/">StegoMemory · Fig. 3</a></strong> · Attacks and benchmarks targeting agent memory<br><sub><a href="https://arxiv.org/abs/2610.04589">Paper</a> · <a href="examples/stegomemory/draw.py">Python</a> · <a href="examples/stegomemory/figure.svg">SVG</a> · <a href="examples/stegomemory/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-litmus"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/litmus.webp"><img src="assets/ref/litmus.webp" width="100%" alt="LITMUS · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/litmus/figure.pdf"><img src="assets/litmus.webp" width="100%" alt="LITMUS · Fig. 2 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/litmus/">LITMUS · Fig. 2</a></strong> · Dataset structure<br><sub><a href="https://arxiv.org/abs/2605.10779">Paper</a> · <a href="examples/litmus/draw.py">Python</a> · <a href="examples/litmus/figure.svg">SVG</a> · <a href="examples/litmus/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-safepro-stages"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/safepro-stages.webp"><img src="assets/ref/safepro-stages.webp" width="100%" alt="SAFE-PRO · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/safepro-stages/figure.pdf"><img src="assets/safepro-stages.webp" width="100%" alt="SAFE-PRO · Fig. 2 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/safepro-stages/">SAFE-PRO · Fig. 2</a></strong> · Six-stage pipeline<br><sub><a href="https://arxiv.org/abs/2610.22068">Paper</a> · <a href="examples/safepro-stages/draw.py">Python</a> · <a href="examples/safepro-stages/figure.svg">SVG</a> · <a href="examples/safepro-stages/figure.pdf">PDF</a></sub></td></tr>
</table>

### Tables

<a id="pair-vsi-bench"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/vsi-bench.webp"><img src="assets/ref/vsi-bench.webp" width="100%" alt="VSI-Bench · Table 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/vsi-bench/figure.pdf"><img src="assets/vsi-bench.webp" width="100%" alt="VSI-Bench · Table 1 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/vsi-bench/">VSI-Bench · Table 1</a></strong> · Evaluation results with radar chart<br><sub><a href="https://arxiv.org/abs/2412.14171">Paper</a> · <a href="examples/vsi-bench/draw.py">Python</a> · <a href="examples/vsi-bench/figure.svg">SVG</a> · <a href="examples/vsi-bench/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-supergpqa"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/supergpqa.webp"><img src="assets/ref/supergpqa.webp" width="100%" alt="SuperGPQA · Table 14 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/supergpqa/figure.pdf"><img src="assets/supergpqa.webp" width="100%" alt="SuperGPQA · Table 14 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/supergpqa/">SuperGPQA · Table 14</a></strong> · Top five models per subfield<br><sub><a href="https://arxiv.org/abs/2502.14739">Paper</a> · <a href="examples/supergpqa/draw.py">Python</a> · <a href="examples/supergpqa/figure.svg">SVG</a> · <a href="examples/supergpqa/figure.pdf">PDF</a></sub></td></tr>
</table>

### Multi-panel science figures

<a id="pair-scamper"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/scamper.webp"><img src="assets/ref/scamper.webp" width="100%" alt="SCAMPER · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/scamper/figure.pdf"><img src="assets/scamper.webp" width="100%" alt="SCAMPER · Fig. 1 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/scamper/">SCAMPER · Fig. 1</a></strong> · Four training stages<br><sub><a href="https://arxiv.org/abs/2610.27279">Paper</a> · <a href="examples/scamper/draw.py">Python</a> · <a href="examples/scamper/figure.svg">SVG</a> · <a href="examples/scamper/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-matinvent"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/matinvent.webp"><img src="assets/ref/matinvent.webp" width="100%" alt="MatInvent · Fig. 4 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/matinvent/figure.pdf"><img src="assets/matinvent.webp" width="100%" alt="MatInvent · Fig. 4 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/matinvent/">MatInvent · Fig. 4</a></strong> · Magnet design: target distribution, progress, examples<br><sub><a href="https://www.nature.com/articles/s42256-026-01334-5">Paper</a> · <a href="examples/matinvent/draw.py">Python</a> · <a href="examples/matinvent/figure.svg">SVG</a> · <a href="examples/matinvent/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-cell-synergy"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/cell-synergy.webp"><img src="assets/ref/cell-synergy.webp" width="100%" alt="Cell synergy · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/cell-synergy/figure.pdf"><img src="assets/cell-synergy.webp" width="100%" alt="Cell synergy · Fig. 1 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/cell-synergy/">Cell synergy · Fig. 1</a></strong> · Fusion in CFMs: pipeline, tasks, information decomposition<br><sub><a href="https://www.nature.com/articles/s42256-026-01328-3">Paper</a> · <a href="examples/cell-synergy/draw.py">Python</a> · <a href="examples/cell-synergy/figure.svg">SVG</a> · <a href="examples/cell-synergy/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-textgrad"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/textgrad.webp"><img src="assets/ref/textgrad.webp" width="100%" alt="TextGrad · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/textgrad/figure.pdf"><img src="assets/textgrad.webp" width="100%" alt="TextGrad · Fig. 1 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/textgrad/">TextGrad · Fig. 1</a></strong> · Text gradients<br><sub><a href="https://www.nature.com/articles/s41586-025-08661-4">Paper</a> · <a href="examples/textgrad/draw.py">Python</a> · <a href="examples/textgrad/figure.svg">SVG</a> · <a href="examples/textgrad/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-flow-grpo"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/flow-grpo.webp"><img src="assets/ref/flow-grpo.webp" width="100%" alt="AgentFlow · Flow-GRPO · Fig. 4 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/flow-grpo/tikz.pdf"><img src="assets/flow-grpo.webp" width="100%" alt="AgentFlow · Flow-GRPO · Fig. 4 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/flow-grpo/">AgentFlow · Flow-GRPO · Fig. 4</a></strong> · Grouped rollouts<br><sub><a href="https://arxiv.org/abs/2510.05592">Paper</a> · <a href="examples/flow-grpo/draw.tex">TikZ</a> · <a href="examples/flow-grpo/draw.py">Python alternative</a> · <a href="examples/flow-grpo/tikz.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-safepro-loops"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/safepro-loops.webp"><img src="assets/ref/safepro-loops.webp" width="100%" alt="SAFE-PRO · Fig. 4 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/safepro-loops/figure.pdf"><img src="assets/safepro-loops.webp" width="100%" alt="SAFE-PRO · Fig. 4 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/safepro-loops/">SAFE-PRO · Fig. 4</a></strong> · Nested feedback<br><sub><a href="https://arxiv.org/abs/2610.22068">Paper</a> · <a href="examples/safepro-loops/draw.py">Python</a> · <a href="examples/safepro-loops/figure.svg">SVG</a> · <a href="examples/safepro-loops/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="gallery"></a>

## Figure templates

These scripts adapt the layout of a reference. Compare the panels before reusing a template. Labels, icons and examples may differ. The website atlas compares two design versions. PACE has no verified public reference.

To preserve the original windows, fonts and layers, start with the paper PDF. See the [GUI Agent Survey reconstruction command](examples/gui-agents/#reproduce-from-the-original-pdf). The right column shows what the standalone templates produce.

<p align="center">
  <a href="#systems"><strong>Systems</strong></a> &nbsp;·&nbsp; <a href="#maps"><strong>Maps</strong></a> &nbsp;·&nbsp; <a href="#interfaces"><strong>Interfaces</strong></a> &nbsp;·&nbsp; <a href="#training"><strong>Training</strong></a> &nbsp;·&nbsp; <a href="#datasets"><strong>Datasets</strong></a> &nbsp;·&nbsp; <a href="#feedback"><strong>Feedback</strong></a>
</p>

<a id="systems"></a>

### 01　Frameworks and systems

<a id="pair-browsergym"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/browsergym.webp"><img src="assets/ref/browsergym.webp" width="100%" alt="BrowserGym · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/browsergym/figure.pdf"><img src="assets/browsergym.webp" width="100%" alt="BrowserGym · Fig. 1 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/browsergym/">BrowserGym · Fig. 1</a></strong> · Browser layers<br><sub><a href="https://arxiv.org/abs/2412.05467">Paper</a> · <a href="examples/browsergym/draw.py">Python</a> · <a href="examples/browsergym/figure.svg">SVG</a> · <a href="examples/browsergym/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-pace"></a>

<table>
<tr><th width="50%">Reference</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle">Screenshot withheld<br><sub>Paper source unconfirmed</sub></td>
<td align="center" valign="middle"><a href="examples/pace/figure.pdf"><img src="assets/pace.webp" width="100%" alt="PACE — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/pace/">PACE</a></strong> · Model editing<br><sub><a href="examples/pace/draw.py">Python</a> · <a href="examples/pace/figure.svg">SVG</a> · <a href="examples/pace/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-agentflow"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/agentflow.webp"><img src="assets/ref/agentflow.webp" width="100%" alt="AgentFlow · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/agentflow/figure.pdf"><img src="assets/agentflow.webp" width="100%" alt="AgentFlow · Fig. 2 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/agentflow/">AgentFlow · Fig. 2</a></strong> · Multi-turn agents<br><sub><a href="https://arxiv.org/abs/2510.05592">Paper</a> · <a href="examples/agentflow/draw.py">Python</a> · <a href="examples/agentflow/figure.svg">SVG</a> · <a href="examples/agentflow/figure.pdf">PDF</a></sub></td></tr>
</table>

Also in this category · [Modality fusion](#pair-cell-synergy)

<a id="maps"></a>

### 02　Taxonomies and maps

<a id="pair-blenderworld"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/blenderworld.webp"><img src="assets/ref/blenderworld.webp" width="100%" alt="BlenderWorld · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/blenderworld/figure.pdf"><img src="assets/blenderworld.webp" width="100%" alt="BlenderWorld · Fig. 1 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/blenderworld/">BlenderWorld · Fig. 1</a></strong> · Radial taxonomy<br><sub><a href="https://arxiv.org/abs/2610.23986">Paper</a> · <a href="examples/blenderworld/draw.py">Python</a> · <a href="examples/blenderworld/figure.svg">SVG</a> · <a href="examples/blenderworld/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-airbench"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/airbench.webp"><img src="assets/ref/airbench.webp" width="100%" alt="AIR-Bench · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/airbench/figure.pdf"><img src="assets/airbench.webp" width="100%" alt="AIR-Bench · Fig. 1 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/airbench/">AIR-Bench · Fig. 1</a></strong> · Coverage map<br><sub><a href="https://arxiv.org/abs/2407.17436">Paper</a> · <a href="examples/airbench/draw.py">Python</a> · <a href="examples/airbench/figure.svg">SVG</a> · <a href="examples/airbench/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-epireal"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/epireal.webp"><img src="assets/ref/epireal.webp" width="100%" alt="EpiRealBench · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/epireal/figure.pdf"><img src="assets/epireal.webp" width="100%" alt="EpiRealBench · Fig. 1 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/epireal/">EpiRealBench · Fig. 1</a></strong> · Media library<br><sub><a href="https://arxiv.org/abs/2610.11112">Paper</a> · <a href="examples/epireal/draw.py">Python</a> · <a href="examples/epireal/figure.svg">SVG</a> · <a href="examples/epireal/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-browsesafe"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/browsesafe.webp"><img src="assets/ref/browsesafe.webp" width="100%" alt="BrowseSafe++ · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/browsesafe/figure.pdf"><img src="assets/browsesafe.webp" width="100%" alt="BrowseSafe++ · Fig. 1 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/browsesafe/">BrowseSafe++ · Fig. 1</a></strong> · Site categories<br><sub><a href="https://arxiv.org/abs/2610.17457">Paper</a> · <a href="examples/browsesafe/draw.py">Python</a> · <a href="examples/browsesafe/figure.svg">SVG</a> · <a href="examples/browsesafe/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-site-atlas"></a>

<table>
<tr><th width="50%">Earlier version</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/site-atlas.webp"><img src="assets/ref/site-atlas.webp" width="100%" alt="Website atlas — Earlier version"></a></td>
<td align="center" valign="middle"><a href="examples/site-atlas/figure.pdf"><img src="assets/site-atlas.webp" width="100%" alt="Website atlas — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/site-atlas/">Website atlas</a></strong> · Website atlas<br><sub><a href="https://github.com/wuyoscar/code2fig/tree/718ab04/examples/site-atlas">Previous code</a> · <a href="examples/site-atlas/draw.py">Python</a> · <a href="examples/site-atlas/figure.svg">SVG</a> · <a href="examples/site-atlas/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-dtap"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/dtap.webp"><img src="assets/ref/dtap.webp" width="100%" alt="DTAP · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/dtap/figure.pdf"><img src="assets/dtap.webp" width="100%" alt="DTAP · Fig. 2 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/dtap/">DTAP · Fig. 2</a></strong> · Environment wheel<br><sub><a href="https://arxiv.org/abs/2605.04808">Paper</a> · <a href="examples/dtap/draw.py">Python</a> · <a href="examples/dtap/figure.svg">SVG</a> · <a href="examples/dtap/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="interfaces"></a>

### 03　Interfaces and agent traces

<a id="pair-osworld"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/osworld.webp"><img src="assets/ref/osworld.webp" width="100%" alt="OSWorld · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/osworld/figure.pdf"><img src="assets/osworld.webp" width="100%" alt="OSWorld · Fig. 1 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/osworld/">OSWorld · Fig. 1</a></strong> · Desktop traces<br><sub><a href="https://arxiv.org/abs/2404.07972">Paper</a> · <a href="examples/osworld/draw.mjs">JavaScript</a> · <a href="examples/osworld/figure.svg">SVG</a> · <a href="examples/osworld/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-gui-agents"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/gui-agents.webp"><img src="assets/ref/gui-agents.webp" width="100%" alt="GUI agent survey · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/gui-agents/figure.pdf"><img src="assets/gui-agents.webp" width="100%" alt="GUI agent survey · Fig. 1 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/gui-agents/">GUI agent survey · Fig. 1</a></strong> · Document workflow<br><sub><a href="https://arxiv.org/abs/2411.18279">Paper</a> · <a href="examples/gui-agents/draw.py">Python</a> · <a href="examples/gui-agents/figure.svg">SVG</a> · <a href="examples/gui-agents/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-reflexion"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/reflexion.webp"><img src="assets/ref/reflexion.webp" width="100%" alt="Reflexion · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/reflexion/figure.pdf"><img src="assets/reflexion.webp" width="100%" alt="Reflexion · Fig. 1 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/reflexion/">Reflexion · Fig. 1</a></strong> · Reflection traces<br><sub><a href="https://arxiv.org/abs/2303.11366">Paper</a> · <a href="examples/reflexion/draw.py">Python</a> · <a href="examples/reflexion/figure.svg">SVG</a> · <a href="examples/reflexion/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-swebench"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/swebench.webp"><img src="assets/ref/swebench.webp" width="100%" alt="SWE-bench · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/swebench/figure.pdf"><img src="assets/swebench.webp" width="100%" alt="SWE-bench · Fig. 1 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/swebench/">SWE-bench · Fig. 1</a></strong> · Patch and tests<br><sub><a href="https://arxiv.org/abs/2310.06770">Paper</a> · <a href="examples/swebench/draw.py">Python</a> · <a href="examples/swebench/figure.svg">SVG</a> · <a href="examples/swebench/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="training"></a>

### 04　Training and representations

<a id="pair-pearl-tokens"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/pearl-tokens.webp"><img src="assets/ref/pearl-tokens.webp" width="100%" alt="PEARL · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/pearl-tokens/figure.pdf"><img src="assets/pearl-tokens.webp" width="100%" alt="PEARL · Fig. 2 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/pearl-tokens/">PEARL · Fig. 2</a></strong> · Token sampling<br><sub><a href="https://arxiv.org/abs/2611.05358v1">Paper</a> · <a href="examples/pearl-tokens/draw.py">Python</a> · <a href="examples/pearl-tokens/figure.svg">SVG</a> · <a href="examples/pearl-tokens/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-pearl-overview"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/pearl-overview.webp"><img src="assets/ref/pearl-overview.webp" width="100%" alt="PEARL · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/pearl-overview/figure.pdf"><img src="assets/pearl-overview.webp" width="100%" alt="PEARL · Fig. 1 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/pearl-overview/">PEARL · Fig. 1</a></strong> · Intervention study<br><sub><a href="https://arxiv.org/abs/2611.05358v1">Paper</a> · <a href="examples/pearl-overview/draw.py">Python</a> · <a href="examples/pearl-overview/figure.svg">SVG</a> · <a href="examples/pearl-overview/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-energy"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/energy.webp"><img src="assets/ref/energy.webp" width="100%" alt="Shaping Useful Noise · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/energy/figure.pdf"><img src="assets/energy.webp" width="100%" alt="Shaping Useful Noise · Fig. 1 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/energy/">Shaping Useful Noise · Fig. 1</a></strong> · Noise distributions<br><sub><a href="https://arxiv.org/abs/2611.11962v1">Paper</a> · <a href="examples/energy/draw.py">Python</a> · <a href="examples/energy/figure.svg">SVG</a> · <a href="examples/energy/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-refuse"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/refuse.webp"><img src="assets/ref/refuse.webp" width="100%" alt="ReFuse · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/refuse/figure.pdf"><img src="assets/refuse.webp" width="100%" alt="ReFuse · Fig. 1 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/refuse/">ReFuse · Fig. 1</a></strong> · Decision boundary<br><sub><a href="https://arxiv.org/abs/2611.10258v1">Paper</a> · <a href="examples/refuse/draw.py">Python</a> · <a href="examples/refuse/figure.svg">SVG</a> · <a href="examples/refuse/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-deception"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/deception.webp"><img src="assets/ref/deception.webp" width="100%" alt="DeceptionBench · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/deception/figure.pdf"><img src="assets/deception.webp" width="100%" alt="DeceptionBench · Fig. 1 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/deception/">DeceptionBench · Fig. 1</a></strong> · Two-axis pyramid<br><sub><a href="https://arxiv.org/abs/2510.15501v2">Paper</a> · <a href="examples/deception/draw.py">Python</a> · <a href="examples/deception/figure.svg">SVG</a> · <a href="examples/deception/figure.pdf">PDF</a></sub></td></tr>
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
<tr><td colspan="2" align="center"><strong><a href="examples/mmjailbench/">MMJailBench · Fig. 2</a></strong> · Benchmark design<br><sub><a href="https://arxiv.org/abs/2608.25490">Paper</a> · <a href="examples/mmjailbench/draw.py">Python</a> · <a href="examples/mmjailbench/figure.svg">SVG</a> · <a href="examples/mmjailbench/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-obligation"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/obligation.webp"><img src="assets/ref/obligation.webp" width="100%" alt="ObligationBench · Fig. 4 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/obligation/figure.pdf"><img src="assets/obligation.webp" width="100%" alt="ObligationBench · Fig. 4 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/obligation/">ObligationBench · Fig. 4</a></strong> · Human review<br><sub><a href="https://arxiv.org/abs/2610.11773">Paper</a> · <a href="examples/obligation/draw.py">Python</a> · <a href="examples/obligation/figure.svg">SVG</a> · <a href="examples/obligation/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-wildteaming"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/wildteaming.webp"><img src="assets/ref/wildteaming.webp" width="100%" alt="WildTeaming · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/wildteaming/figure.pdf"><img src="assets/wildteaming.webp" width="100%" alt="WildTeaming · Fig. 1 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/wildteaming/">WildTeaming · Fig. 1</a></strong> · Paired workflows<br><sub><a href="https://arxiv.org/abs/2406.18510">Paper</a> · <a href="examples/wildteaming/draw.py">Python</a> · <a href="examples/wildteaming/figure.svg">SVG</a> · <a href="examples/wildteaming/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-asb"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/asb.webp"><img src="assets/ref/asb.webp" width="100%" alt="ASB · Fig. 3 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/asb/figure.pdf"><img src="assets/asb.webp" width="100%" alt="ASB · Fig. 3 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/asb/">ASB · Fig. 3</a></strong> · Agent configurations<br><sub><a href="https://arxiv.org/abs/2410.02644">Paper</a> · <a href="examples/asb/draw.py">Python</a> · <a href="examples/asb/figure.svg">SVG</a> · <a href="examples/asb/figure.pdf">PDF</a></sub></td></tr>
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
<tr><td colspan="2" align="center"><strong><a href="examples/gmai/">GMAI-MMBench · Fig. 2</a></strong> · Anatomy callouts<br><sub><a href="https://arxiv.org/abs/2408.03361">Paper</a> · <a href="examples/gmai/draw.py">Python</a> · <a href="examples/gmai/figure.svg">SVG</a> · <a href="examples/gmai/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-saver"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/saver.webp"><img src="assets/ref/saver.webp" width="100%" alt="SAVER · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/saver/figure.pdf"><img src="assets/saver.webp" width="100%" alt="SAVER · Fig. 2 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/saver/">SAVER · Fig. 2</a></strong> · Governance map<br><sub><a href="https://arxiv.org/abs/2610.00093">Paper</a> · <a href="examples/saver/draw.py">Python</a> · <a href="examples/saver/figure.svg">SVG</a> · <a href="examples/saver/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-webthinker"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/webthinker.webp"><img src="assets/ref/webthinker.webp" width="100%" alt="WebThinker · Fig. 3 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/webthinker/figure.pdf"><img src="assets/webthinker.webp" width="100%" alt="WebThinker · Fig. 3 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/webthinker/">WebThinker · Fig. 3</a></strong> · Search and writing<br><sub><a href="https://arxiv.org/abs/2504.21776">Paper</a> · <a href="examples/webthinker/draw.py">Python</a> · <a href="examples/webthinker/figure.svg">SVG</a> · <a href="examples/webthinker/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-trustvau"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/trustvau.webp"><img src="assets/ref/trustvau.webp" width="100%" alt="TrustVAU · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="examples/trustvau/figure.pdf"><img src="assets/trustvau.webp" width="100%" alt="TrustVAU · Fig. 1 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/trustvau/">TrustVAU · Fig. 1</a></strong> · Event matching<br><sub><a href="https://openreview.net/forum?id=7waVdY1WmW">Paper</a> · <a href="examples/trustvau/draw.py">Python</a> · <a href="examples/trustvau/figure.svg">SVG</a> · <a href="examples/trustvau/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="cite"></a>

---

Each example credits its source in the folder. Cite the original paper when you build on its work.

<p align="center">
  <a href="docs/reproduction.md"><strong>Verification&nbsp;notes</strong></a> &nbsp;·&nbsp; <a href="icons/NOTICE.md"><strong>Icon&nbsp;credits</strong></a> &nbsp;·&nbsp; <a href="https://github.com/wuyoscar/GPT-Image2-Skill"><strong>GPT&nbsp;Image&nbsp;Skill</strong></a> &nbsp;·&nbsp; <a href="#top"><strong>Back&nbsp;to&nbsp;top</strong></a>
</p>
