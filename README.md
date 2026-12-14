<a id="top"></a>

<p align="center"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/code2fig.svg"><img src="assets/code2fig.webp" width="100%" alt="code2fig · Editable research figures from code"></picture></p>

<p align="center">
  <a href="#install"><img src="assets/badges/codex.svg" height="30" alt="Codex"></a>
  <a href="#install"><img src="assets/badges/claude.svg" height="30" alt="Claude Code"></a>
  <a href="#run"><img src="assets/badges/svg.svg" height="30" alt="SVG + PDF"></a>
  <a href="#icons"><img src="assets/badges/icons.svg" height="30" alt="Icon library"></a>
  <a href="#run"><img src="assets/badges/edit.svg" height="30" alt="Editable PPTX"></a>
</p>

<p align="center">
  <a href="#reproductions"><strong>Reproductions</strong></a> · <a href="#gallery"><strong>Templates</strong></a> · <a href="#icons"><strong>Icons</strong></a> · <a href="#colors"><strong>Colours</strong></a> · <a href="#install"><strong>Setup</strong></a> · <a href="README.zh.md"><strong>中文</strong></a>
</p>

<p align="center">
  Rebuild a figure from a paper, or turn your own method into an editable diagram.
</p>

[![Paper originals on the left and code outputs on the right. The full comparison PDF is linked below.](assets/thumb/overview.webp)](assets/overview.webp)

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

**76 transparent vector icons for 40 brands** from [Lobe Icons](icons/NOTICE.md). The checker pattern marks transparency. Select a card for its SVG; open the list below for every SVG and the matching PDF for LaTeX. The create skill includes the full set offline.

<p align="center">
<a href="icons/svg/openai.svg"><img src="icons/cards/openai.svg" width="150" alt="OpenAI"></a>
<a href="icons/svg/claude-color.svg"><img src="icons/cards/claude.svg" width="150" alt="Claude"></a>
<a href="icons/svg/gemini-color.svg"><img src="icons/cards/gemini.svg" width="150" alt="Gemini"></a>
<a href="icons/svg/deepseek-color.svg"><img src="icons/cards/deepseek.svg" width="150" alt="DeepSeek"></a>
<a href="icons/svg/anthropic.svg"><img src="icons/cards/anthropic.svg" width="150" alt="Anthropic"></a>
<a href="icons/svg/qwen-color.svg"><img src="icons/cards/qwen.svg" width="150" alt="Qwen"></a>
<a href="icons/svg/kimi-color.svg"><img src="icons/cards/kimi.svg" width="150" alt="Kimi"></a>
<a href="icons/svg/grok.svg"><img src="icons/cards/grok.svg" width="150" alt="Grok"></a>
<a href="icons/svg/google-color.svg"><img src="icons/cards/google.svg" width="150" alt="Google"></a>
<a href="icons/svg/meta-color.svg"><img src="icons/cards/meta.svg" width="150" alt="Meta"></a>
<a href="icons/svg/mistral-color.svg"><img src="icons/cards/mistral.svg" width="150" alt="Mistral"></a>
<a href="icons/svg/xai.svg"><img src="icons/cards/xai.svg" width="150" alt="xAI"></a>
<a href="icons/svg/cohere-color.svg"><img src="icons/cards/cohere.svg" width="150" alt="Cohere"></a>
<a href="icons/svg/copilot-color.svg"><img src="icons/cards/copilot.svg" width="150" alt="Copilot"></a>
<a href="icons/svg/perplexity-color.svg"><img src="icons/cards/perplexity.svg" width="150" alt="Perplexity"></a>
<a href="icons/svg/huggingface-color.svg"><img src="icons/cards/hugging-face.svg" width="150" alt="Hugging Face"></a>
<a href="icons/svg/alibaba-color.svg"><img src="icons/cards/alibaba.svg" width="150" alt="Alibaba"></a>
<a href="icons/svg/apple.svg"><img src="icons/cards/apple.svg" width="150" alt="Apple"></a>
<a href="icons/svg/azureai-color.svg"><img src="icons/cards/azure-ai.svg" width="150" alt="Azure AI"></a>
<a href="icons/svg/baichuan-color.svg"><img src="icons/cards/baichuan.svg" width="150" alt="Baichuan"></a>
<a href="icons/svg/baidu-color.svg"><img src="icons/cards/baidu.svg" width="150" alt="Baidu"></a>
<a href="icons/svg/bedrock-color.svg"><img src="icons/cards/bedrock.svg" width="150" alt="Bedrock"></a>
<a href="icons/svg/bytedance-color.svg"><img src="icons/cards/bytedance.svg" width="150" alt="ByteDance"></a>
<a href="icons/svg/chatglm-color.svg"><img src="icons/cards/chatglm.svg" width="150" alt="ChatGLM"></a>
<a href="icons/svg/doubao-color.svg"><img src="icons/cards/doubao.svg" width="150" alt="Doubao"></a>
<a href="icons/svg/gemma-color.svg"><img src="icons/cards/gemma.svg" width="150" alt="Gemma"></a>
<a href="icons/svg/hunyuan-color.svg"><img src="icons/cards/hunyuan.svg" width="150" alt="Hunyuan"></a>
<a href="icons/svg/iflytekcloud-color.svg"><img src="icons/cards/iflytek-cloud.svg" width="150" alt="iFLYTEK Cloud"></a>
<a href="icons/svg/metaai-color.svg"><img src="icons/cards/meta-ai.svg" width="150" alt="Meta AI"></a>
<a href="icons/svg/microsoft-color.svg"><img src="icons/cards/microsoft.svg" width="150" alt="Microsoft"></a>
<a href="icons/svg/midjourney.svg"><img src="icons/cards/midjourney.svg" width="150" alt="Midjourney"></a>
<a href="icons/svg/minimax-color.svg"><img src="icons/cards/minimax.svg" width="150" alt="MiniMax"></a>
<a href="icons/svg/moonshot.svg"><img src="icons/cards/moonshot-ai.svg" width="150" alt="Moonshot AI"></a>
<a href="icons/svg/nvidia-color.svg"><img src="icons/cards/nvidia.svg" width="150" alt="NVIDIA"></a>
<a href="icons/svg/spark-color.svg"><img src="icons/cards/spark.svg" width="150" alt="Spark"></a>
<a href="icons/svg/stability-color.svg"><img src="icons/cards/stability.svg" width="150" alt="Stability"></a>
<a href="icons/svg/stepfun-color.svg"><img src="icons/cards/stepfun.svg" width="150" alt="StepFun"></a>
<a href="icons/svg/tencent-color.svg"><img src="icons/cards/tencent.svg" width="150" alt="Tencent"></a>
<a href="icons/svg/yi-color.svg"><img src="icons/cards/yi.svg" width="150" alt="Yi"></a>
<a href="icons/svg/zhipu-color.svg"><img src="icons/cards/zhipu.svg" width="150" alt="Zhipu"></a>
</p>

<details>
<summary><b>SVG and PDF for every icon</b></summary>

