<a id="top"></a>

<p align="center"><img src="assets/code2fig.svg" width="100%" alt="code2fig · Editable research figures from code"></p>

<p align="center">
  <a href="#reproductions"><strong>14&nbsp;reproductions</strong></a> &nbsp;·&nbsp; <a href="#gallery"><strong>36&nbsp;templates</strong></a> &nbsp;·&nbsp; <a href="#icons"><strong>Icons</strong></a> &nbsp;·&nbsp; <a href="#install"><strong>Install &amp; update</strong></a> &nbsp;·&nbsp; <a href="README.zh.md"><strong>中文</strong></a>
</p>

<p align="center">
  Rebuild a figure from a paper, or turn your own method into an editable diagram.
</p>

[![Six examples. Open the PDF for the full gallery.](assets/overview.webp)](assets/overview.pdf)

<p align="center">
  <a href="assets/overview.pdf"><strong>Gallery&nbsp;PDF</strong></a> &nbsp;·&nbsp; <a href="examples/safepro-stages/draw.py"><strong>Python</strong></a> &nbsp;·&nbsp; <a href="examples/osworld/draw.mjs"><strong>JS</strong></a> &nbsp;·&nbsp; <a href="examples/flow-grpo/draw.tex"><strong>TikZ</strong></a>
</p>

<a id="icons"></a>

## Model and provider icons

[![OpenAI, Claude, Gemini, DeepSeek, Qwen, Kimi, Grok, Mistral, Copilot and Hugging Face](assets/models.svg)](icons/)

**76 transparent vector icons for 40 brands** from [Lobe Icons](icons/NOTICE.md). Use the SVG in a diagram or the matching PDF in LaTeX. The create skill includes the full set offline.

<p align="center">
  <a href="icons/"><strong>Browse&nbsp;icons</strong></a> &nbsp;·&nbsp; <a href="icons/atlas.pdf"><strong>Icon&nbsp;sheet</strong></a> &nbsp;·&nbsp; <a href="skills/code2fig-create/assets/icons.zip"><strong>Download&nbsp;ZIP</strong></a>
</p>

<a id="install"></a>

## Install and update

Install both skills from your project root. Keep only the agent you use after `--agent`.

```sh
npx --yes skills@latest add wuyoscar/code2fig --skill code2fig-reproduce code2fig-create --agent codex claude-code -y
```

Or send your agent the [setup guide](docs/install.md) with this request.

> Use docs/install.md in wuyoscar/code2fig to install or update both skills. Preserve my existing scope and local edits, then verify both skills.

<details>
<summary><strong>Check for updates and update only code2fig</strong></summary>

**Already installed** Check first. If you see `has local changes`, back up edits outside the skill folders. For global installs replace `--project` with `--global` in both commands.

```sh
npx --yes skills@latest check --project --source wuyoscar/code2fig
```

Once an update is available and local edits are resolved, update only the skills from this repository.

```sh
npx --yes skills@latest update --project --source wuyoscar/code2fig
```

