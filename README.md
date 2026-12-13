# code2fig

**36 paper figures, one script each.** Pick a layout, edit the Python and run it once for an editable SVG, a vector PDF and a 300 dpi PNG.

[中文](README.zh.md) · [Run one figure](#run) · [Agent skill](#skill) · [Cite](#cite)

[![A selection of twelve figures drawn by the scripts, from framework overviews to nested taxonomies](assets/overview.png)](#gallery)

[ISC source](examples/isc-framework/draw.py) · [BlenderWorld source](examples/blenderworld/draw.py) · [PEARL source](examples/pearl-tokens/draw.py) · [OSWorld source](examples/osworld/draw.py)

<a id="run"></a>

## Run one figure

Download any `draw.py` and run this command in its folder with [uv](https://docs.astral.sh/uv/) and Python 3.11 or later.

```sh
uv run draw.py
```

Each run writes or replaces `figure.svg`, `figure.pdf` and `figure.png` next to the script. uv reads the dependencies from the script. 33 examples use Matplotlib. The two ISC drawings and PACE use PyMuPDF with a local Chrome, Chromium or Edge browser. No API key is required.

<a id="gallery"></a>

## Figure gallery

Click a preview to open its folder. Each drawing studies the structure of a source figure. Some text, interfaces, icons and data are simplified for reuse. Each folder identifies the source and the changes. Consult the paper for scientific claims.

### Frameworks and system overviews

<table>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/isc-framework/"><img src="assets/isc-framework.webp" alt="From prompts to agent workspaces" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/browsergym/"><img src="assets/browsergym.webp" alt="Nested browser experiment layers" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/cell-synergy/"><img src="assets/cell-synergy.webp" alt="Modality fusion and information overlap" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong>01 · ISC · Fig. 2</strong><br><a href="examples/isc-framework/draw.py">Python</a> · <a href="examples/isc-framework/figure.svg">SVG</a> · <a href="examples/isc-framework/figure.pdf">PDF</a></td>
<td align="center"><strong>02 · BrowserGym</strong><br><a href="examples/browsergym/draw.py">Python</a> · <a href="examples/browsergym/figure.svg">SVG</a> · <a href="examples/browsergym/figure.pdf">PDF</a></td>
<td align="center"><strong>03 · Cell synergy</strong><br><a href="examples/cell-synergy/draw.py">Python</a> · <a href="examples/cell-synergy/figure.svg">SVG</a> · <a href="examples/cell-synergy/figure.pdf">PDF</a></td>
</tr>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/pace/"><img src="assets/pace.webp" alt="A three-part model editing pipeline" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/agentflow/"><img src="assets/agentflow.webp" alt="A multi-turn system and one expanded turn" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/cua-lite/"><img src="assets/cua-lite.webp" alt="Rollout, render and record paths" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong>04 · PACE</strong><br><a href="examples/pace/draw.py">Python</a> · <a href="examples/pace/figure.svg">SVG</a> · <a href="examples/pace/figure.pdf">PDF</a></td>
<td align="center"><strong>05 · AgentFlow · Fig. 2</strong><br><a href="examples/agentflow/draw.py">Python</a> · <a href="examples/agentflow/figure.svg">SVG</a> · <a href="examples/agentflow/figure.pdf">PDF</a></td>
<td align="center"><strong>06 · CUA-Lite</strong><br><a href="examples/cua-lite/draw.py">Python</a> · <a href="examples/cua-lite/figure.svg">SVG</a> · <a href="examples/cua-lite/figure.pdf">PDF</a></td>
</tr>
</table>

### Radial taxonomies and illustrated posters

<table>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/blenderworld/"><img src="assets/blenderworld.webp" alt="A radial taxonomy of design tasks" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/airbench/"><img src="assets/airbench.webp" alt="Benchmark coverage and a nested taxonomy" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/epireal/"><img src="assets/epireal.webp" alt="A fan of claims and a format gallery" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong>07 · BlenderWorld</strong><br><a href="examples/blenderworld/draw.py">Python</a> · <a href="examples/blenderworld/figure.svg">SVG</a> · <a href="examples/blenderworld/figure.pdf">PDF</a></td>
<td align="center"><strong>08 · AIR-Bench</strong><br><a href="examples/airbench/draw.py">Python</a> · <a href="examples/airbench/figure.svg">SVG</a> · <a href="examples/airbench/figure.pdf">PDF</a></td>
<td align="center"><strong>09 · EpiRealBench</strong><br><a href="examples/epireal/draw.py">Python</a> · <a href="examples/epireal/figure.svg">SVG</a> · <a href="examples/epireal/figure.pdf">PDF</a></td>
</tr>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/browsesafe/"><img src="assets/browsesafe.webp" alt="One domain wheel and four page views" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/site-atlas/"><img src="assets/site-atlas.webp" alt="A semicircle with six site callouts" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/dtap/"><img src="assets/dtap.webp" alt="An environment wheel between two toolbars" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong>10 · BrowseSafe++</strong><br><a href="examples/browsesafe/draw.py">Python</a> · <a href="examples/browsesafe/figure.svg">SVG</a> · <a href="examples/browsesafe/figure.pdf">PDF</a></td>
<td align="center"><strong>11 · Website atlas</strong><br><a href="examples/site-atlas/draw.py">Python</a> · <a href="examples/site-atlas/figure.svg">SVG</a> · <a href="examples/site-atlas/figure.pdf">PDF</a></td>
<td align="center"><strong>12 · DTAP</strong><br><a href="examples/dtap/draw.py">Python</a> · <a href="examples/dtap/figure.svg">SVG</a> · <a href="examples/dtap/figure.pdf">PDF</a></td>
</tr>
</table>

### Desktop interactions and application flows

<table>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/isc-agents/"><img src="assets/isc-agents.webp" alt="Chat responses versus autonomous edits" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/osworld/"><img src="assets/osworld.webp" alt="Two desktop traces and a virtual machine" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/gui-agents/"><img src="assets/gui-agents.webp" alt="Cross-application document workflow" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong>13 · ISC · Fig. 1</strong><br><a href="examples/isc-agents/draw.py">Python</a> · <a href="examples/isc-agents/figure.svg">SVG</a> · <a href="examples/isc-agents/figure.pdf">PDF</a></td>
<td align="center"><strong>14 · OSWorld</strong><br><a href="examples/osworld/draw.py">Python</a> · <a href="examples/osworld/figure.svg">SVG</a> · <a href="examples/osworld/figure.pdf">PDF</a></td>
<td align="center"><strong>15 · GUI agent survey</strong><br><a href="examples/gui-agents/draw.py">Python</a> · <a href="examples/gui-agents/figure.svg">SVG</a> · <a href="examples/gui-agents/figure.pdf">PDF</a></td>
</tr>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/agentoccam/"><img src="assets/agentoccam.webp" alt="Aligning actions and observations" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/swebench/"><img src="assets/swebench.webp" alt="Issue, generated patch and tests" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/reflexion/"><img src="assets/reflexion.webp" alt="Reflection across three tasks" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong>16 · AgentOccam</strong><br><a href="examples/agentoccam/draw.py">Python</a> · <a href="examples/agentoccam/figure.svg">SVG</a> · <a href="examples/agentoccam/figure.pdf">PDF</a></td>
<td align="center"><strong>17 · SWE-bench</strong><br><a href="examples/swebench/draw.py">Python</a> · <a href="examples/swebench/figure.svg">SVG</a> · <a href="examples/swebench/figure.pdf">PDF</a></td>
<td align="center"><strong>18 · Reflexion</strong><br><a href="examples/reflexion/draw.py">Python</a> · <a href="examples/reflexion/figure.svg">SVG</a> · <a href="examples/reflexion/figure.pdf">PDF</a></td>
</tr>
</table>

### Training, tokens and representations

<table>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/pearl-tokens/"><img src="assets/pearl-tokens.webp" alt="Cached prefixes and sampled tokens" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/pearl-overview/"><img src="assets/pearl-overview.webp" alt="Behavior, intervention and evaluation" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/energy/"><img src="assets/energy.webp" alt="One contour envelope, two distributions" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong>19 · PEARL · Fig. 2</strong><br><a href="examples/pearl-tokens/draw.py">Python</a> · <a href="examples/pearl-tokens/figure.svg">SVG</a> · <a href="examples/pearl-tokens/figure.pdf">PDF</a></td>
<td align="center"><strong>20 · PEARL · Fig. 1</strong><br><a href="examples/pearl-overview/draw.py">Python</a> · <a href="examples/pearl-overview/figure.svg">SVG</a> · <a href="examples/pearl-overview/figure.pdf">PDF</a></td>
<td align="center"><strong>21 · Shaping Useful Noise</strong><br><a href="examples/energy/draw.py">Python</a> · <a href="examples/energy/figure.svg">SVG</a> · <a href="examples/energy/figure.pdf">PDF</a></td>
</tr>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/refuse/"><img src="assets/refuse.webp" alt="Two feature streams and a shared threshold" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/flow-grpo/"><img src="assets/flow-grpo.webp" alt="Grouped rollouts with a feedback arc" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/deception/"><img src="assets/deception.webp" alt="A pyramid with two independent axes" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong>22 · ReFuse</strong><br><a href="examples/refuse/draw.py">Python</a> · <a href="examples/refuse/figure.svg">SVG</a> · <a href="examples/refuse/figure.pdf">PDF</a></td>
<td align="center"><strong>23 · Flow-GRPO</strong><br><a href="examples/flow-grpo/draw.py">Python</a> · <a href="examples/flow-grpo/figure.svg">SVG</a> · <a href="examples/flow-grpo/figure.pdf">PDF</a></td>
<td align="center"><strong>24 · DeceptionBench</strong><br><a href="examples/deception/draw.py">Python</a> · <a href="examples/deception/figure.svg">SVG</a> · <a href="examples/deception/figure.pdf">PDF</a></td>
</tr>
</table>

### Dataset construction and review

<table>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/safepro-stages/"><img src="assets/safepro-stages.webp" alt="Six stages read in alternating directions" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/litmus/"><img src="assets/litmus.webp" alt="Construction, dimensions and dependencies" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/mmjailbench/"><img src="assets/mmjailbench.webp" alt="From benchmark construction to evaluation" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong>25 · SAFE-PRO · Fig. 2</strong><br><a href="examples/safepro-stages/draw.py">Python</a> · <a href="examples/safepro-stages/figure.svg">SVG</a> · <a href="examples/safepro-stages/figure.pdf">PDF</a></td>
<td align="center"><strong>26 · LITMUS</strong><br><a href="examples/litmus/draw.py">Python</a> · <a href="examples/litmus/figure.svg">SVG</a> · <a href="examples/litmus/figure.pdf">PDF</a></td>
<td align="center"><strong>27 · MMJailBench</strong><br><a href="examples/mmjailbench/draw.py">Python</a> · <a href="examples/mmjailbench/figure.svg">SVG</a> · <a href="examples/mmjailbench/figure.pdf">PDF</a></td>
</tr>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/obligation/"><img src="assets/obligation.webp" alt="Three parallel panels and a review lane" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/wildteaming/"><img src="assets/wildteaming.webp" alt="Two-column mining and composition" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/asb/"><img src="assets/asb.webp" alt="Four parallel agent configurations" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong>28 · ObligationBench</strong><br><a href="examples/obligation/draw.py">Python</a> · <a href="examples/obligation/figure.svg">SVG</a> · <a href="examples/obligation/figure.pdf">PDF</a></td>
<td align="center"><strong>29 · WildTeaming</strong><br><a href="examples/wildteaming/draw.py">Python</a> · <a href="examples/wildteaming/figure.svg">SVG</a> · <a href="examples/wildteaming/figure.pdf">PDF</a></td>
<td align="center"><strong>30 · ASB</strong><br><a href="examples/asb/draw.py">Python</a> · <a href="examples/asb/figure.svg">SVG</a> · <a href="examples/asb/figure.pdf">PDF</a></td>
</tr>
</table>

### Multi-panel diagrams and feedback loops

<table>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/textgrad/"><img src="assets/textgrad.webp" alt="Backpropagation with language feedback" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/safepro-loops/"><img src="assets/safepro-loops.webp" alt="Outer clarification and inner optimization" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/gmai/"><img src="assets/gmai.webp" alt="Anatomy callouts across two banks" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong>31 · TextGrad</strong><br><a href="examples/textgrad/draw.py">Python</a> · <a href="examples/textgrad/figure.svg">SVG</a> · <a href="examples/textgrad/figure.pdf">PDF</a></td>
<td align="center"><strong>32 · SAFE-PRO · Fig. 4</strong><br><a href="examples/safepro-loops/draw.py">Python</a> · <a href="examples/safepro-loops/figure.svg">SVG</a> · <a href="examples/safepro-loops/figure.pdf">PDF</a></td>
<td align="center"><strong>33 · GMAI-MMBench</strong><br><a href="examples/gmai/draw.py">Python</a> · <a href="examples/gmai/figure.svg">SVG</a> · <a href="examples/gmai/figure.pdf">PDF</a></td>
</tr>
<tr>
<td width="33%" align="center" valign="middle"><a href="examples/saver/"><img src="assets/saver.webp" alt="Five linked facets and a governance map" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/webthinker/"><img src="assets/webthinker.webp" alt="Nested reasoning, search and writing" width="100%"></a></td>
<td width="33%" align="center" valign="middle"><a href="examples/trustvau/"><img src="assets/trustvau.webp" alt="From event descriptions to matching" width="100%"></a></td>
</tr>
<tr>
<td align="center"><strong>34 · SAVER</strong><br><a href="examples/saver/draw.py">Python</a> · <a href="examples/saver/figure.svg">SVG</a> · <a href="examples/saver/figure.pdf">PDF</a></td>
<td align="center"><strong>35 · WebThinker</strong><br><a href="examples/webthinker/draw.py">Python</a> · <a href="examples/webthinker/figure.svg">SVG</a> · <a href="examples/webthinker/figure.pdf">PDF</a></td>
<td align="center"><strong>36 · TrustVAU</strong><br><a href="examples/trustvau/draw.py">Python</a> · <a href="examples/trustvau/figure.svg">SVG</a> · <a href="examples/trustvau/figure.pdf">PDF</a></td>
</tr>
</table>

<a id="skill"></a>

## Use with a coding agent

The gallery works on its own. To adapt a drawing with Codex or Claude Code, add the optional [code2fig skill](skills/code2fig/SKILL.md).

```sh
npx skills add wuyoscar/code2fig --skill code2fig
```

> Use $code2fig and ISC Figure 2 to draw my three-stage system. Keep the comparison above the workspace. Use the modules and labels in my attached notes. Export at seven inches and compare the rendered figure with the reference.

The [example index](skills/code2fig/references/examples.md) helps choose a structure. The [review checklist](skills/code2fig/references/detail.md) covers color, shadows, typography, connectors and print size. For prompt-based image generation, see [GPT Image Skill](https://github.com/wuyoscar/GPT-Image2-Skill).

<a id="cite"></a>

## Attribution

Each folder credits the paper or describes the supplied reference. Our [ISC Figure 1](examples/isc-agents/) and [Figure 2](examples/isc-framework/) examples draw on the following work. If your research builds on ISC, please cite the paper.

Yutao Wu et al. [*Internal Safety Collapse in LLMs and Coding Agents*](https://arxiv.org/abs/2603.23509v2), 2026. [BibTeX](references/isc.bib) · [ISC-Bench](https://github.com/wuyoscar/ISC-Bench)