| Brand | Color | Mono |
|---|---|---|
| **OpenAI** | — | <a href="icons/svg/openai.svg">SVG</a> · <a href="icons/pdf/openai.pdf">PDF</a> |
| **OpenAI** wordmark | — | <a href="icons/svg/openai-text.svg">SVG</a> · <a href="icons/pdf/openai-text.pdf">PDF</a> |
| **Claude** | <a href="icons/svg/claude-color.svg">SVG</a> · <a href="icons/pdf/claude-color.pdf">PDF</a> | <a href="icons/svg/claude.svg">SVG</a> · <a href="icons/pdf/claude.pdf">PDF</a> |
| **Gemini** | <a href="icons/svg/gemini-color.svg">SVG</a> · <a href="icons/pdf/gemini-color.pdf">PDF</a> | <a href="icons/svg/gemini.svg">SVG</a> · <a href="icons/pdf/gemini.pdf">PDF</a> |
| **DeepSeek** | <a href="icons/svg/deepseek-color.svg">SVG</a> · <a href="icons/pdf/deepseek-color.pdf">PDF</a> | <a href="icons/svg/deepseek.svg">SVG</a> · <a href="icons/pdf/deepseek.pdf">PDF</a> |
| **Anthropic** | — | <a href="icons/svg/anthropic.svg">SVG</a> · <a href="icons/pdf/anthropic.pdf">PDF</a> |
| **Anthropic** wordmark | — | <a href="icons/svg/anthropic-text.svg">SVG</a> · <a href="icons/pdf/anthropic-text.pdf">PDF</a> |
| **Qwen** | <a href="icons/svg/qwen-color.svg">SVG</a> · <a href="icons/pdf/qwen-color.pdf">PDF</a> | <a href="icons/svg/qwen.svg">SVG</a> · <a href="icons/pdf/qwen.pdf">PDF</a> |
| **Kimi** | <a href="icons/svg/kimi-color.svg">SVG</a> · <a href="icons/pdf/kimi-color.pdf">PDF</a> | <a href="icons/svg/kimi.svg">SVG</a> · <a href="icons/pdf/kimi.pdf">PDF</a> |
| **Grok** | — | <a href="icons/svg/grok.svg">SVG</a> · <a href="icons/pdf/grok.pdf">PDF</a> |
| **Google** | <a href="icons/svg/google-color.svg">SVG</a> · <a href="icons/pdf/google-color.pdf">PDF</a> | <a href="icons/svg/google.svg">SVG</a> · <a href="icons/pdf/google.pdf">PDF</a> |
| **Meta** | <a href="icons/svg/meta-color.svg">SVG</a> · <a href="icons/pdf/meta-color.pdf">PDF</a> | <a href="icons/svg/meta.svg">SVG</a> · <a href="icons/pdf/meta.pdf">PDF</a> |
| **Mistral** | <a href="icons/svg/mistral-color.svg">SVG</a> · <a href="icons/pdf/mistral-color.pdf">PDF</a> | <a href="icons/svg/mistral.svg">SVG</a> · <a href="icons/pdf/mistral.pdf">PDF</a> |
| **xAI** | — | <a href="icons/svg/xai.svg">SVG</a> · <a href="icons/pdf/xai.pdf">PDF</a> |
| **xAI** wordmark | — | <a href="icons/svg/xai-text.svg">SVG</a> · <a href="icons/pdf/xai-text.pdf">PDF</a> |
| **Cohere** | <a href="icons/svg/cohere-color.svg">SVG</a> · <a href="icons/pdf/cohere-color.pdf">PDF</a> | <a href="icons/svg/cohere.svg">SVG</a> · <a href="icons/pdf/cohere.pdf">PDF</a> |
| **Copilot** | <a href="icons/svg/copilot-color.svg">SVG</a> · <a href="icons/pdf/copilot-color.pdf">PDF</a> | <a href="icons/svg/copilot.svg">SVG</a> · <a href="icons/pdf/copilot.pdf">PDF</a> |
| **Perplexity** | <a href="icons/svg/perplexity-color.svg">SVG</a> · <a href="icons/pdf/perplexity-color.pdf">PDF</a> | <a href="icons/svg/perplexity.svg">SVG</a> · <a href="icons/pdf/perplexity.pdf">PDF</a> |
| **Hugging Face** | <a href="icons/svg/huggingface-color.svg">SVG</a> · <a href="icons/pdf/huggingface-color.pdf">PDF</a> | <a href="icons/svg/huggingface.svg">SVG</a> · <a href="icons/pdf/huggingface.pdf">PDF</a> |
| **Alibaba** | <a href="icons/svg/alibaba-color.svg">SVG</a> · <a href="icons/pdf/alibaba-color.pdf">PDF</a> | <a href="icons/svg/alibaba.svg">SVG</a> · <a href="icons/pdf/alibaba.pdf">PDF</a> |
| **Apple** | — | <a href="icons/svg/apple.svg">SVG</a> · <a href="icons/pdf/apple.pdf">PDF</a> |
| **Azure AI** | <a href="icons/svg/azureai-color.svg">SVG</a> · <a href="icons/pdf/azureai-color.pdf">PDF</a> | <a href="icons/svg/azureai.svg">SVG</a> · <a href="icons/pdf/azureai.pdf">PDF</a> |
| **Baichuan** | <a href="icons/svg/baichuan-color.svg">SVG</a> · <a href="icons/pdf/baichuan-color.pdf">PDF</a> | <a href="icons/svg/baichuan.svg">SVG</a> · <a href="icons/pdf/baichuan.pdf">PDF</a> |
| **Baidu** | <a href="icons/svg/baidu-color.svg">SVG</a> · <a href="icons/pdf/baidu-color.pdf">PDF</a> | <a href="icons/svg/baidu.svg">SVG</a> · <a href="icons/pdf/baidu.pdf">PDF</a> |
| **Bedrock** | <a href="icons/svg/bedrock-color.svg">SVG</a> · <a href="icons/pdf/bedrock-color.pdf">PDF</a> | <a href="icons/svg/bedrock.svg">SVG</a> · <a href="icons/pdf/bedrock.pdf">PDF</a> |
| **ByteDance** | <a href="icons/svg/bytedance-color.svg">SVG</a> · <a href="icons/pdf/bytedance-color.pdf">PDF</a> | <a href="icons/svg/bytedance.svg">SVG</a> · <a href="icons/pdf/bytedance.pdf">PDF</a> |
| **ChatGLM** | <a href="icons/svg/chatglm-color.svg">SVG</a> · <a href="icons/pdf/chatglm-color.pdf">PDF</a> | <a href="icons/svg/chatglm.svg">SVG</a> · <a href="icons/pdf/chatglm.pdf">PDF</a> |
| **Doubao** | <a href="icons/svg/doubao-color.svg">SVG</a> · <a href="icons/pdf/doubao-color.pdf">PDF</a> | <a href="icons/svg/doubao.svg">SVG</a> · <a href="icons/pdf/doubao.pdf">PDF</a> |
| **Gemma** | <a href="icons/svg/gemma-color.svg">SVG</a> · <a href="icons/pdf/gemma-color.pdf">PDF</a> | <a href="icons/svg/gemma.svg">SVG</a> · <a href="icons/pdf/gemma.pdf">PDF</a> |
| **Hunyuan** | <a href="icons/svg/hunyuan-color.svg">SVG</a> · <a href="icons/pdf/hunyuan-color.pdf">PDF</a> | <a href="icons/svg/hunyuan.svg">SVG</a> · <a href="icons/pdf/hunyuan.pdf">PDF</a> |
| **iFLYTEK Cloud** | <a href="icons/svg/iflytekcloud-color.svg">SVG</a> · <a href="icons/pdf/iflytekcloud-color.pdf">PDF</a> | <a href="icons/svg/iflytekcloud.svg">SVG</a> · <a href="icons/pdf/iflytekcloud.pdf">PDF</a> |
| **Meta AI** | <a href="icons/svg/metaai-color.svg">SVG</a> · <a href="icons/pdf/metaai-color.pdf">PDF</a> | <a href="icons/svg/metaai.svg">SVG</a> · <a href="icons/pdf/metaai.pdf">PDF</a> |
| **Microsoft** | <a href="icons/svg/microsoft-color.svg">SVG</a> · <a href="icons/pdf/microsoft-color.pdf">PDF</a> | <a href="icons/svg/microsoft.svg">SVG</a> · <a href="icons/pdf/microsoft.pdf">PDF</a> |
| **Midjourney** | — | <a href="icons/svg/midjourney.svg">SVG</a> · <a href="icons/pdf/midjourney.pdf">PDF</a> |
| **MiniMax** | <a href="icons/svg/minimax-color.svg">SVG</a> · <a href="icons/pdf/minimax-color.pdf">PDF</a> | <a href="icons/svg/minimax.svg">SVG</a> · <a href="icons/pdf/minimax.pdf">PDF</a> |
| **Moonshot AI** | — | <a href="icons/svg/moonshot.svg">SVG</a> · <a href="icons/pdf/moonshot.pdf">PDF</a> |
| **NVIDIA** | <a href="icons/svg/nvidia-color.svg">SVG</a> · <a href="icons/pdf/nvidia-color.pdf">PDF</a> | <a href="icons/svg/nvidia.svg">SVG</a> · <a href="icons/pdf/nvidia.pdf">PDF</a> |
| **Spark** | <a href="icons/svg/spark-color.svg">SVG</a> · <a href="icons/pdf/spark-color.pdf">PDF</a> | <a href="icons/svg/spark.svg">SVG</a> · <a href="icons/pdf/spark.pdf">PDF</a> |
| **Stability** | <a href="icons/svg/stability-color.svg">SVG</a> · <a href="icons/pdf/stability-color.pdf">PDF</a> | <a href="icons/svg/stability.svg">SVG</a> · <a href="icons/pdf/stability.pdf">PDF</a> |
| **StepFun** | <a href="icons/svg/stepfun-color.svg">SVG</a> · <a href="icons/pdf/stepfun-color.pdf">PDF</a> | <a href="icons/svg/stepfun.svg">SVG</a> · <a href="icons/pdf/stepfun.pdf">PDF</a> |
| **Tencent** | <a href="icons/svg/tencent-color.svg">SVG</a> · <a href="icons/pdf/tencent-color.pdf">PDF</a> | <a href="icons/svg/tencent.svg">SVG</a> · <a href="icons/pdf/tencent.pdf">PDF</a> |
| **Yi** | <a href="icons/svg/yi-color.svg">SVG</a> · <a href="icons/pdf/yi-color.pdf">PDF</a> | <a href="icons/svg/yi.svg">SVG</a> · <a href="icons/pdf/yi.pdf">PDF</a> |
| **Zhipu** | <a href="icons/svg/zhipu-color.svg">SVG</a> · <a href="icons/pdf/zhipu-color.pdf">PDF</a> | <a href="icons/svg/zhipu.svg">SVG</a> · <a href="icons/pdf/zhipu.pdf">PDF</a> |