A manual copy may be untracked. [Locate the active copy](docs/install.md#find-the-active-copy) before updating it.

</details>

### Try a request

| Start with | Ask your agent |
|---|---|
| A PDF and figure number | [`$code2fig-reproduce`](skills/code2fig-reproduce/SKILL.md) Rebuild Figure 2 from my paper. Keep the fonts and arrow paths. Give me code, a comparison PDF and editable PowerPoint. |
| A new research idea | [`$code2fig-create`](skills/code2fig-create/SKILL.md) Draw my method in three stages. Use the Claude and Gemini icons from the library and fit the figure to seven inches. |

<details>
<summary>How the two skills choose tools and check the result</summary>

**Reproduce** inspects the whole figure and zooms in on each region before coding. The agent records colors, type, icon details, dashes, arrowheads and shadows, preserves original paths and fonts where available, then checks the delivered render against those notes. Screenshots can leave gaps. Photos remain pictures in PowerPoint.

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

<a id="reproductions"></a>

## Paper reproductions

Each row puts the figure from the paper beside a rebuild drawn by one script. The script reads no paper and embeds none of its images. Photos and other scientific images are left as empty frames. Each folder lists the remaining differences.

### Agent frameworks

<table>
<tr><th width="50%">Original</th><th width="50%">Rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="https://arxiv.org/abs/2308.00352"><img src="assets/ref/metagpt-sop.webp" alt="MetaGPT Fig. 1, original" width="100%"></a></td>
<td align="center" valign="middle"><a href="examples/metagpt-sop/figure.pdf"><img src="assets/metagpt-sop.webp" alt="MetaGPT Fig. 1, rebuild" width="100%"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/metagpt-sop/">MetaGPT · Fig. 1</a></strong> · Agents collaborating along a developing SOP<br><sub><a href="https://arxiv.org/abs/2308.00352">Paper</a> · <a href="examples/metagpt-sop/draw.py">Code</a> · <a href="examples/metagpt-sop/figure.svg">SVG</a> · <a href="examples/metagpt-sop/figure.pdf">PDF</a></sub></td></tr>
<tr>
<td align="center" valign="middle"><a href="https://arxiv.org/abs/2308.00352"><img src="assets/ref/metagpt-roles.webp" alt="MetaGPT Fig. 3, original" width="100%"></a></td>
<td align="center" valign="middle"><a href="examples/metagpt-roles/figure.pdf"><img src="assets/metagpt-roles.webp" alt="MetaGPT Fig. 3, rebuild" width="100%"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/metagpt-roles/">MetaGPT · Fig. 3</a></strong> · Role outputs of a 2048 game run<br><sub><a href="https://arxiv.org/abs/2308.00352">Paper</a> · <a href="examples/metagpt-roles/draw.py">Code</a> · <a href="examples/metagpt-roles/figure.svg">SVG</a> · <a href="examples/metagpt-roles/figure.pdf">PDF</a></sub></td></tr>
<tr>
<td align="center" valign="middle"><a href="https://arxiv.org/abs/2405.15793"><img src="assets/ref/swe-agent.webp" alt="SWE-agent Fig. 1, original" width="100%"></a></td>
<td align="center" valign="middle"><a href="examples/swe-agent/figure.pdf"><img src="assets/swe-agent.webp" alt="SWE-agent Fig. 1, rebuild" width="100%"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/swe-agent/">SWE-agent · Fig. 1</a></strong> · Agent-computer interface between an LM agent and a computer<br><sub><a href="https://arxiv.org/abs/2405.15793">Paper</a> · <a href="examples/swe-agent/draw.py">Code</a> · <a href="examples/swe-agent/figure.svg">SVG</a> · <a href="examples/swe-agent/figure.pdf">PDF</a></sub></td></tr>
<tr>
<td align="center" valign="middle"><a href="https://arxiv.org/abs/2510.21618"><img src="assets/ref/deepagent.webp" alt="DeepAgent Fig. 3, original" width="100%"></a></td>
<td align="center" valign="middle"><a href="examples/deepagent/figure.pdf"><img src="assets/deepagent.webp" alt="DeepAgent Fig. 3, rebuild" width="100%"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/deepagent/">DeepAgent · Fig. 3</a></strong> · Framework with memory folding and ToolPO training<br><sub><a href="https://arxiv.org/abs/2510.21618">Paper</a> · <a href="examples/deepagent/draw.py">Code</a> · <a href="examples/deepagent/figure.svg">SVG</a> · <a href="examples/deepagent/figure.pdf">PDF</a></sub></td></tr>
<tr>
<td align="center" valign="middle"><a href="https://arxiv.org/abs/2505.16938"><img src="assets/ref/internagent.webp" alt="InternAgent Fig. 2, original" width="100%"></a></td>
<td align="center" valign="middle"><a href="examples/internagent/figure.pdf"><img src="assets/internagent.webp" alt="InternAgent Fig. 2, rebuild" width="100%"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/internagent/">InternAgent · Fig. 2</a></strong> · Three capabilities of the closed-loop scientist agent<br><sub><a href="https://arxiv.org/abs/2505.16938">Paper</a> · <a href="examples/internagent/draw.py">Code</a> · <a href="examples/internagent/figure.svg">SVG</a> · <a href="examples/internagent/figure.pdf">PDF</a></sub></td></tr>
<tr>
<td align="center" valign="middle"><a href="https://arxiv.org/abs/2602.08990"><img src="assets/ref/internagent-1.5.webp" alt="InternAgent-1.5 Fig. 3, original" width="100%"></a></td>
<td align="center" valign="middle"><a href="examples/internagent-1.5/figure.pdf"><img src="assets/internagent-1.5.webp" alt="InternAgent-1.5 Fig. 3, rebuild" width="100%"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/internagent-1.5/">InternAgent-1.5 · Fig. 3</a></strong> · Generation, Verification and Evolution subsystems<br><sub><a href="https://arxiv.org/abs/2602.08990">Paper</a> · <a href="examples/internagent-1.5/draw.py">Code</a> · <a href="examples/internagent-1.5/figure.svg">SVG</a> · <a href="examples/internagent-1.5/figure.pdf">PDF</a></sub></td></tr>
</table>

### Benchmarks and data pipelines

<table>
<tr><th width="50%">Original</th><th width="50%">Rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="https://arxiv.org/abs/2406.07057"><img src="assets/ref/multitrust.webp" alt="MultiTrust Fig. 1, original" width="100%"></a></td>
<td align="center" valign="middle"><a href="examples/multitrust/figure.pdf"><img src="assets/multitrust.webp" alt="MultiTrust Fig. 1, rebuild" width="100%"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/multitrust/">MultiTrust · Fig. 1</a></strong> · Framework of the MultiTrust benchmark<br><sub><a href="https://arxiv.org/abs/2406.07057">Paper</a> · <a href="examples/multitrust/draw.py">Code</a> · <a href="examples/multitrust/figure.svg">SVG</a> · <a href="examples/multitrust/figure.pdf">PDF</a></sub></td></tr>
<tr>
<td align="center" valign="middle"><a href="https://arxiv.org/abs/2605.11814"><img src="assets/ref/medmemorybench.webp" alt="MedMemoryBench Fig. 3, original" width="100%"></a></td>
<td align="center" valign="middle"><a href="examples/medmemorybench/figure.pdf"><img src="assets/medmemorybench.webp" alt="MedMemoryBench Fig. 3, rebuild" width="100%"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/medmemorybench/">MedMemoryBench · Fig. 3</a></strong> · Four-stage data construction pipeline<br><sub><a href="https://arxiv.org/abs/2605.11814">Paper</a> · <a href="examples/medmemorybench/draw.py">Code</a> · <a href="examples/medmemorybench/figure.svg">SVG</a> · <a href="examples/medmemorybench/figure.pdf">PDF</a></sub></td></tr>
<tr>
<td align="center" valign="middle"><a href="https://arxiv.org/abs/2610.04589"><img src="assets/ref/stegomemory.webp" alt="StegoMemory Fig. 3, original" width="100%"></a></td>
<td align="center" valign="middle"><a href="examples/stegomemory/figure.pdf"><img src="assets/stegomemory.webp" alt="StegoMemory Fig. 3, rebuild" width="100%"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/stegomemory/">StegoMemory · Fig. 3</a></strong> · Attacks and benchmarks targeting agent memory<br><sub><a href="https://arxiv.org/abs/2610.04589">Paper</a> · <a href="examples/stegomemory/draw.py">Code</a> · <a href="examples/stegomemory/figure.svg">SVG</a> · <a href="examples/stegomemory/figure.pdf">PDF</a></sub></td></tr>
</table>

### Tables

<table>
<tr><th width="50%">Original</th><th width="50%">Rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="https://arxiv.org/abs/2412.14171"><img src="assets/ref/vsi-bench.webp" alt="VSI-Bench Table 1, original" width="100%"></a></td>
<td align="center" valign="middle"><a href="examples/vsi-bench/figure.pdf"><img src="assets/vsi-bench.webp" alt="VSI-Bench Table 1, rebuild" width="100%"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/vsi-bench/">VSI-Bench · Table 1</a></strong> · Evaluation results with radar chart<br><sub><a href="https://arxiv.org/abs/2412.14171">Paper</a> · <a href="examples/vsi-bench/draw.py">Code</a> · <a href="examples/vsi-bench/figure.svg">SVG</a> · <a href="examples/vsi-bench/figure.pdf">PDF</a></sub></td></tr>
<tr>
<td align="center" valign="middle"><a href="https://arxiv.org/abs/2502.14739"><img src="assets/ref/supergpqa.webp" alt="SuperGPQA Table 14, original" width="100%"></a></td>
<td align="center" valign="middle"><a href="examples/supergpqa/figure.pdf"><img src="assets/supergpqa.webp" alt="SuperGPQA Table 14, rebuild" width="100%"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/supergpqa/">SuperGPQA · Table 14</a></strong> · Top five models per subfield<br><sub><a href="https://arxiv.org/abs/2502.14739">Paper</a> · <a href="examples/supergpqa/draw.py">Code</a> · <a href="examples/supergpqa/figure.svg">SVG</a> · <a href="examples/supergpqa/figure.pdf">PDF</a></sub></td></tr>
</table>

### Multi-panel science figures

<table>
<tr><th width="50%">Original</th><th width="50%">Rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="https://arxiv.org/abs/2610.27279"><img src="assets/ref/scamper.webp" alt="SCAMPER Fig. 1, original" width="100%"></a></td>
<td align="center" valign="middle"><a href="examples/scamper/figure.pdf"><img src="assets/scamper.webp" alt="SCAMPER Fig. 1, rebuild" width="100%"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/scamper/">SCAMPER · Fig. 1</a></strong> · Four training stages<br><sub><a href="https://arxiv.org/abs/2610.27279">Paper</a> · <a href="examples/scamper/draw.py">Code</a> · <a href="examples/scamper/figure.svg">SVG</a> · <a href="examples/scamper/figure.pdf">PDF</a></sub></td></tr>
<tr>
<td align="center" valign="middle"><a href="https://www.nature.com/articles/s42256-026-01334-5"><img src="assets/ref/matinvent.webp" alt="MatInvent Fig. 4, original" width="100%"></a></td>
<td align="center" valign="middle"><a href="examples/matinvent/figure.pdf"><img src="assets/matinvent.webp" alt="MatInvent Fig. 4, rebuild" width="100%"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/matinvent/">MatInvent · Fig. 4</a></strong> · Magnet design: target distribution, progress, examples<br><sub><a href="https://www.nature.com/articles/s42256-026-01334-5">Paper</a> · <a href="examples/matinvent/draw.py">Code</a> · <a href="examples/matinvent/figure.svg">SVG</a> · <a href="examples/matinvent/figure.pdf">PDF</a></sub></td></tr>
<tr>
<td align="center" valign="middle"><a href="https://www.nature.com/articles/s42256-026-01328-3"><img src="assets/ref/cell-synergy.webp" alt="Cell synergy Fig. 1, original" width="100%"></a></td>
<td align="center" valign="middle"><a href="examples/cell-synergy/figure.pdf"><img src="assets/cell-synergy.webp" alt="Cell synergy Fig. 1, rebuild" width="100%"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/cell-synergy/">Cell synergy · Fig. 1</a></strong> · Fusion in CFMs: pipeline, tasks, information decomposition<br><sub><a href="https://www.nature.com/articles/s42256-026-01328-3">Paper</a> · <a href="examples/cell-synergy/draw.py">Code</a> · <a href="examples/cell-synergy/figure.svg">SVG</a> · <a href="examples/cell-synergy/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="gallery"></a>

## Figure templates

Select a preview for the full PDF. Open the title for the paper, dependencies and source notes. Browse [all example folders](examples/) for more. Some labels, icons and interfaces are adapted. Empty frames mark missing scientific images.

<p align="center">
  <a href="#systems"><strong>Systems</strong></a> &nbsp;·&nbsp; <a href="#maps"><strong>Maps</strong></a> &nbsp;·&nbsp; <a href="#interfaces"><strong>Interfaces</strong></a> &nbsp;·&nbsp; <a href="#training"><strong>Training</strong></a> &nbsp;·&nbsp; <a href="#datasets"><strong>Datasets</strong></a> &nbsp;·&nbsp; <a href="#feedback"><strong>Feedback</strong></a>
</p>

<a id="systems"></a>

### 01　Frameworks and systems

<table>
<tr>
<td width="37%" align="center"><a href="examples/browsergym/figure.pdf"><img width="100%" src="assets/browsergym.webp" alt="Nested browser experiment layers"></a></td>
<td width="32%" align="center"><a href="examples/cell-synergy/figure.pdf"><img width="100%" src="assets/cell-synergy.webp" alt="Modality fusion and information overlap"></a></td>
<td width="31%" align="center"><a href="examples/isc-framework/figure.pdf"><img width="100%" src="assets/isc-framework.webp" alt="From prompts to agent workspaces"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/browsergym/">Browser layers</a></strong><br><sub><a href="examples/browsergym/draw.py">Code</a> · <a href="examples/browsergym/figure.svg">SVG</a> · <a href="examples/browsergym/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/cell-synergy/">Modality fusion</a></strong><br><sub><a href="examples/cell-synergy/draw.py">Code</a> · <a href="examples/cell-synergy/figure.svg">SVG</a> · <a href="examples/cell-synergy/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/isc-framework/">Agent workspaces</a></strong><br><sub><a href="examples/isc-framework/draw.py">Code</a> · <a href="examples/isc-framework/figure.svg">SVG</a> · <a href="examples/isc-framework/figure.pdf">PDF</a></sub></td>
</tr>
</table>

<table>
<tr>
<td width="27%" align="center"><a href="examples/pace/figure.pdf"><img width="100%" src="assets/pace.webp" alt="A three-part model editing pipeline"></a></td>
<td width="32%" align="center"><a href="examples/agentflow/figure.pdf"><img width="100%" src="assets/agentflow.webp" alt="A multi-turn system and one expanded turn"></a></td>
<td width="41%" align="center"><a href="examples/cua-lite/figure.pdf"><img width="100%" src="assets/cua-lite.webp" alt="Rollout, render and record paths"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/pace/">Model editing</a></strong><br><sub><a href="examples/pace/draw.py">Code</a> · <a href="examples/pace/figure.svg">SVG</a> · <a href="examples/pace/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/agentflow/">Multi-turn agents</a></strong><br><sub><a href="examples/agentflow/draw.py">Code</a> · <a href="examples/agentflow/figure.svg">SVG</a> · <a href="examples/agentflow/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/cua-lite/">Interaction traces</a></strong><br><sub><a href="examples/cua-lite/draw.py">Code</a> · <a href="examples/cua-lite/figure.svg">SVG</a> · <a href="examples/cua-lite/figure.pdf">PDF</a></sub></td>
</tr>
</table>

<a id="maps"></a>

### 02　Taxonomies and maps

<table>
<tr>
<td width="35%" align="center"><a href="examples/blenderworld/figure.pdf"><img width="100%" src="assets/blenderworld.webp" alt="A radial taxonomy of design tasks"></a></td>
<td width="33%" align="center"><a href="examples/airbench/figure.pdf"><img width="100%" src="assets/airbench.webp" alt="Benchmark coverage and a nested taxonomy"></a></td>
<td width="32%" align="center"><a href="examples/epireal/figure.pdf"><img width="100%" src="assets/epireal.webp" alt="A fan of claims and a format gallery"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/blenderworld/">Radial taxonomy</a></strong><br><sub><a href="examples/blenderworld/draw.py">Code</a> · <a href="examples/blenderworld/figure.svg">SVG</a> · <a href="examples/blenderworld/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/airbench/">Coverage map</a></strong><br><sub><a href="examples/airbench/draw.py">Code</a> · <a href="examples/airbench/figure.svg">SVG</a> · <a href="examples/airbench/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/epireal/">Media library</a></strong><br><sub><a href="examples/epireal/draw.py">Code</a> · <a href="examples/epireal/figure.svg">SVG</a> · <a href="examples/epireal/figure.pdf">PDF</a></sub></td>
</tr>
</table>

<table>
<tr>
<td width="34%" align="center"><a href="examples/browsesafe/figure.pdf"><img width="100%" src="assets/browsesafe.webp" alt="One domain wheel and four page views"></a></td>
<td width="30%" align="center"><a href="examples/site-atlas/figure.pdf"><img width="100%" src="assets/site-atlas.webp" alt="A semicircle with six site callouts"></a></td>
<td width="36%" align="center"><a href="examples/dtap/figure.pdf"><img width="100%" src="assets/dtap.webp" alt="An environment wheel between two toolbars"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/browsesafe/">Site categories</a></strong><br><sub><a href="examples/browsesafe/draw.py">Code</a> · <a href="examples/browsesafe/figure.svg">SVG</a> · <a href="examples/browsesafe/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/site-atlas/">Website atlas</a></strong><br><sub><a href="examples/site-atlas/draw.py">Code</a> · <a href="examples/site-atlas/figure.svg">SVG</a> · <a href="examples/site-atlas/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/dtap/">Environment wheel</a></strong><br><sub><a href="examples/dtap/draw.py">Code</a> · <a href="examples/dtap/figure.svg">SVG</a> · <a href="examples/dtap/figure.pdf">PDF</a></sub></td>
</tr>
</table>

<a id="interfaces"></a>

### 03　Interfaces and agent traces

<table>
<tr>
<td width="31%" align="center"><a href="examples/osworld/figure.pdf"><img width="100%" src="assets/osworld.webp" alt="Two desktop traces and a virtual machine"></a></td>
<td width="35%" align="center"><a href="examples/gui-agents/figure.pdf"><img width="100%" src="assets/gui-agents.webp" alt="Cross-application document workflow"></a></td>
<td width="34%" align="center"><a href="examples/isc-agents/figure.pdf"><img width="100%" src="assets/isc-agents.webp" alt="Chat responses versus autonomous edits"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/osworld/">Desktop traces</a></strong><br><sub><a href="examples/osworld/draw.mjs">JS</a> · <a href="examples/osworld/figure.svg">SVG</a> · <a href="examples/osworld/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/gui-agents/">Document workflow</a></strong><br><sub><a href="examples/gui-agents/draw.py">Code</a> · <a href="examples/gui-agents/figure.svg">SVG</a> · <a href="examples/gui-agents/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/isc-agents/">Chat and file edits</a></strong><br><sub><a href="examples/isc-agents/draw.py">Code</a> · <a href="examples/isc-agents/figure.svg">SVG</a> · <a href="examples/isc-agents/figure.pdf">PDF</a></sub></td>
</tr>
</table>

<table>
<tr>
<td width="33%" align="center"><a href="examples/agentoccam/figure.pdf"><img width="100%" src="assets/agentoccam.webp" alt="Aligning actions and observations"></a></td>
<td width="25%" align="center"><a href="examples/reflexion/figure.pdf"><img width="100%" src="assets/reflexion.webp" alt="Reflection across three tasks"></a></td>
<td width="42%" align="center"><a href="examples/swebench/figure.pdf"><img width="100%" src="assets/swebench.webp" alt="Issue, generated patch and tests"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/agentoccam/">Action alignment</a></strong><br><sub><a href="examples/agentoccam/draw.py">Code</a> · <a href="examples/agentoccam/figure.svg">SVG</a> · <a href="examples/agentoccam/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/reflexion/">Reflection traces</a></strong><br><sub><a href="examples/reflexion/draw.py">Code</a> · <a href="examples/reflexion/figure.svg">SVG</a> · <a href="examples/reflexion/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/swebench/">Patch and tests</a></strong><br><sub><a href="examples/swebench/draw.py">Code</a> · <a href="examples/swebench/figure.svg">SVG</a> · <a href="examples/swebench/figure.pdf">PDF</a></sub></td>
</tr>
</table>

<a id="training"></a>

### 04　Training and representations

<table>
<tr>
<td width="29%" align="center"><a href="examples/pearl-tokens/figure.pdf"><img width="100%" src="assets/pearl-tokens.webp" alt="Cached prefixes and sampled tokens"></a></td>
<td width="36%" align="center"><a href="examples/pearl-overview/figure.pdf"><img width="100%" src="assets/pearl-overview.webp" alt="Behavior, intervention and evaluation"></a></td>
<td width="35%" align="center"><a href="examples/energy/figure.pdf"><img width="100%" src="assets/energy.webp" alt="One contour envelope, two distributions"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/pearl-tokens/">Token sampling</a></strong><br><sub><a href="examples/pearl-tokens/draw.py">Code</a> · <a href="examples/pearl-tokens/figure.svg">SVG</a> · <a href="examples/pearl-tokens/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/pearl-overview/">Intervention study</a></strong><br><sub><a href="examples/pearl-overview/draw.py">Code</a> · <a href="examples/pearl-overview/figure.svg">SVG</a> · <a href="examples/pearl-overview/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/energy/">Noise distributions</a></strong><br><sub><a href="examples/energy/draw.py">Code</a> · <a href="examples/energy/figure.svg">SVG</a> · <a href="examples/energy/figure.pdf">PDF</a></sub></td>
</tr>
</table>

<table>
<tr>
<td width="32%" align="center"><a href="examples/refuse/figure.pdf"><img width="100%" src="assets/refuse.webp" alt="Two feature streams and a shared threshold"></a></td>
<td width="40%" align="center"><a href="examples/flow-grpo/tikz.pdf"><img width="100%" src="assets/flow-grpo.webp" alt="Grouped rollouts with a feedback arc"></a></td>
<td width="28%" align="center"><a href="examples/deception/figure.pdf"><img width="100%" src="assets/deception.webp" alt="A pyramid with two independent axes"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/refuse/">Decision boundary</a></strong><br><sub><a href="examples/refuse/draw.py">Code</a> · <a href="examples/refuse/figure.svg">SVG</a> · <a href="examples/refuse/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/flow-grpo/">Grouped rollouts</a></strong><br><sub><a href="examples/flow-grpo/draw.tex">TikZ</a> · <a href="examples/flow-grpo/">Python</a> · <a href="examples/flow-grpo/tikz.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/deception/">Two-axis pyramid</a></strong><br><sub><a href="examples/deception/draw.py">Code</a> · <a href="examples/deception/figure.svg">SVG</a> · <a href="examples/deception/figure.pdf">PDF</a></sub></td>
</tr>
</table>

<a id="datasets"></a>

### 05　Dataset construction and review

<table>
<tr>
<td width="32%" align="center"><a href="examples/safepro-stages/figure.pdf"><img width="100%" src="assets/safepro-stages.webp" alt="Six stages read in alternating directions"></a></td>
<td width="27%" align="center"><a href="examples/litmus/figure.pdf"><img width="100%" src="assets/litmus.webp" alt="Construction, dimensions and dependencies"></a></td>
<td width="41%" align="center"><a href="examples/mmjailbench/figure.pdf"><img width="100%" src="assets/mmjailbench.webp" alt="From benchmark construction to evaluation"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/safepro-stages/">Six-stage pipeline</a></strong><br><sub><a href="examples/safepro-stages/draw.py">Code</a> · <a href="examples/safepro-stages/figure.svg">SVG</a> · <a href="examples/safepro-stages/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/litmus/">Dataset structure</a></strong><br><sub><a href="examples/litmus/draw.py">Code</a> · <a href="examples/litmus/figure.svg">SVG</a> · <a href="examples/litmus/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/mmjailbench/">Benchmark design</a></strong><br><sub><a href="examples/mmjailbench/draw.py">Code</a> · <a href="examples/mmjailbench/figure.svg">SVG</a> · <a href="examples/mmjailbench/figure.pdf">PDF</a></sub></td>
</tr>
</table>

<table>
<tr>
<td width="36%" align="center"><a href="examples/obligation/figure.pdf"><img width="100%" src="assets/obligation.webp" alt="Three parallel panels and a review lane"></a></td>
<td width="31%" align="center"><a href="examples/wildteaming/figure.pdf"><img width="100%" src="assets/wildteaming.webp" alt="Two-column mining and composition"></a></td>
<td width="33%" align="center"><a href="examples/asb/figure.pdf"><img width="100%" src="assets/asb.webp" alt="Four parallel agent configurations"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/obligation/">Human review</a></strong><br><sub><a href="examples/obligation/draw.py">Code</a> · <a href="examples/obligation/figure.svg">SVG</a> · <a href="examples/obligation/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/wildteaming/">Paired workflows</a></strong><br><sub><a href="examples/wildteaming/draw.py">Code</a> · <a href="examples/wildteaming/figure.svg">SVG</a> · <a href="examples/wildteaming/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/asb/">Agent configurations</a></strong><br><sub><a href="examples/asb/draw.py">Code</a> · <a href="examples/asb/figure.svg">SVG</a> · <a href="examples/asb/figure.pdf">PDF</a></sub></td>
</tr>
</table>

<a id="feedback"></a>

### 06　Multi-panel figures and feedback loops

<table>
<tr>
<td width="28%" align="center"><a href="examples/textgrad/figure.pdf"><img width="100%" src="assets/textgrad.webp" alt="Backpropagation with language feedback"></a></td>
<td width="31%" align="center"><a href="examples/safepro-loops/figure.pdf"><img width="100%" src="assets/safepro-loops.webp" alt="Outer clarification and inner optimization"></a></td>
<td width="41%" align="center"><a href="examples/gmai/figure.pdf"><img width="100%" src="assets/gmai.webp" alt="Anatomy callouts across two banks"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/textgrad/">Text gradients</a></strong><br><sub><a href="examples/textgrad/draw.py">Code</a> · <a href="examples/textgrad/figure.svg">SVG</a> · <a href="examples/textgrad/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/safepro-loops/">Nested feedback</a></strong><br><sub><a href="examples/safepro-loops/draw.py">Code</a> · <a href="examples/safepro-loops/figure.svg">SVG</a> · <a href="examples/safepro-loops/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/gmai/">Anatomy callouts</a></strong><br><sub><a href="examples/gmai/draw.py">Code</a> · <a href="examples/gmai/figure.svg">SVG</a> · <a href="examples/gmai/figure.pdf">PDF</a></sub></td>
</tr>
</table>

<table>
<tr>
<td width="26%" align="center"><a href="examples/saver/figure.pdf"><img width="100%" src="assets/saver.webp" alt="Five linked facets and a governance map"></a></td>
<td width="37%" align="center"><a href="examples/webthinker/figure.pdf"><img width="100%" src="assets/webthinker.webp" alt="Nested reasoning, search and writing"></a></td>
<td width="37%" align="center"><a href="examples/trustvau/figure.pdf"><img width="100%" src="assets/trustvau.webp" alt="From event descriptions to matching"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/saver/">Governance map</a></strong><br><sub><a href="examples/saver/draw.py">Code</a> · <a href="examples/saver/figure.svg">SVG</a> · <a href="examples/saver/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/webthinker/">Search and writing</a></strong><br><sub><a href="examples/webthinker/draw.py">Code</a> · <a href="examples/webthinker/figure.svg">SVG</a> · <a href="examples/webthinker/figure.pdf">PDF</a></sub></td>
<td align="center"><strong><a href="examples/trustvau/">Event matching</a></strong><br><sub><a href="examples/trustvau/draw.py">Code</a> · <a href="examples/trustvau/figure.svg">SVG</a> · <a href="examples/trustvau/figure.pdf">PDF</a></sub></td>
</tr>
</table>

<a id="cite"></a>

---

Each example credits its source in the folder. Cite the original paper when you build on its work.

<p align="center">
  <a href="docs/reproduction.md"><strong>Verification&nbsp;notes</strong></a> &nbsp;·&nbsp; <a href="icons/NOTICE.md"><strong>Icon&nbsp;credits</strong></a> &nbsp;·&nbsp; <a href="https://github.com/wuyoscar/GPT-Image2-Skill"><strong>GPT&nbsp;Image&nbsp;Skill</strong></a> &nbsp;·&nbsp; <a href="#top"><strong>Back&nbsp;to&nbsp;top</strong></a>
</p>
