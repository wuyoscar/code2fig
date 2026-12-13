# code2fig

**Reproduce a paper figure or draw a new one from an idea.** Two agent skills and 36 standalone Python examples. Click any preview for the PDF.

[中文](README.zh.md) · [Install](#install) · [Gallery](#gallery) · [Verification notes](docs/reproduction.md) · [Cite](#cite)

[![Twelve research diagrams rendered by their own scripts](assets/overview.webp)](assets/overview.pdf)

[ISC source](examples/isc-framework/draw.py) · [LITMUS source](examples/litmus/draw.py) · [BlenderWorld source](examples/blenderworld/draw.py) · [PEARL source](examples/pearl-tokens/draw.py)

<a id="install"></a>

## Install both skills

```sh
npx skills add wuyoscar/code2fig --skill code2fig-reproduce code2fig-create
```

| Start with | Ask your agent |
|---|---|
| A PDF and figure number | [`$code2fig-reproduce`](skills/code2fig-reproduce/SKILL.md) Rebuild Figure 2 from my paper. Keep the fonts and arrow paths. Give me code, a comparison PDF and editable PowerPoint. |
| A new research idea | [`$code2fig-create`](skills/code2fig-create/SKILL.md) Draw my three-stage method. Place a comparison above the workspace and fit the figure to a seven-inch page. |

**Reproduce** decodes native PDF commands into an editable scene. The generated script repaints it using the original fonts and embedded images. A report compares text and two rendering scales. Screenshots require manual reconstruction. In PowerPoint, photos remain pictures and font or mask substitutions need separate review.

**Create** adapts a layout from the 36 bundled scripts to your content, then renders SVG and PDF. You can also use any example on its own.

## Run directly

Download a single `draw.py` and run `uv run draw.py` with [uv](https://docs.astral.sh/uv/). 31 examples use Matplotlib. Five use PyMuPDF with a local Chromium browser. No model credentials are required. For a paper with native vector figures, run these commands from a checkout.

```sh
uv run skills/code2fig-reproduce/scripts/layers.py paper.pdf --figure 2 --out work/fig2
uv run skills/code2fig-reproduce/scripts/powerpoint.py work/fig2/figure.pdf --render
```

The second command is optional. Automated slide printing requires LibreOffice. See [workflow and limitations](skills/code2fig-reproduce/references/workflow.md).

[Workflow diagram](docs/workflow/figure.pdf) · [Drawing code](docs/workflow/draw.py)

<a id="gallery"></a>

## 36 creation templates

The gallery shows independently coded layout studies. Some labels, icons and interfaces are adapted. Missing scientific images have reserved frames. For a source-faithful reconstruction, supply the paper PDF to the reproduction skill. Click a title for dependencies, source credit and notes.

### Frameworks and system overviews

<table>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/isc-framework/figure.pdf"><img src="assets/isc-framework.webp" alt="From prompts to agent workspaces" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/browsergym/figure.pdf"><img src="assets/browsergym.webp" alt="Nested browser experiment layers" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/cell-synergy/figure.pdf"><img src="assets/cell-synergy.webp" alt="Modality fusion and information overlap" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/isc-framework/">01 · ISC · Fig. 2</a></strong><br><a href="examples/isc-framework/draw.py">Python</a> · <a href="examples/isc-framework/figure.svg">SVG</a> · <a href="examples/isc-framework/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/browsergym/">02 · BrowserGym</a></strong><br><a href="examples/browsergym/draw.py">Python</a> · <a href="examples/browsergym/figure.svg">SVG</a> · <a href="examples/browsergym/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/cell-synergy/">03 · Cell synergy</a></strong><br><a href="examples/cell-synergy/draw.py">Python</a> · <a href="examples/cell-synergy/figure.svg">SVG</a> · <a href="examples/cell-synergy/figure.pdf">PDF</a></td>
</tr>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/pace/figure.pdf"><img src="assets/pace.webp" alt="A three-part model editing pipeline" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/agentflow/figure.pdf"><img src="assets/agentflow.webp" alt="A multi-turn system and one expanded turn" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/cua-lite/figure.pdf"><img src="assets/cua-lite.webp" alt="Rollout, render and record paths" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/pace/">04 · PACE</a></strong><br><a href="examples/pace/draw.py">Python</a> · <a href="examples/pace/figure.svg">SVG</a> · <a href="examples/pace/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/agentflow/">05 · AgentFlow · Fig. 2</a></strong><br><a href="examples/agentflow/draw.py">Python</a> · <a href="examples/agentflow/figure.svg">SVG</a> · <a href="examples/agentflow/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/cua-lite/">06 · CUA-Lite</a></strong><br><a href="examples/cua-lite/draw.py">Python</a> · <a href="examples/cua-lite/figure.svg">SVG</a> · <a href="examples/cua-lite/figure.pdf">PDF</a></td>
</tr>
</table>

### Radial taxonomies and illustrated posters

<table>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/blenderworld/figure.pdf"><img src="assets/blenderworld.webp" alt="A radial taxonomy of design tasks" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/airbench/figure.pdf"><img src="assets/airbench.webp" alt="Benchmark coverage and a nested taxonomy" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/epireal/figure.pdf"><img src="assets/epireal.webp" alt="A fan of claims and a format gallery" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/blenderworld/">07 · BlenderWorld</a></strong><br><a href="examples/blenderworld/draw.py">Python</a> · <a href="examples/blenderworld/figure.svg">SVG</a> · <a href="examples/blenderworld/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/airbench/">08 · AIR-Bench</a></strong><br><a href="examples/airbench/draw.py">Python</a> · <a href="examples/airbench/figure.svg">SVG</a> · <a href="examples/airbench/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/epireal/">09 · EpiRealBench</a></strong><br><a href="examples/epireal/draw.py">Python</a> · <a href="examples/epireal/figure.svg">SVG</a> · <a href="examples/epireal/figure.pdf">PDF</a></td>
</tr>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/browsesafe/figure.pdf"><img src="assets/browsesafe.webp" alt="One domain wheel and four page views" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/site-atlas/figure.pdf"><img src="assets/site-atlas.webp" alt="A semicircle with six site callouts" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/dtap/figure.pdf"><img src="assets/dtap.webp" alt="An environment wheel between two toolbars" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/browsesafe/">10 · BrowseSafe++</a></strong><br><a href="examples/browsesafe/draw.py">Python</a> · <a href="examples/browsesafe/figure.svg">SVG</a> · <a href="examples/browsesafe/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/site-atlas/">11 · Website atlas</a></strong><br><a href="examples/site-atlas/draw.py">Python</a> · <a href="examples/site-atlas/figure.svg">SVG</a> · <a href="examples/site-atlas/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/dtap/">12 · DTAP</a></strong><br><a href="examples/dtap/draw.py">Python</a> · <a href="examples/dtap/figure.svg">SVG</a> · <a href="examples/dtap/figure.pdf">PDF</a></td>
</tr>
</table>

### Desktop interactions and application flows

<table>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/isc-agents/figure.pdf"><img src="assets/isc-agents.webp" alt="Chat responses versus autonomous edits" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/osworld/figure.pdf"><img src="assets/osworld.webp" alt="Two desktop traces and a virtual machine" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/gui-agents/figure.pdf"><img src="assets/gui-agents.webp" alt="Cross-application document workflow" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/isc-agents/">13 · ISC · Fig. 1</a></strong><br><a href="examples/isc-agents/draw.py">Python</a> · <a href="examples/isc-agents/figure.svg">SVG</a> · <a href="examples/isc-agents/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/osworld/">14 · OSWorld</a></strong><br><a href="examples/osworld/draw.py">Python</a> · <a href="examples/osworld/figure.svg">SVG</a> · <a href="examples/osworld/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/gui-agents/">15 · GUI agent survey</a></strong><br><a href="examples/gui-agents/draw.py">Python</a> · <a href="examples/gui-agents/figure.svg">SVG</a> · <a href="examples/gui-agents/figure.pdf">PDF</a></td>
</tr>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/agentoccam/figure.pdf"><img src="assets/agentoccam.webp" alt="Aligning actions and observations" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/swebench/figure.pdf"><img src="assets/swebench.webp" alt="Issue, generated patch and tests" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/reflexion/figure.pdf"><img src="assets/reflexion.webp" alt="Reflection across three tasks" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/agentoccam/">16 · AgentOccam</a></strong><br><a href="examples/agentoccam/draw.py">Python</a> · <a href="examples/agentoccam/figure.svg">SVG</a> · <a href="examples/agentoccam/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/swebench/">17 · SWE-bench</a></strong><br><a href="examples/swebench/draw.py">Python</a> · <a href="examples/swebench/figure.svg">SVG</a> · <a href="examples/swebench/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/reflexion/">18 · Reflexion</a></strong><br><a href="examples/reflexion/draw.py">Python</a> · <a href="examples/reflexion/figure.svg">SVG</a> · <a href="examples/reflexion/figure.pdf">PDF</a></td>
</tr>
</table>

### Training, tokens and representations

<table>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/pearl-tokens/figure.pdf"><img src="assets/pearl-tokens.webp" alt="Cached prefixes and sampled tokens" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/pearl-overview/figure.pdf"><img src="assets/pearl-overview.webp" alt="Behavior, intervention and evaluation" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/energy/figure.pdf"><img src="assets/energy.webp" alt="One contour envelope, two distributions" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/pearl-tokens/">19 · PEARL · Fig. 2</a></strong><br><a href="examples/pearl-tokens/draw.py">Python</a> · <a href="examples/pearl-tokens/figure.svg">SVG</a> · <a href="examples/pearl-tokens/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/pearl-overview/">20 · PEARL · Fig. 1</a></strong><br><a href="examples/pearl-overview/draw.py">Python</a> · <a href="examples/pearl-overview/figure.svg">SVG</a> · <a href="examples/pearl-overview/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/energy/">21 · Shaping Useful Noise</a></strong><br><a href="examples/energy/draw.py">Python</a> · <a href="examples/energy/figure.svg">SVG</a> · <a href="examples/energy/figure.pdf">PDF</a></td>
</tr>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/refuse/figure.pdf"><img src="assets/refuse.webp" alt="Two feature streams and a shared threshold" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/flow-grpo/figure.pdf"><img src="assets/flow-grpo.webp" alt="Grouped rollouts with a feedback arc" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/deception/figure.pdf"><img src="assets/deception.webp" alt="A pyramid with two independent axes" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/refuse/">22 · ReFuse</a></strong><br><a href="examples/refuse/draw.py">Python</a> · <a href="examples/refuse/figure.svg">SVG</a> · <a href="examples/refuse/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/flow-grpo/">23 · Flow-GRPO</a></strong><br><a href="examples/flow-grpo/draw.py">Python</a> · <a href="examples/flow-grpo/figure.svg">SVG</a> · <a href="examples/flow-grpo/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/deception/">24 · DeceptionBench</a></strong><br><a href="examples/deception/draw.py">Python</a> · <a href="examples/deception/figure.svg">SVG</a> · <a href="examples/deception/figure.pdf">PDF</a></td>
</tr>
</table>

### Dataset construction and review

<table>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/safepro-stages/figure.pdf"><img src="assets/safepro-stages.webp" alt="Six stages read in alternating directions" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/litmus/figure.pdf"><img src="assets/litmus.webp" alt="Construction, dimensions and dependencies" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/mmjailbench/figure.pdf"><img src="assets/mmjailbench.webp" alt="From benchmark construction to evaluation" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/safepro-stages/">25 · SAFE-PRO · Fig. 2</a></strong><br><a href="examples/safepro-stages/draw.py">Python</a> · <a href="examples/safepro-stages/figure.svg">SVG</a> · <a href="examples/safepro-stages/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/litmus/">26 · LITMUS</a></strong><br><a href="examples/litmus/draw.py">Python</a> · <a href="examples/litmus/figure.svg">SVG</a> · <a href="examples/litmus/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/mmjailbench/">27 · MMJailBench</a></strong><br><a href="examples/mmjailbench/draw.py">Python</a> · <a href="examples/mmjailbench/figure.svg">SVG</a> · <a href="examples/mmjailbench/figure.pdf">PDF</a></td>
</tr>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/obligation/figure.pdf"><img src="assets/obligation.webp" alt="Three parallel panels and a review lane" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/wildteaming/figure.pdf"><img src="assets/wildteaming.webp" alt="Two-column mining and composition" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/asb/figure.pdf"><img src="assets/asb.webp" alt="Four parallel agent configurations" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/obligation/">28 · ObligationBench</a></strong><br><a href="examples/obligation/draw.py">Python</a> · <a href="examples/obligation/figure.svg">SVG</a> · <a href="examples/obligation/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/wildteaming/">29 · WildTeaming</a></strong><br><a href="examples/wildteaming/draw.py">Python</a> · <a href="examples/wildteaming/figure.svg">SVG</a> · <a href="examples/wildteaming/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/asb/">30 · ASB</a></strong><br><a href="examples/asb/draw.py">Python</a> · <a href="examples/asb/figure.svg">SVG</a> · <a href="examples/asb/figure.pdf">PDF</a></td>
</tr>
</table>

### Multi-panel diagrams and feedback loops

<table>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/textgrad/figure.pdf"><img src="assets/textgrad.webp" alt="Backpropagation with language feedback" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/safepro-loops/figure.pdf"><img src="assets/safepro-loops.webp" alt="Outer clarification and inner optimization" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/gmai/figure.pdf"><img src="assets/gmai.webp" alt="Anatomy callouts across two banks" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/textgrad/">31 · TextGrad</a></strong><br><a href="examples/textgrad/draw.py">Python</a> · <a href="examples/textgrad/figure.svg">SVG</a> · <a href="examples/textgrad/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/safepro-loops/">32 · SAFE-PRO · Fig. 4</a></strong><br><a href="examples/safepro-loops/draw.py">Python</a> · <a href="examples/safepro-loops/figure.svg">SVG</a> · <a href="examples/safepro-loops/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/gmai/">33 · GMAI-MMBench</a></strong><br><a href="examples/gmai/draw.py">Python</a> · <a href="examples/gmai/figure.svg">SVG</a> · <a href="examples/gmai/figure.pdf">PDF</a></td>
</tr>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/saver/figure.pdf"><img src="assets/saver.webp" alt="Five linked facets and a governance map" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/webthinker/figure.pdf"><img src="assets/webthinker.webp" alt="Nested reasoning, search and writing" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/trustvau/figure.pdf"><img src="assets/trustvau.webp" alt="From event descriptions to matching" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong><a href="examples/saver/">34 · SAVER</a></strong><br><a href="examples/saver/draw.py">Python</a> · <a href="examples/saver/figure.svg">SVG</a> · <a href="examples/saver/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/webthinker/">35 · WebThinker</a></strong><br><a href="examples/webthinker/draw.py">Python</a> · <a href="examples/webthinker/figure.svg">SVG</a> · <a href="examples/webthinker/figure.pdf">PDF</a></td>
<td align="center"><strong><a href="examples/trustvau/">36 · TrustVAU</a></strong><br><a href="examples/trustvau/draw.py">Python</a> · <a href="examples/trustvau/figure.svg">SVG</a> · <a href="examples/trustvau/figure.pdf">PDF</a></td>
</tr>
</table>

<a id="cite"></a>

## Attribution

Each folder credits the paper or describes the supplied reference. Our [ISC Figure 1](examples/isc-agents/) and [Figure 2](examples/isc-framework/) examples draw on the following work. If your research builds on ISC, please cite the paper.

Yutao Wu et al. [*Internal Safety Collapse in LLMs and Coding Agents*](https://arxiv.org/abs/2603.23509v2), 2026. [BibTeX](references/isc.bib) · [ISC-Bench](https://github.com/wuyoscar/ISC-Bench)

For prompt-based generation see [GPT Image Skill](https://github.com/wuyoscar/GPT-Image2-Skill).