</details>

<p align="center">
  <a href="icons/atlas.pdf"><strong>Icon&nbsp;sheet&nbsp;PDF</strong></a> &nbsp;·&nbsp; <a href="skills/code2fig-create/assets/icons.zip"><strong>Download&nbsp;ZIP</strong></a> &nbsp;·&nbsp; <a href="icons/NOTICE.md"><strong>Credits</strong></a>
</p>

<a id="colors"></a>

## Colours

Palettes taken from figures in the gallery, five colours each, in the order the figure uses them. Select a card to open its example; all values are in [JSON](assets/colors/palettes.json). Paste the hex values into a request, for example “draw a three-stage pipeline with #52759B #83AC67 #F3BE40.”

<p align="center">
<a href="examples/browsergym/"><img src="assets/colors/browsergym.svg" width="272" alt="BrowserGym palette: #337E78 #66A7C1 #CBE1EA #FAF1D2 #F0D67C"></a>
<a href="examples/saver/"><img src="assets/colors/saver.svg" width="272" alt="SAVER palette: #247AAB #198672 #C08927 #B55080 #7554A0"></a>
<a href="examples/pearl-tokens/"><img src="assets/colors/pearl-tokens.svg" width="272" alt="PEARL palette: #3D69C2 #839FD8 #D4DEF2 #DFA499 #C55D48"></a>
<a href="examples/airbench/"><img src="assets/colors/airbench.svg" width="272" alt="AIR-Bench palette: #7297CA #A8BFDE #C8D6EA #F9D6C1 #EF9761"></a>
<a href="examples/litmus/"><img src="assets/colors/litmus.svg" width="272" alt="LITMUS palette: #52759B #83AC67 #F3BE40 #C05A56 #B598C3"></a>
<a href="examples/internagent/"><img src="assets/colors/internagent.svg" width="272" alt="InternAgent palette: #2F6DB5 #9FD2E8 #CFCFEF #F0A8B8 #F7D07A"></a>
<a href="examples/cell-synergy/"><img src="assets/colors/cell-synergy.svg" width="272" alt="Cell synergy palette: #4C72B0 #7FC6C3 #B8C6A3 #E1B955 #C97A7A"></a>
<a href="examples/deepagent/"><img src="assets/colors/deepagent.svg" width="272" alt="DeepAgent palette: #0B3D91 #794B9B #C1A9D5 #A9D18E #548235"></a>
<a href="examples/energy/"><img src="assets/colors/energy.svg" width="272" alt="Energy palette: #5C869F #A2BAC8 #EAEFF2 #D9B3AC #BC796D"></a>
<a href="examples/textgrad/"><img src="assets/colors/textgrad.svg" width="272" alt="TextGrad palette: #374E9D #B5D3EA #006D39 #E62472 #900F1D"></a>
<a href="examples/safepro-stages/"><img src="assets/colors/safepro-stages.svg" width="272" alt="SAFE-PRO palette: #3A9555 #A2CB7B #F8E39E #E6B074 #CA4541"></a>
<a href="examples/matinvent/"><img src="assets/colors/matinvent.svg" width="272" alt="MatInvent palette: #0D0887 #7E03A8 #CC4778 #F89540 #F0F921"></a>
</p>

<a id="reproductions"></a>

## Paper reproductions

Each image shows the paper original beside the rebuild (stacked on phones). Select it to open the example, or use the links underneath for each image on its own. “Layer rebuild” shows the result of replaying the source PDF layers. Download the ZIP to reproduce the PDF. Standalone templates are separate adaptations.

Every figure here comes from a published paper. The **Paper** link under each image opens it, each example page gives its BibTeX, and [references/papers.bib](references/papers.bib) collects all of them. Cite the original paper when you reuse or adapt one of its figures.

### Agent frameworks

<a id="pair-metagpt-sop"></a>

<p align="center"><a href="examples/metagpt-sop/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/metagpt-sop-en-stacked.webp"><img src="assets/pairs/metagpt-sop-en.webp" width="100%" alt="MetaGPT · Fig. 1 — Paper original / MetaGPT · Fig. 1 — Code output"></picture></a><br><strong><a href="examples/metagpt-sop/">MetaGPT · Fig. 1</a></strong> · Agents collaborating along a developing SOP<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/metagpt-sop/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2308.00352">Paper</a> · <a href="examples/metagpt-sop/draw.py">Python</a> · <a href="examples/metagpt-sop/figure.svg">SVG</a> · <a href="examples/metagpt-sop/figure.pdf">PDF</a> · <a href="assets/ref/metagpt-sop.webp">Original</a> · <a href="assets/metagpt-sop.webp">Code output</a></sub></p>

<a id="pair-metagpt-roles"></a>

<p align="center"><a href="examples/metagpt-roles/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/metagpt-roles-en-stacked.webp"><img src="assets/pairs/metagpt-roles-en.webp" width="100%" alt="MetaGPT · Fig. 3 — Paper original / MetaGPT · Fig. 3 — Code output"></picture></a><br><strong><a href="examples/metagpt-roles/">MetaGPT · Fig. 3</a></strong> · Role outputs of a 2048 game run<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/metagpt-roles/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2308.00352">Paper</a> · <a href="examples/metagpt-roles/draw.py">Python</a> · <a href="examples/metagpt-roles/figure.svg">SVG</a> · <a href="examples/metagpt-roles/figure.pdf">PDF</a> · <a href="assets/ref/metagpt-roles.webp">Original</a> · <a href="assets/metagpt-roles.webp">Code output</a></sub></p>

<a id="pair-swe-agent"></a>

<p align="center"><a href="examples/swe-agent/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/swe-agent-en-stacked.webp"><img src="assets/pairs/swe-agent-en.webp" width="100%" alt="SWE-agent · Fig. 1 — Paper original / SWE-agent · Fig. 1 — Layer rebuild"></picture></a><br><strong><a href="examples/swe-agent/">SWE-agent · Fig. 1</a></strong> · Agent-computer interface between an LM agent and a computer<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/swe-agent/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2405.15793">Paper</a> · <a href="examples/swe-agent/draw.py">Python</a> · <a href="assets/rebuilt/swe-agent.png">PNG</a> · <a href="examples/swe-agent/#standalone-template">Standalone template</a> · <a href="assets/ref/swe-agent.webp">Original</a> · <a href="assets/rebuilt/swe-agent.png">Layer rebuild</a></sub></p>

<a id="pair-deepagent"></a>

<p align="center"><a href="examples/deepagent/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/deepagent-en-stacked.webp"><img src="assets/pairs/deepagent-en.webp" width="100%" alt="DeepAgent · Fig. 3 — Paper original / DeepAgent · Fig. 3 — Layer rebuild"></picture></a><br><strong><a href="examples/deepagent/">DeepAgent · Fig. 3</a></strong> · Framework with memory folding and ToolPO training<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/deepagent/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2510.21618">Paper</a> · <a href="examples/deepagent/draw.py">Python</a> · <a href="assets/rebuilt/deepagent.png">PNG</a> · <a href="examples/deepagent/#standalone-template">Standalone template</a> · <a href="assets/ref/deepagent.webp">Original</a> · <a href="assets/rebuilt/deepagent.png">Layer rebuild</a></sub></p>

<a id="pair-internagent"></a>

<p align="center"><a href="examples/internagent/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/internagent-en-stacked.webp"><img src="assets/pairs/internagent-en.webp" width="100%" alt="InternAgent · Fig. 2 — Paper original / InternAgent · Fig. 2 — Layer rebuild"></picture></a><br><strong><a href="examples/internagent/">InternAgent · Fig. 2</a></strong> · Three capabilities of the closed-loop scientist agent<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/internagent/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2505.16938">Paper</a> · <a href="examples/internagent/draw.py">Python</a> · <a href="assets/rebuilt/internagent.png">PNG</a> · <a href="examples/internagent/#standalone-template">Standalone template</a> · <a href="assets/ref/internagent.webp">Original</a> · <a href="assets/rebuilt/internagent.png">Layer rebuild</a></sub></p>

<a id="pair-internagent-1.5"></a>

<p align="center"><a href="examples/internagent-1.5/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/internagent-1.5-en-stacked.webp"><img src="assets/pairs/internagent-1.5-en.webp" width="100%" alt="InternAgent-1.5 · Fig. 3 — Paper original / InternAgent-1.5 · Fig. 3 — Layer rebuild"></picture></a><br><strong><a href="examples/internagent-1.5/">InternAgent-1.5 · Fig. 3</a></strong> · Generation, Verification and Evolution subsystems<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/internagent-1.5/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2602.08990">Paper</a> · <a href="examples/internagent-1.5/draw.py">Python</a> · <a href="assets/rebuilt/internagent-1.5.png">PNG</a> · <a href="examples/internagent-1.5/#standalone-template">Standalone template</a> · <a href="assets/ref/internagent-1.5.webp">Original</a> · <a href="assets/rebuilt/internagent-1.5.png">Layer rebuild</a></sub></p>

<a id="pair-isc-framework"></a>

<p align="center"><a href="examples/isc-framework/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/isc-framework-en-stacked.webp"><img src="assets/pairs/isc-framework-en.webp" width="100%" alt="ISC · Fig. 2 — Paper original / isc-framework · Layer rebuild"></picture></a><br><strong><a href="examples/isc-framework/">ISC · Fig. 2</a></strong> · Agent workspaces<br><sub><a href="https://arxiv.org/pdf/2603.23509v2#page=3">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/isc-framework/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/isc-framework/draw.py">Python</a> · <a href="assets/rebuilt/isc-framework.png">PNG</a> · <a href="examples/isc-framework/#standalone-template">Standalone template</a> · <a href="assets/ref/isc-framework.webp">Original</a> · <a href="assets/rebuilt/isc-framework.png">Layer rebuild</a></sub></p>

<a id="pair-isc-agents"></a>

<p align="center"><a href="examples/isc-agents/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/isc-agents-en-stacked.webp"><img src="assets/pairs/isc-agents-en.webp" width="100%" alt="ISC · Fig. 1 — Paper original / isc-agents · Layer rebuild"></picture></a><br><strong><a href="examples/isc-agents/">ISC · Fig. 1</a></strong> · Chat and file edits<br><sub><a href="https://arxiv.org/pdf/2603.23509v2#page=2">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/isc-agents/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/isc-agents/draw.py">Python</a> · <a href="assets/rebuilt/isc-agents.png">PNG</a> · <a href="examples/isc-agents/#standalone-template">Standalone template</a> · <a href="assets/ref/isc-agents.webp">Original</a> · <a href="assets/rebuilt/isc-agents.png">Layer rebuild</a></sub></p>

<a id="pair-agentoccam"></a>

<p align="center"><a href="examples/agentoccam/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/agentoccam-en-stacked.webp"><img src="assets/pairs/agentoccam-en.webp" width="100%" alt="AgentOccam · Fig. 1 — Paper original / agentoccam · Layer rebuild"></picture></a><br><strong><a href="examples/agentoccam/">AgentOccam · Fig. 1</a></strong> · Action alignment<br><sub><a href="https://arxiv.org/abs/2410.13825">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/agentoccam/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/agentoccam/draw.py">Python</a> · <a href="assets/rebuilt/agentoccam.png">PNG</a> · <a href="examples/agentoccam/#standalone-template">Standalone template</a> · <a href="assets/ref/agentoccam.webp">Original</a> · <a href="assets/rebuilt/agentoccam.png">Layer rebuild</a></sub></p>

<a id="pair-cua-lite"></a>

<p align="center"><a href="examples/cua-lite/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/cua-lite-en-stacked.webp"><img src="assets/pairs/cua-lite-en.webp" width="100%" alt="CUA-Lite · Fig. 1 — Paper original / cua-lite · Layer rebuild"></picture></a><br><strong><a href="examples/cua-lite/">CUA-Lite · Fig. 1</a></strong> · Interaction traces<br><sub><a href="https://arxiv.org/abs/2610.26071v1">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/cua-lite/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/cua-lite/draw.py">Python</a> · <a href="assets/rebuilt/cua-lite.png">PNG</a> · <a href="examples/cua-lite/#standalone-template">Standalone template</a> · <a href="assets/ref/cua-lite.webp">Original</a> · <a href="assets/rebuilt/cua-lite.png">Layer rebuild</a></sub></p>

### Benchmarks and data pipelines

<a id="pair-multitrust"></a>

<p align="center"><a href="examples/multitrust/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/multitrust-en-stacked.webp"><img src="assets/pairs/multitrust-en.webp" width="100%" alt="MultiTrust · Fig. 1 — Paper original / MultiTrust · Fig. 1 — Layer rebuild"></picture></a><br><strong><a href="examples/multitrust/">MultiTrust · Fig. 1</a></strong> · Framework of the MultiTrust benchmark<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/multitrust/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2406.07057">Paper</a> · <a href="examples/multitrust/draw.py">Python</a> · <a href="assets/rebuilt/multitrust.png">PNG</a> · <a href="examples/multitrust/#standalone-template">Standalone template</a> · <a href="assets/ref/multitrust.webp">Original</a> · <a href="assets/rebuilt/multitrust.png">Layer rebuild</a></sub></p>

<a id="pair-medmemorybench"></a>

<p align="center"><a href="examples/medmemorybench/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/medmemorybench-en-stacked.webp"><img src="assets/pairs/medmemorybench-en.webp" width="100%" alt="MedMemoryBench · Fig. 3 — Paper original / MedMemoryBench · Fig. 3 — Layer rebuild"></picture></a><br><strong><a href="examples/medmemorybench/">MedMemoryBench · Fig. 3</a></strong> · Four-stage data construction pipeline<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/medmemorybench/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2605.11814">Paper</a> · <a href="examples/medmemorybench/draw.py">Python</a> · <a href="assets/rebuilt/medmemorybench.png">PNG</a> · <a href="examples/medmemorybench/#standalone-template">Standalone template</a> · <a href="assets/ref/medmemorybench.webp">Original</a> · <a href="assets/rebuilt/medmemorybench.png">Layer rebuild</a></sub></p>

<a id="pair-stegomemory"></a>

<p align="center"><a href="examples/stegomemory/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/stegomemory-en-stacked.webp"><img src="assets/pairs/stegomemory-en.webp" width="100%" alt="StegoMemory · Fig. 3 — Paper original / StegoMemory · Fig. 3 — Layer rebuild"></picture></a><br><strong><a href="examples/stegomemory/">StegoMemory · Fig. 3</a></strong> · Attacks and benchmarks targeting agent memory<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/stegomemory/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2610.04589">Paper</a> · <a href="examples/stegomemory/draw.py">Python</a> · <a href="assets/rebuilt/stegomemory.png">PNG</a> · <a href="examples/stegomemory/#standalone-template">Standalone template</a> · <a href="assets/ref/stegomemory.webp">Original</a> · <a href="assets/rebuilt/stegomemory.png">Layer rebuild</a></sub></p>

<a id="pair-litmus"></a>

<p align="center"><a href="examples/litmus/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/litmus-en-stacked.webp"><img src="assets/pairs/litmus-en.webp" width="100%" alt="LITMUS · Fig. 2 — Paper original / litmus · Layer rebuild"></picture></a><br><strong><a href="examples/litmus/">LITMUS · Fig. 2</a></strong> · Dataset structure<br><sub><a href="https://arxiv.org/abs/2605.10779">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/litmus/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/litmus/draw.py">Python</a> · <a href="assets/rebuilt/litmus.png">PNG</a> · <a href="examples/litmus/#standalone-template">Standalone template</a> · <a href="assets/ref/litmus.webp">Original</a> · <a href="assets/rebuilt/litmus.png">Layer rebuild</a></sub><br><img src="assets/rebuilt/litmus.svg" alt="#cc5652 #f2d624 #a0c18e #b597c3 #e8dac4" title="#cc5652 #f2d624 #a0c18e #b597c3 #e8dac4" width="134"></p>

<a id="pair-safepro-stages"></a>

<p align="center"><a href="examples/safepro-stages/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/safepro-stages-en-stacked.webp"><img src="assets/pairs/safepro-stages-en.webp" width="100%" alt="SAFE-PRO · Fig. 2 — Paper original / SAFE-PRO · Fig. 2 — Code output"></picture></a><br><strong><a href="examples/safepro-stages/">SAFE-PRO · Fig. 2</a></strong> · Six-stage pipeline<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/safepro-stages/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2610.22068">Paper</a> · <a href="examples/safepro-stages/draw.py">Python</a> · <a href="examples/safepro-stages/figure.svg">SVG</a> · <a href="examples/safepro-stages/figure.pdf">PDF</a> · <a href="assets/ref/safepro-stages.webp">Original</a> · <a href="assets/safepro-stages.webp">Code output</a></sub></p>

### Tables

<a id="pair-vsi-bench"></a>

<p align="center"><a href="examples/vsi-bench/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/vsi-bench-en-stacked.webp"><img src="assets/pairs/vsi-bench-en.webp" width="100%" alt="VSI-Bench · Table 1 — Paper original / VSI-Bench · Table 1 — Layer rebuild"></picture></a><br><strong><a href="examples/vsi-bench/">VSI-Bench · Table 1</a></strong> · Evaluation results with radar chart<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/vsi-bench/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2412.14171">Paper</a> · <a href="examples/vsi-bench/draw.py">Python</a> · <a href="assets/rebuilt/vsi-bench.png">PNG</a> · <a href="examples/vsi-bench/#standalone-template">Standalone template</a> · <a href="assets/ref/vsi-bench.webp">Original</a> · <a href="assets/rebuilt/vsi-bench.png">Layer rebuild</a></sub></p>

<a id="pair-supergpqa"></a>

<p align="center"><a href="examples/supergpqa/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/supergpqa-en-stacked.webp"><img src="assets/pairs/supergpqa-en.webp" width="100%" alt="SuperGPQA · Table 14 — Paper original / SuperGPQA · Table 14 — Layer rebuild"></picture></a><br><strong><a href="examples/supergpqa/">SuperGPQA · Table 14</a></strong> · Top five models per subfield<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/supergpqa/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2502.14739">Paper</a> · <a href="examples/supergpqa/draw.py">Python</a> · <a href="assets/rebuilt/supergpqa.png">PNG</a> · <a href="examples/supergpqa/#standalone-template">Standalone template</a> · <a href="assets/ref/supergpqa.webp">Original</a> · <a href="assets/rebuilt/supergpqa.png">Layer rebuild</a></sub></p>

### Multi-panel science figures

<a id="pair-scamper"></a>

<p align="center"><a href="examples/scamper/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/scamper-en-stacked.webp"><img src="assets/pairs/scamper-en.webp" width="100%" alt="SCAMPER · Fig. 1 — Paper original / SCAMPER · Fig. 1 — Layer rebuild"></picture></a><br><strong><a href="examples/scamper/">SCAMPER · Fig. 1</a></strong> · Four training stages<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/scamper/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2610.27279">Paper</a> · <a href="examples/scamper/draw.py">Python</a> · <a href="assets/rebuilt/scamper.png">PNG</a> · <a href="examples/scamper/#standalone-template">Standalone template</a> · <a href="assets/ref/scamper.webp">Original</a> · <a href="assets/rebuilt/scamper.png">Layer rebuild</a></sub></p>

<a id="pair-matinvent"></a>

<p align="center"><a href="examples/matinvent/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/matinvent-en-stacked.webp"><img src="assets/pairs/matinvent-en.webp" width="100%" alt="MatInvent · Fig. 4 — Paper original / MatInvent · Fig. 4 — Layer rebuild"></picture></a><br><strong><a href="examples/matinvent/">MatInvent · Fig. 4</a></strong> · Magnet design: target distribution, progress, examples<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/matinvent/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://www.nature.com/articles/s42256-026-01334-5">Paper</a> · <a href="examples/matinvent/draw.py">Python</a> · <a href="assets/rebuilt/matinvent.png">PNG</a> · <a href="examples/matinvent/#standalone-template">Standalone template</a> · <a href="assets/ref/matinvent.webp">Original</a> · <a href="assets/rebuilt/matinvent.png">Layer rebuild</a></sub></p>

<a id="pair-cell-synergy"></a>

<p align="center"><a href="examples/cell-synergy/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/cell-synergy-en-stacked.webp"><img src="assets/pairs/cell-synergy-en.webp" width="100%" alt="Cell synergy · Fig. 1 — Paper original / cell-synergy · Layer rebuild"></picture></a><br><strong><a href="examples/cell-synergy/">Cell synergy · Fig. 1</a></strong> · Fusion in CFMs: pipeline, tasks, information decomposition<br><sub><a href="https://www.nature.com/articles/s42256-026-01328-3">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/cell-synergy/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/cell-synergy/draw.py">Python</a> · <a href="assets/rebuilt/cell-synergy.png">PNG</a> · <a href="examples/cell-synergy/#standalone-template">Standalone template</a> · <a href="assets/ref/cell-synergy.webp">Original</a> · <a href="assets/rebuilt/cell-synergy.png">Layer rebuild</a></sub></p>

<a id="pair-textgrad"></a>

<p align="center"><a href="examples/textgrad/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/textgrad-en-stacked.webp"><img src="assets/pairs/textgrad-en.webp" width="100%" alt="TextGrad · Fig. 1 — Paper original / TextGrad · Fig. 1 — Code output"></picture></a><br><strong><a href="examples/textgrad/">TextGrad · Fig. 1</a></strong> · Text gradients<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/textgrad/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://www.nature.com/articles/s41586-025-08661-4">Paper</a> · <a href="examples/textgrad/draw.py">Python</a> · <a href="examples/textgrad/figure.svg">SVG</a> · <a href="examples/textgrad/figure.pdf">PDF</a> · <a href="assets/ref/textgrad.webp">Original</a> · <a href="assets/textgrad.webp">Code output</a></sub></p>

<a id="pair-flow-grpo"></a>

<p align="center"><a href="examples/flow-grpo/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/flow-grpo-en-stacked.webp"><img src="assets/pairs/flow-grpo-en.webp" width="100%" alt="AgentFlow · Flow-GRPO · Fig. 4 — Paper original / flow-grpo · Layer rebuild"></picture></a><br><strong><a href="examples/flow-grpo/">AgentFlow · Flow-GRPO · Fig. 4</a></strong> · Grouped rollouts<br><sub><a href="https://arxiv.org/abs/2510.05592">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/flow-grpo/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/flow-grpo/draw.py">Python</a> · <a href="assets/rebuilt/flow-grpo.png">PNG</a> · <a href="examples/flow-grpo/#standalone-template">Standalone template</a> · <a href="assets/ref/flow-grpo.webp">Original</a> · <a href="assets/rebuilt/flow-grpo.png">Layer rebuild</a></sub></p>

<a id="pair-safepro-loops"></a>

<p align="center"><a href="examples/safepro-loops/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/safepro-loops-en-stacked.webp"><img src="assets/pairs/safepro-loops-en.webp" width="100%" alt="SAFE-PRO · Fig. 4 — Paper original / SAFE-PRO · Fig. 4 — Code output"></picture></a><br><strong><a href="examples/safepro-loops/">SAFE-PRO · Fig. 4</a></strong> · Nested feedback<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/safepro-loops/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2610.22068">Paper</a> · <a href="examples/safepro-loops/draw.py">Python</a> · <a href="examples/safepro-loops/figure.svg">SVG</a> · <a href="examples/safepro-loops/figure.pdf">PDF</a> · <a href="assets/ref/safepro-loops.webp">Original</a> · <a href="assets/safepro-loops.webp">Code output</a></sub></p>

<a id="gallery"></a>

## Figure templates

Layer rebuilds use the source fonts and artwork. [RGB checks](assets/rebuilt/checks.json) compare both PDFs at two scales. “Code output” shows a redraw with remaining differences. PACE appears as a single template.

<p align="center">
  <a href="#systems"><strong>Systems</strong></a> &nbsp;·&nbsp; <a href="#maps"><strong>Maps</strong></a> &nbsp;·&nbsp; <a href="#interfaces"><strong>Interfaces</strong></a> &nbsp;·&nbsp; <a href="#training"><strong>Training</strong></a> &nbsp;·&nbsp; <a href="#datasets"><strong>Datasets</strong></a> &nbsp;·&nbsp; <a href="#feedback"><strong>Feedback</strong></a>
</p>

<a id="systems"></a>

### 01 Frameworks and systems

<a id="pair-browsergym"></a>

<p align="center"><a href="examples/browsergym/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/browsergym-en-stacked.webp"><img src="assets/pairs/browsergym-en.webp" width="100%" alt="BrowserGym · Fig. 1 — Paper original / browsergym · Layer rebuild"></picture></a><br><strong><a href="examples/browsergym/">BrowserGym · Fig. 1</a></strong> · Browser layers<br><sub><a href="https://arxiv.org/abs/2412.05467">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/browsergym/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/browsergym/draw.py">Python</a> · <a href="assets/rebuilt/browsergym.png">PNG</a> · <a href="examples/browsergym/#standalone-template">Standalone template</a> · <a href="assets/ref/browsergym.webp">Original</a> · <a href="assets/rebuilt/browsergym.png">Layer rebuild</a></sub><br><img src="assets/rebuilt/browsergym.svg" alt="#1cc13d #7e8e96 #ff5752 #fdb538 #d1e8f2" title="#1cc13d #7e8e96 #ff5752 #fdb538 #d1e8f2" width="134"></p>

<a id="pair-pace"></a>

<p align="center"><a href="assets/pace.webp"><img src="assets/thumb/pace.webp" width="78%" alt="PACE · Standalone template"></a></p>
<p align="center"><strong><a href="examples/pace/">PACE</a></strong> · Model editing<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/pace/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/pace/draw.py">Python</a> · <a href="examples/pace/figure.svg">SVG</a> · <a href="examples/pace/figure.pdf">PDF</a></sub></p>

<a id="pair-agentflow"></a>

<p align="center"><a href="examples/agentflow/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/agentflow-en-stacked.webp"><img src="assets/pairs/agentflow-en.webp" width="100%" alt="AgentFlow · Fig. 2 — Paper original / agentflow · Layer rebuild"></picture></a><br><strong><a href="examples/agentflow/">AgentFlow · Fig. 2</a></strong> · Multi-turn agents<br><sub><a href="https://arxiv.org/abs/2510.05592">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/agentflow/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/agentflow/draw.py">Python</a> · <a href="assets/rebuilt/agentflow.png">PNG</a> · <a href="examples/agentflow/#standalone-template">Standalone template</a> · <a href="assets/ref/agentflow.webp">Original</a> · <a href="assets/rebuilt/agentflow.png">Layer rebuild</a></sub></p>

Also in this category · [Modality fusion](#pair-cell-synergy)

<a id="maps"></a>

### 02 Taxonomies and maps

<a id="pair-blenderworld"></a>

<p align="center"><a href="examples/blenderworld/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/blenderworld-en-stacked.webp"><img src="assets/pairs/blenderworld-en.webp" width="100%" alt="BlenderWorld · Fig. 1 — Paper original / blenderworld · Layer rebuild"></picture></a><br><strong><a href="examples/blenderworld/">BlenderWorld · Fig. 1</a></strong> · Radial taxonomy<br><sub><a href="https://arxiv.org/abs/2610.23986">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/blenderworld/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/blenderworld/draw.py">Python</a> · <a href="assets/rebuilt/blenderworld.png">PNG</a> · <a href="examples/blenderworld/#standalone-template">Standalone template</a> · <a href="assets/ref/blenderworld.webp">Original</a> · <a href="assets/rebuilt/blenderworld.png">Layer rebuild</a></sub></p>

<a id="pair-airbench"></a>

<p align="center"><a href="examples/airbench/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/airbench-en-stacked.webp"><img src="assets/pairs/airbench-en.webp" width="100%" alt="AIR-Bench · Fig. 1 — Paper original / airbench · Layer rebuild"></picture></a><br><strong><a href="examples/airbench/">AIR-Bench · Fig. 1</a></strong> · Coverage map<br><sub><a href="https://arxiv.org/abs/2407.17436">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/airbench/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/airbench/draw.py">Python</a> · <a href="assets/rebuilt/airbench.png">PNG</a> · <a href="examples/airbench/#standalone-template">Standalone template</a> · <a href="assets/ref/airbench.webp">Original</a> · <a href="assets/rebuilt/airbench.png">Layer rebuild</a></sub><br><img src="assets/rebuilt/airbench.svg" alt="#6a6f82 #95a3b8 #f2aa84 #bbcce6 #f8d0bb" title="#6a6f82 #95a3b8 #f2aa84 #bbcce6 #f8d0bb" width="134"></p>

<a id="pair-epireal"></a>

<p align="center"><a href="examples/epireal/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/epireal-en-stacked.webp"><img src="assets/pairs/epireal-en.webp" width="100%" alt="EpiRealBench · Fig. 1 — Paper original / epireal · Layer rebuild"></picture></a><br><strong><a href="examples/epireal/">EpiRealBench · Fig. 1</a></strong> · Media library<br><sub><a href="https://arxiv.org/abs/2610.11112">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/epireal/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/epireal/draw.py">Python</a> · <a href="assets/rebuilt/epireal.png">PNG</a> · <a href="examples/epireal/#standalone-template">Standalone template</a> · <a href="assets/ref/epireal.webp">Original</a> · <a href="assets/rebuilt/epireal.png">Layer rebuild</a></sub></p>

<a id="pair-browsesafe"></a>

<p align="center"><a href="examples/browsesafe/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/browsesafe-en-stacked.webp"><img src="assets/pairs/browsesafe-en.webp" width="100%" alt="BrowseSafe++ · Fig. 1 — Paper original / browsesafe · Layer rebuild"></picture></a><br><strong><a href="examples/browsesafe/">BrowseSafe++ · Fig. 1</a></strong> · Site categories<br><sub><a href="https://arxiv.org/abs/2610.17457">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/browsesafe/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/browsesafe/draw.py">Python</a> · <a href="assets/rebuilt/browsesafe.png">PNG</a> · <a href="examples/browsesafe/#standalone-template">Standalone template</a> · <a href="assets/ref/browsesafe.webp">Original</a> · <a href="assets/rebuilt/browsesafe.png">Layer rebuild</a></sub></p>

<a id="pair-site-atlas"></a>

<p align="center"><a href="examples/site-atlas/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/site-atlas-en-stacked.webp"><img src="assets/pairs/site-atlas-en.webp" width="100%" alt="Website atlas — Earlier version / site-atlas · Layer rebuild"></picture></a><br><strong><a href="examples/site-atlas/">Website atlas</a></strong> · Website atlas<br><sub><a href="https://github.com/wuyoscar/code2fig/tree/718ab04/examples/site-atlas">Previous code</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/site-atlas/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/site-atlas/draw.py">Python</a> · <a href="assets/rebuilt/site-atlas.png">PNG</a> · <a href="examples/site-atlas/#standalone-template">Standalone template</a> · <a href="assets/ref/site-atlas.webp">Original</a> · <a href="assets/rebuilt/site-atlas.png">Layer rebuild</a></sub></p>

<a id="pair-dtap"></a>

<p align="center"><a href="examples/dtap/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/dtap-en-stacked.webp"><img src="assets/pairs/dtap-en.webp" width="100%" alt="DTAP · Fig. 2 — Paper original / dtap · Layer rebuild"></picture></a><br><strong><a href="examples/dtap/">DTAP · Fig. 2</a></strong> · Environment wheel<br><sub><a href="https://arxiv.org/abs/2605.04808">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/dtap/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/dtap/draw.py">Python</a> · <a href="assets/rebuilt/dtap.png">PNG</a> · <a href="examples/dtap/#standalone-template">Standalone template</a> · <a href="assets/ref/dtap.webp">Original</a> · <a href="assets/rebuilt/dtap.png">Layer rebuild</a></sub></p>

<a id="interfaces"></a>

### 03 Interfaces and agent traces

<a id="pair-osworld"></a>

<p align="center"><a href="examples/osworld/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/osworld-en-stacked.webp"><img src="assets/pairs/osworld-en.webp" width="100%" alt="OSWorld · Fig. 1 — Paper original / osworld · Layer rebuild"></picture></a><br><strong><a href="examples/osworld/">OSWorld · Fig. 1</a></strong> · Desktop traces<br><sub><a href="https://arxiv.org/abs/2404.07972">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/osworld/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/osworld/draw.py">Python</a> · <a href="assets/rebuilt/osworld.png">PNG</a> · <a href="examples/osworld/#standalone-template">Standalone template</a> · <a href="assets/ref/osworld.webp">Original</a> · <a href="assets/rebuilt/osworld.png">Layer rebuild</a></sub></p>

<a id="pair-gui-agents"></a>

<p align="center"><a href="examples/gui-agents/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/gui-agents-en-stacked.webp"><img src="assets/pairs/gui-agents-en.webp" width="100%" alt="GUI agent survey · Fig. 1 — Paper original / gui-agents · Layer rebuild"></picture></a><br><strong><a href="examples/gui-agents/">GUI agent survey · Fig. 1</a></strong> · Document workflow<br><sub><a href="https://arxiv.org/abs/2411.18279">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/gui-agents/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/gui-agents/draw.py">Python</a> · <a href="assets/rebuilt/gui-agents.png">PNG</a> · <a href="examples/gui-agents/#standalone-template">Standalone template</a> · <a href="assets/ref/gui-agents.webp">Original</a> · <a href="assets/rebuilt/gui-agents.png">Layer rebuild</a></sub></p>

<a id="pair-reflexion"></a>

<p align="center"><a href="examples/reflexion/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/reflexion-en-stacked.webp"><img src="assets/pairs/reflexion-en.webp" width="100%" alt="Reflexion · Fig. 1 — Paper original / reflexion · Layer rebuild"></picture></a><br><strong><a href="examples/reflexion/">Reflexion · Fig. 1</a></strong> · Reflection traces<br><sub><a href="https://arxiv.org/abs/2303.11366">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/reflexion/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/reflexion/draw.py">Python</a> · <a href="assets/rebuilt/reflexion.png">PNG</a> · <a href="examples/reflexion/#standalone-template">Standalone template</a> · <a href="assets/ref/reflexion.webp">Original</a> · <a href="assets/rebuilt/reflexion.png">Layer rebuild</a></sub></p>

<a id="pair-swebench"></a>

<p align="center"><a href="examples/swebench/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/swebench-en-stacked.webp"><img src="assets/pairs/swebench-en.webp" width="100%" alt="SWE-bench · Fig. 1 — Paper original / swebench · Layer rebuild"></picture></a><br><strong><a href="examples/swebench/">SWE-bench · Fig. 1</a></strong> · Patch and tests<br><sub><a href="https://arxiv.org/abs/2310.06770">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/swebench/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/swebench/draw.py">Python</a> · <a href="assets/rebuilt/swebench.png">PNG</a> · <a href="examples/swebench/#standalone-template">Standalone template</a> · <a href="assets/ref/swebench.webp">Original</a> · <a href="assets/rebuilt/swebench.png">Layer rebuild</a></sub></p>

<a id="training"></a>

### 04 Training and representations

<a id="pair-pearl-tokens"></a>

<p align="center"><a href="examples/pearl-tokens/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/pearl-tokens-en-stacked.webp"><img src="assets/pairs/pearl-tokens-en.webp" width="100%" alt="PEARL · Fig. 2 — Paper original / pearl-tokens · Layer rebuild"></picture></a><br><strong><a href="examples/pearl-tokens/">PEARL · Fig. 2</a></strong> · Token sampling<br><sub><a href="https://arxiv.org/abs/2611.05358v1">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/pearl-tokens/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/pearl-tokens/draw.py">Python</a> · <a href="assets/rebuilt/pearl-tokens.png">PNG</a> · <a href="examples/pearl-tokens/#standalone-template">Standalone template</a> · <a href="assets/ref/pearl-tokens.webp">Original</a> · <a href="assets/rebuilt/pearl-tokens.png">Layer rebuild</a></sub><br><img src="assets/rebuilt/pearl-tokens.svg" alt="#b4523f #6b727f #4c7ad8 #e4816d #9fb7ea" title="#b4523f #6b727f #4c7ad8 #e4816d #9fb7ea" width="134"></p>

<a id="pair-pearl-overview"></a>

<p align="center"><a href="examples/pearl-overview/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/pearl-overview-en-stacked.webp"><img src="assets/pairs/pearl-overview-en.webp" width="100%" alt="PEARL · Fig. 1 — Paper original / pearl-overview · Layer rebuild"></picture></a><br><strong><a href="examples/pearl-overview/">PEARL · Fig. 1</a></strong> · Intervention study<br><sub><a href="https://arxiv.org/abs/2611.05358v1">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/pearl-overview/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/pearl-overview/draw.py">Python</a> · <a href="assets/rebuilt/pearl-overview.png">PNG</a> · <a href="examples/pearl-overview/#standalone-template">Standalone template</a> · <a href="assets/ref/pearl-overview.webp">Original</a> · <a href="assets/rebuilt/pearl-overview.png">Layer rebuild</a></sub></p>

<a id="pair-energy"></a>

<p align="center"><a href="examples/energy/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/energy-en-stacked.webp"><img src="assets/pairs/energy-en.webp" width="100%" alt="Shaping Useful Noise · Fig. 1 — Paper original / energy · Layer rebuild"></picture></a><br><strong><a href="examples/energy/">Shaping Useful Noise · Fig. 1</a></strong> · Noise distributions<br><sub><a href="https://arxiv.org/abs/2611.11962v1">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/energy/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/energy/draw.py">Python</a> · <a href="assets/rebuilt/energy.png">PNG</a> · <a href="examples/energy/#standalone-template">Standalone template</a> · <a href="assets/ref/energy.webp">Original</a> · <a href="assets/rebuilt/energy.png">Layer rebuild</a></sub></p>

<a id="pair-refuse"></a>

<p align="center"><a href="examples/refuse/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/refuse-en-stacked.webp"><img src="assets/pairs/refuse-en.webp" width="100%" alt="ReFuse · Fig. 1 — Paper original / refuse · Layer rebuild"></picture></a><br><strong><a href="examples/refuse/">ReFuse · Fig. 1</a></strong> · Decision boundary<br><sub><a href="https://arxiv.org/abs/2611.10258v1">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/refuse/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/refuse/draw.py">Python</a> · <a href="assets/rebuilt/refuse.png">PNG</a> · <a href="examples/refuse/#standalone-template">Standalone template</a> · <a href="assets/ref/refuse.webp">Original</a> · <a href="assets/rebuilt/refuse.png">Layer rebuild</a></sub></p>

<a id="pair-deception"></a>

<p align="center"><a href="examples/deception/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/deception-en-stacked.webp"><img src="assets/pairs/deception-en.webp" width="100%" alt="DeceptionBench · Fig. 1 — Paper original / deception · Layer rebuild"></picture></a><br><strong><a href="examples/deception/">DeceptionBench · Fig. 1</a></strong> · Two-axis pyramid<br><sub><a href="https://arxiv.org/abs/2510.15501v2">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/deception/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/deception/draw.py">Python</a> · <a href="assets/rebuilt/deception.png">PNG</a> · <a href="examples/deception/#standalone-template">Standalone template</a> · <a href="assets/ref/deception.webp">Original</a> · <a href="assets/rebuilt/deception.png">Layer rebuild</a></sub></p>

<a id="datasets"></a>

### 05 Dataset construction and review

<a id="pair-mmjailbench"></a>

<p align="center"><a href="examples/mmjailbench/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/mmjailbench-en-stacked.webp"><img src="assets/pairs/mmjailbench-en.webp" width="100%" alt="MMJailBench · Fig. 2 — Paper original / MMJailBench · Fig. 2 — Code output"></picture></a><br><strong><a href="examples/mmjailbench/">MMJailBench · Fig. 2</a></strong> · Benchmark design<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/mmjailbench/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2608.25490">Paper</a> · <a href="examples/mmjailbench/draw.py">Python</a> · <a href="examples/mmjailbench/figure.svg">SVG</a> · <a href="examples/mmjailbench/figure.pdf">PDF</a> · <a href="assets/ref/mmjailbench.webp">Original</a> · <a href="assets/mmjailbench.webp">Code output</a></sub></p>

<a id="pair-obligation"></a>

<p align="center"><a href="examples/obligation/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/obligation-en-stacked.webp"><img src="assets/pairs/obligation-en.webp" width="100%" alt="ObligationBench · Fig. 4 — Paper original / obligation · Layer rebuild"></picture></a><br><strong><a href="examples/obligation/">ObligationBench · Fig. 4</a></strong> · Human review<br><sub><a href="https://arxiv.org/abs/2610.11773">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/obligation/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/obligation/draw.py">Python</a> · <a href="assets/rebuilt/obligation.png">PNG</a> · <a href="examples/obligation/#standalone-template">Standalone template</a> · <a href="assets/ref/obligation.webp">Original</a> · <a href="assets/rebuilt/obligation.png">Layer rebuild</a></sub></p>

<a id="pair-wildteaming"></a>

<p align="center"><a href="examples/wildteaming/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/wildteaming-en-stacked.webp"><img src="assets/pairs/wildteaming-en.webp" width="100%" alt="WildTeaming · Fig. 1 — Paper original / wildteaming · Layer rebuild"></picture></a><br><strong><a href="examples/wildteaming/">WildTeaming · Fig. 1</a></strong> · Paired workflows<br><sub><a href="https://arxiv.org/abs/2406.18510">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/wildteaming/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/wildteaming/draw.py">Python</a> · <a href="assets/rebuilt/wildteaming.png">PNG</a> · <a href="examples/wildteaming/#standalone-template">Standalone template</a> · <a href="assets/ref/wildteaming.webp">Original</a> · <a href="assets/rebuilt/wildteaming.png">Layer rebuild</a></sub></p>

<a id="pair-asb"></a>

<p align="center"><a href="examples/asb/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/asb-en-stacked.webp"><img src="assets/pairs/asb-en.webp" width="100%" alt="ASB · Fig. 3 — Paper original / asb · Layer rebuild"></picture></a><br><strong><a href="examples/asb/">ASB · Fig. 3</a></strong> · Agent configurations<br><sub><a href="https://arxiv.org/abs/2410.02644">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/asb/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/asb/draw.py">Python</a> · <a href="assets/rebuilt/asb.png">PNG</a> · <a href="examples/asb/#standalone-template">Standalone template</a> · <a href="assets/ref/asb.webp">Original</a> · <a href="assets/rebuilt/asb.png">Layer rebuild</a></sub></p>

<a id="feedback"></a>

### 06 Multi-panel figures and feedback loops

<a id="pair-gmai"></a>

<p align="center"><a href="examples/gmai/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/gmai-en-stacked.webp"><img src="assets/pairs/gmai-en.webp" width="100%" alt="GMAI-MMBench · Fig. 2 — Paper original / GMAI-MMBench · Fig. 2 — Code output"></picture></a><br><strong><a href="examples/gmai/">GMAI-MMBench · Fig. 2</a></strong> · Anatomy callouts<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/gmai/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2408.03361">Paper</a> · <a href="examples/gmai/draw.py">Python</a> · <a href="examples/gmai/figure.svg">SVG</a> · <a href="examples/gmai/figure.pdf">PDF</a> · <a href="assets/ref/gmai.webp">Original</a> · <a href="assets/gmai.webp">Code output</a></sub></p>

<a id="pair-saver"></a>

<p align="center"><a href="examples/saver/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/saver-en-stacked.webp"><img src="assets/pairs/saver-en.webp" width="100%" alt="SAVER · Fig. 2 — Paper original / saver · Layer rebuild"></picture></a><br><strong><a href="examples/saver/">SAVER · Fig. 2</a></strong> · Governance map<br><sub><a href="https://arxiv.org/abs/2610.00093">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/saver/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/saver/draw.py">Python</a> · <a href="assets/rebuilt/saver.png">PNG</a> · <a href="examples/saver/#standalone-template">Standalone template</a> · <a href="assets/ref/saver.webp">Original</a> · <a href="assets/rebuilt/saver.png">Layer rebuild</a></sub><br><img src="assets/rebuilt/saver.svg" alt="#156082 #e47a93 #baa7e0 #edabba #f5e9d5" title="#156082 #e47a93 #baa7e0 #edabba #f5e9d5" width="134"></p>

<a id="pair-webthinker"></a>

<p align="center"><a href="examples/webthinker/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/webthinker-en-stacked.webp"><img src="assets/pairs/webthinker-en.webp" width="100%" alt="WebThinker · Fig. 3 — Paper original / webthinker · Layer rebuild"></picture></a><br><strong><a href="examples/webthinker/">WebThinker · Fig. 3</a></strong> · Search and writing<br><sub><a href="https://arxiv.org/abs/2504.21776">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/webthinker/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/webthinker/draw.py">Python</a> · <a href="assets/rebuilt/webthinker.png">PNG</a> · <a href="examples/webthinker/#standalone-template">Standalone template</a> · <a href="assets/ref/webthinker.webp">Original</a> · <a href="assets/rebuilt/webthinker.png">Layer rebuild</a></sub></p>

<a id="pair-trustvau"></a>

<p align="center"><a href="examples/trustvau/"><picture><source media="(max-width: 700px)" srcset="assets/pairs/trustvau-en-stacked.webp"><img src="assets/pairs/trustvau-en.webp" width="100%" alt="TrustVAU · Fig. 1 — Paper original / trustvau · Layer rebuild"></picture></a><br><strong><a href="examples/trustvau/">TrustVAU · Fig. 1</a></strong> · Event matching<br><sub><a href="https://openreview.net/forum?id=7waVdY1WmW">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/trustvau/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/trustvau/draw.py">Python</a> · <a href="assets/rebuilt/trustvau.png">PNG</a> · <a href="examples/trustvau/#standalone-template">Standalone template</a> · <a href="assets/ref/trustvau.webp">Original</a> · <a href="assets/rebuilt/trustvau.png">Layer rebuild</a></sub><br><img src="assets/rebuilt/trustvau.svg" alt="#2fc0b4 #ee939e #7cdfd6 #fde694 #d3f4f1" title="#2fc0b4 #ee939e #7cdfd6 #fde694 #d3f4f1" width="134"></p>

<a id="cite"></a>

---

Each example credits its source in the folder. Cite the original paper when you build on its work.

<p align="center">
  <a href="docs/reproduction.md"><strong>Verification&nbsp;notes</strong></a> &nbsp;·&nbsp; <a href="icons/NOTICE.md"><strong>Icon&nbsp;credits</strong></a> &nbsp;·&nbsp; <a href="https://github.com/wuyoscar/GPT-Image2-Skill"><strong>GPT&nbsp;Image&nbsp;Skill</strong></a> &nbsp;·&nbsp; <a href="#top"><strong>Back&nbsp;to&nbsp;top</strong></a>
</p>
