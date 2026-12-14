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

[![Paper originals on the left and code outputs on the right. Open the comparison PDF.](assets/thumb/overview.webp)](assets/overview.webp)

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

**76 transparent vector icons for 40 brands** from [Lobe Icons](icons/NOTICE.md). The checker pattern marks transparency. Select an icon for its SVG; each cell links the matching PDF for LaTeX. The create skill includes the full set offline.

<table>
<tr>
<td align="center" width="16%"><a href="icons/svg/openai.svg"><img src="icons/tiles/openai.svg" width="64" alt="OpenAI mono"></a><br><sub><b>OpenAI</b> · mono<br><a href="icons/svg/openai.svg">SVG</a> · <a href="icons/pdf/openai.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/claude-color.svg"><img src="icons/tiles/claude-color.svg" width="64" alt="Claude color"></a><br><sub><b>Claude</b> · color<br><a href="icons/svg/claude-color.svg">SVG</a> · <a href="icons/pdf/claude-color.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/claude.svg"><img src="icons/tiles/claude.svg" width="64" alt="Claude mono"></a><br><sub><b>Claude</b> · mono<br><a href="icons/svg/claude.svg">SVG</a> · <a href="icons/pdf/claude.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/gemini-color.svg"><img src="icons/tiles/gemini-color.svg" width="64" alt="Gemini color"></a><br><sub><b>Gemini</b> · color<br><a href="icons/svg/gemini-color.svg">SVG</a> · <a href="icons/pdf/gemini-color.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/gemini.svg"><img src="icons/tiles/gemini.svg" width="64" alt="Gemini mono"></a><br><sub><b>Gemini</b> · mono<br><a href="icons/svg/gemini.svg">SVG</a> · <a href="icons/pdf/gemini.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/deepseek-color.svg"><img src="icons/tiles/deepseek-color.svg" width="64" alt="DeepSeek color"></a><br><sub><b>DeepSeek</b> · color<br><a href="icons/svg/deepseek-color.svg">SVG</a> · <a href="icons/pdf/deepseek-color.pdf">PDF</a></sub></td>
</tr>
<tr>
<td align="center" width="16%"><a href="icons/svg/deepseek.svg"><img src="icons/tiles/deepseek.svg" width="64" alt="DeepSeek mono"></a><br><sub><b>DeepSeek</b> · mono<br><a href="icons/svg/deepseek.svg">SVG</a> · <a href="icons/pdf/deepseek.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/anthropic.svg"><img src="icons/tiles/anthropic.svg" width="64" alt="Anthropic mono"></a><br><sub><b>Anthropic</b> · mono<br><a href="icons/svg/anthropic.svg">SVG</a> · <a href="icons/pdf/anthropic.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/qwen-color.svg"><img src="icons/tiles/qwen-color.svg" width="64" alt="Qwen color"></a><br><sub><b>Qwen</b> · color<br><a href="icons/svg/qwen-color.svg">SVG</a> · <a href="icons/pdf/qwen-color.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/qwen.svg"><img src="icons/tiles/qwen.svg" width="64" alt="Qwen mono"></a><br><sub><b>Qwen</b> · mono<br><a href="icons/svg/qwen.svg">SVG</a> · <a href="icons/pdf/qwen.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/kimi-color.svg"><img src="icons/tiles/kimi-color.svg" width="64" alt="Kimi color"></a><br><sub><b>Kimi</b> · color<br><a href="icons/svg/kimi-color.svg">SVG</a> · <a href="icons/pdf/kimi-color.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/kimi.svg"><img src="icons/tiles/kimi.svg" width="64" alt="Kimi mono"></a><br><sub><b>Kimi</b> · mono<br><a href="icons/svg/kimi.svg">SVG</a> · <a href="icons/pdf/kimi.pdf">PDF</a></sub></td>
</tr>
<tr>
<td align="center" width="16%"><a href="icons/svg/grok.svg"><img src="icons/tiles/grok.svg" width="64" alt="Grok mono"></a><br><sub><b>Grok</b> · mono<br><a href="icons/svg/grok.svg">SVG</a> · <a href="icons/pdf/grok.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/google-color.svg"><img src="icons/tiles/google-color.svg" width="64" alt="Google color"></a><br><sub><b>Google</b> · color<br><a href="icons/svg/google-color.svg">SVG</a> · <a href="icons/pdf/google-color.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/google.svg"><img src="icons/tiles/google.svg" width="64" alt="Google mono"></a><br><sub><b>Google</b> · mono<br><a href="icons/svg/google.svg">SVG</a> · <a href="icons/pdf/google.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/meta-color.svg"><img src="icons/tiles/meta-color.svg" width="64" alt="Meta color"></a><br><sub><b>Meta</b> · color<br><a href="icons/svg/meta-color.svg">SVG</a> · <a href="icons/pdf/meta-color.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/meta.svg"><img src="icons/tiles/meta.svg" width="64" alt="Meta mono"></a><br><sub><b>Meta</b> · mono<br><a href="icons/svg/meta.svg">SVG</a> · <a href="icons/pdf/meta.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/mistral-color.svg"><img src="icons/tiles/mistral-color.svg" width="64" alt="Mistral color"></a><br><sub><b>Mistral</b> · color<br><a href="icons/svg/mistral-color.svg">SVG</a> · <a href="icons/pdf/mistral-color.pdf">PDF</a></sub></td>
</tr>
<tr>
<td align="center" width="16%"><a href="icons/svg/mistral.svg"><img src="icons/tiles/mistral.svg" width="64" alt="Mistral mono"></a><br><sub><b>Mistral</b> · mono<br><a href="icons/svg/mistral.svg">SVG</a> · <a href="icons/pdf/mistral.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/xai.svg"><img src="icons/tiles/xai.svg" width="64" alt="xAI mono"></a><br><sub><b>xAI</b> · mono<br><a href="icons/svg/xai.svg">SVG</a> · <a href="icons/pdf/xai.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/cohere-color.svg"><img src="icons/tiles/cohere-color.svg" width="64" alt="Cohere color"></a><br><sub><b>Cohere</b> · color<br><a href="icons/svg/cohere-color.svg">SVG</a> · <a href="icons/pdf/cohere-color.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/cohere.svg"><img src="icons/tiles/cohere.svg" width="64" alt="Cohere mono"></a><br><sub><b>Cohere</b> · mono<br><a href="icons/svg/cohere.svg">SVG</a> · <a href="icons/pdf/cohere.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/copilot-color.svg"><img src="icons/tiles/copilot-color.svg" width="64" alt="Copilot color"></a><br><sub><b>Copilot</b> · color<br><a href="icons/svg/copilot-color.svg">SVG</a> · <a href="icons/pdf/copilot-color.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/copilot.svg"><img src="icons/tiles/copilot.svg" width="64" alt="Copilot mono"></a><br><sub><b>Copilot</b> · mono<br><a href="icons/svg/copilot.svg">SVG</a> · <a href="icons/pdf/copilot.pdf">PDF</a></sub></td>
</tr>
<tr>
<td align="center" width="16%"><a href="icons/svg/perplexity-color.svg"><img src="icons/tiles/perplexity-color.svg" width="64" alt="Perplexity color"></a><br><sub><b>Perplexity</b> · color<br><a href="icons/svg/perplexity-color.svg">SVG</a> · <a href="icons/pdf/perplexity-color.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/perplexity.svg"><img src="icons/tiles/perplexity.svg" width="64" alt="Perplexity mono"></a><br><sub><b>Perplexity</b> · mono<br><a href="icons/svg/perplexity.svg">SVG</a> · <a href="icons/pdf/perplexity.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/huggingface-color.svg"><img src="icons/tiles/huggingface-color.svg" width="64" alt="Hugging Face color"></a><br><sub><b>Hugging Face</b> · color<br><a href="icons/svg/huggingface-color.svg">SVG</a> · <a href="icons/pdf/huggingface-color.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/huggingface.svg"><img src="icons/tiles/huggingface.svg" width="64" alt="Hugging Face mono"></a><br><sub><b>Hugging Face</b> · mono<br><a href="icons/svg/huggingface.svg">SVG</a> · <a href="icons/pdf/huggingface.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/alibaba-color.svg"><img src="icons/tiles/alibaba-color.svg" width="64" alt="Alibaba color"></a><br><sub><b>Alibaba</b> · color<br><a href="icons/svg/alibaba-color.svg">SVG</a> · <a href="icons/pdf/alibaba-color.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/alibaba.svg"><img src="icons/tiles/alibaba.svg" width="64" alt="Alibaba mono"></a><br><sub><b>Alibaba</b> · mono<br><a href="icons/svg/alibaba.svg">SVG</a> · <a href="icons/pdf/alibaba.pdf">PDF</a></sub></td>
</tr>
<tr>
<td align="center" width="16%"><a href="icons/svg/apple.svg"><img src="icons/tiles/apple.svg" width="64" alt="Apple mono"></a><br><sub><b>Apple</b> · mono<br><a href="icons/svg/apple.svg">SVG</a> · <a href="icons/pdf/apple.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/azureai-color.svg"><img src="icons/tiles/azureai-color.svg" width="64" alt="Azure AI color"></a><br><sub><b>Azure AI</b> · color<br><a href="icons/svg/azureai-color.svg">SVG</a> · <a href="icons/pdf/azureai-color.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/azureai.svg"><img src="icons/tiles/azureai.svg" width="64" alt="Azure AI mono"></a><br><sub><b>Azure AI</b> · mono<br><a href="icons/svg/azureai.svg">SVG</a> · <a href="icons/pdf/azureai.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/baichuan-color.svg"><img src="icons/tiles/baichuan-color.svg" width="64" alt="Baichuan color"></a><br><sub><b>Baichuan</b> · color<br><a href="icons/svg/baichuan-color.svg">SVG</a> · <a href="icons/pdf/baichuan-color.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/baichuan.svg"><img src="icons/tiles/baichuan.svg" width="64" alt="Baichuan mono"></a><br><sub><b>Baichuan</b> · mono<br><a href="icons/svg/baichuan.svg">SVG</a> · <a href="icons/pdf/baichuan.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/baidu-color.svg"><img src="icons/tiles/baidu-color.svg" width="64" alt="Baidu color"></a><br><sub><b>Baidu</b> · color<br><a href="icons/svg/baidu-color.svg">SVG</a> · <a href="icons/pdf/baidu-color.pdf">PDF</a></sub></td>
</tr>
<tr>
<td align="center" width="16%"><a href="icons/svg/baidu.svg"><img src="icons/tiles/baidu.svg" width="64" alt="Baidu mono"></a><br><sub><b>Baidu</b> · mono<br><a href="icons/svg/baidu.svg">SVG</a> · <a href="icons/pdf/baidu.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/bedrock-color.svg"><img src="icons/tiles/bedrock-color.svg" width="64" alt="Bedrock color"></a><br><sub><b>Bedrock</b> · color<br><a href="icons/svg/bedrock-color.svg">SVG</a> · <a href="icons/pdf/bedrock-color.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/bedrock.svg"><img src="icons/tiles/bedrock.svg" width="64" alt="Bedrock mono"></a><br><sub><b>Bedrock</b> · mono<br><a href="icons/svg/bedrock.svg">SVG</a> · <a href="icons/pdf/bedrock.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/bytedance-color.svg"><img src="icons/tiles/bytedance-color.svg" width="64" alt="ByteDance color"></a><br><sub><b>ByteDance</b> · color<br><a href="icons/svg/bytedance-color.svg">SVG</a> · <a href="icons/pdf/bytedance-color.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/bytedance.svg"><img src="icons/tiles/bytedance.svg" width="64" alt="ByteDance mono"></a><br><sub><b>ByteDance</b> · mono<br><a href="icons/svg/bytedance.svg">SVG</a> · <a href="icons/pdf/bytedance.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/chatglm-color.svg"><img src="icons/tiles/chatglm-color.svg" width="64" alt="ChatGLM color"></a><br><sub><b>ChatGLM</b> · color<br><a href="icons/svg/chatglm-color.svg">SVG</a> · <a href="icons/pdf/chatglm-color.pdf">PDF</a></sub></td>
</tr>
<tr>
<td align="center" width="16%"><a href="icons/svg/chatglm.svg"><img src="icons/tiles/chatglm.svg" width="64" alt="ChatGLM mono"></a><br><sub><b>ChatGLM</b> · mono<br><a href="icons/svg/chatglm.svg">SVG</a> · <a href="icons/pdf/chatglm.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/doubao-color.svg"><img src="icons/tiles/doubao-color.svg" width="64" alt="Doubao color"></a><br><sub><b>Doubao</b> · color<br><a href="icons/svg/doubao-color.svg">SVG</a> · <a href="icons/pdf/doubao-color.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/doubao.svg"><img src="icons/tiles/doubao.svg" width="64" alt="Doubao mono"></a><br><sub><b>Doubao</b> · mono<br><a href="icons/svg/doubao.svg">SVG</a> · <a href="icons/pdf/doubao.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/gemma-color.svg"><img src="icons/tiles/gemma-color.svg" width="64" alt="Gemma color"></a><br><sub><b>Gemma</b> · color<br><a href="icons/svg/gemma-color.svg">SVG</a> · <a href="icons/pdf/gemma-color.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/gemma.svg"><img src="icons/tiles/gemma.svg" width="64" alt="Gemma mono"></a><br><sub><b>Gemma</b> · mono<br><a href="icons/svg/gemma.svg">SVG</a> · <a href="icons/pdf/gemma.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/hunyuan-color.svg"><img src="icons/tiles/hunyuan-color.svg" width="64" alt="Hunyuan color"></a><br><sub><b>Hunyuan</b> · color<br><a href="icons/svg/hunyuan-color.svg">SVG</a> · <a href="icons/pdf/hunyuan-color.pdf">PDF</a></sub></td>
</tr>
<tr>
<td align="center" width="16%"><a href="icons/svg/hunyuan.svg"><img src="icons/tiles/hunyuan.svg" width="64" alt="Hunyuan mono"></a><br><sub><b>Hunyuan</b> · mono<br><a href="icons/svg/hunyuan.svg">SVG</a> · <a href="icons/pdf/hunyuan.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/iflytekcloud-color.svg"><img src="icons/tiles/iflytekcloud-color.svg" width="64" alt="iFLYTEK Cloud color"></a><br><sub><b>iFLYTEK Cloud</b> · color<br><a href="icons/svg/iflytekcloud-color.svg">SVG</a> · <a href="icons/pdf/iflytekcloud-color.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/iflytekcloud.svg"><img src="icons/tiles/iflytekcloud.svg" width="64" alt="iFLYTEK Cloud mono"></a><br><sub><b>iFLYTEK Cloud</b> · mono<br><a href="icons/svg/iflytekcloud.svg">SVG</a> · <a href="icons/pdf/iflytekcloud.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/metaai-color.svg"><img src="icons/tiles/metaai-color.svg" width="64" alt="Meta AI color"></a><br><sub><b>Meta AI</b> · color<br><a href="icons/svg/metaai-color.svg">SVG</a> · <a href="icons/pdf/metaai-color.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/metaai.svg"><img src="icons/tiles/metaai.svg" width="64" alt="Meta AI mono"></a><br><sub><b>Meta AI</b> · mono<br><a href="icons/svg/metaai.svg">SVG</a> · <a href="icons/pdf/metaai.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/microsoft-color.svg"><img src="icons/tiles/microsoft-color.svg" width="64" alt="Microsoft color"></a><br><sub><b>Microsoft</b> · color<br><a href="icons/svg/microsoft-color.svg">SVG</a> · <a href="icons/pdf/microsoft-color.pdf">PDF</a></sub></td>
</tr>
<tr>
<td align="center" width="16%"><a href="icons/svg/microsoft.svg"><img src="icons/tiles/microsoft.svg" width="64" alt="Microsoft mono"></a><br><sub><b>Microsoft</b> · mono<br><a href="icons/svg/microsoft.svg">SVG</a> · <a href="icons/pdf/microsoft.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/midjourney.svg"><img src="icons/tiles/midjourney.svg" width="64" alt="Midjourney mono"></a><br><sub><b>Midjourney</b> · mono<br><a href="icons/svg/midjourney.svg">SVG</a> · <a href="icons/pdf/midjourney.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/minimax-color.svg"><img src="icons/tiles/minimax-color.svg" width="64" alt="MiniMax color"></a><br><sub><b>MiniMax</b> · color<br><a href="icons/svg/minimax-color.svg">SVG</a> · <a href="icons/pdf/minimax-color.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/minimax.svg"><img src="icons/tiles/minimax.svg" width="64" alt="MiniMax mono"></a><br><sub><b>MiniMax</b> · mono<br><a href="icons/svg/minimax.svg">SVG</a> · <a href="icons/pdf/minimax.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/moonshot.svg"><img src="icons/tiles/moonshot.svg" width="64" alt="Moonshot AI mono"></a><br><sub><b>Moonshot AI</b> · mono<br><a href="icons/svg/moonshot.svg">SVG</a> · <a href="icons/pdf/moonshot.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/nvidia-color.svg"><img src="icons/tiles/nvidia-color.svg" width="64" alt="NVIDIA color"></a><br><sub><b>NVIDIA</b> · color<br><a href="icons/svg/nvidia-color.svg">SVG</a> · <a href="icons/pdf/nvidia-color.pdf">PDF</a></sub></td>
</tr>
<tr>
<td align="center" width="16%"><a href="icons/svg/nvidia.svg"><img src="icons/tiles/nvidia.svg" width="64" alt="NVIDIA mono"></a><br><sub><b>NVIDIA</b> · mono<br><a href="icons/svg/nvidia.svg">SVG</a> · <a href="icons/pdf/nvidia.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/spark-color.svg"><img src="icons/tiles/spark-color.svg" width="64" alt="Spark color"></a><br><sub><b>Spark</b> · color<br><a href="icons/svg/spark-color.svg">SVG</a> · <a href="icons/pdf/spark-color.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/spark.svg"><img src="icons/tiles/spark.svg" width="64" alt="Spark mono"></a><br><sub><b>Spark</b> · mono<br><a href="icons/svg/spark.svg">SVG</a> · <a href="icons/pdf/spark.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/stability-color.svg"><img src="icons/tiles/stability-color.svg" width="64" alt="Stability color"></a><br><sub><b>Stability</b> · color<br><a href="icons/svg/stability-color.svg">SVG</a> · <a href="icons/pdf/stability-color.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/stability.svg"><img src="icons/tiles/stability.svg" width="64" alt="Stability mono"></a><br><sub><b>Stability</b> · mono<br><a href="icons/svg/stability.svg">SVG</a> · <a href="icons/pdf/stability.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/stepfun-color.svg"><img src="icons/tiles/stepfun-color.svg" width="64" alt="StepFun color"></a><br><sub><b>StepFun</b> · color<br><a href="icons/svg/stepfun-color.svg">SVG</a> · <a href="icons/pdf/stepfun-color.pdf">PDF</a></sub></td>
</tr>
<tr>
<td align="center" width="16%"><a href="icons/svg/stepfun.svg"><img src="icons/tiles/stepfun.svg" width="64" alt="StepFun mono"></a><br><sub><b>StepFun</b> · mono<br><a href="icons/svg/stepfun.svg">SVG</a> · <a href="icons/pdf/stepfun.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/tencent-color.svg"><img src="icons/tiles/tencent-color.svg" width="64" alt="Tencent color"></a><br><sub><b>Tencent</b> · color<br><a href="icons/svg/tencent-color.svg">SVG</a> · <a href="icons/pdf/tencent-color.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/tencent.svg"><img src="icons/tiles/tencent.svg" width="64" alt="Tencent mono"></a><br><sub><b>Tencent</b> · mono<br><a href="icons/svg/tencent.svg">SVG</a> · <a href="icons/pdf/tencent.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/yi-color.svg"><img src="icons/tiles/yi-color.svg" width="64" alt="Yi color"></a><br><sub><b>Yi</b> · color<br><a href="icons/svg/yi-color.svg">SVG</a> · <a href="icons/pdf/yi-color.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/yi.svg"><img src="icons/tiles/yi.svg" width="64" alt="Yi mono"></a><br><sub><b>Yi</b> · mono<br><a href="icons/svg/yi.svg">SVG</a> · <a href="icons/pdf/yi.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/zhipu-color.svg"><img src="icons/tiles/zhipu-color.svg" width="64" alt="Zhipu color"></a><br><sub><b>Zhipu</b> · color<br><a href="icons/svg/zhipu-color.svg">SVG</a> · <a href="icons/pdf/zhipu-color.pdf">PDF</a></sub></td>
</tr>
<tr>
<td align="center" width="16%"><a href="icons/svg/zhipu.svg"><img src="icons/tiles/zhipu.svg" width="64" alt="Zhipu mono"></a><br><sub><b>Zhipu</b> · mono<br><a href="icons/svg/zhipu.svg">SVG</a> · <a href="icons/pdf/zhipu.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/openai-text.svg"><img src="icons/tiles/openai-text.svg" width="64" alt="OpenAI wordmark"></a><br><sub><b>OpenAI</b> · wordmark<br><a href="icons/svg/openai-text.svg">SVG</a> · <a href="icons/pdf/openai-text.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/anthropic-text.svg"><img src="icons/tiles/anthropic-text.svg" width="64" alt="Anthropic wordmark"></a><br><sub><b>Anthropic</b> · wordmark<br><a href="icons/svg/anthropic-text.svg">SVG</a> · <a href="icons/pdf/anthropic-text.pdf">PDF</a></sub></td>
<td align="center" width="16%"><a href="icons/svg/xai-text.svg"><img src="icons/tiles/xai-text.svg" width="64" alt="xAI wordmark"></a><br><sub><b>xAI</b> · wordmark<br><a href="icons/svg/xai-text.svg">SVG</a> · <a href="icons/pdf/xai-text.pdf">PDF</a></sub></td>
</tr>
</table>

<p align="center">
  <a href="icons/atlas.pdf"><strong>Icon&nbsp;sheet&nbsp;PDF</strong></a> &nbsp;·&nbsp; <a href="skills/code2fig-create/assets/icons.zip"><strong>Download&nbsp;ZIP</strong></a> &nbsp;·&nbsp; <a href="icons/NOTICE.md"><strong>Credits</strong></a>
</p>

<a id="colors"></a>

## Colours

Palettes taken from figures in the gallery, five colours each, in the order the figure uses them. Select a card to open its example; all values are in [JSON](assets/colors/palettes.json). Ask the create skill to “draw a three-stage pipeline with the LITMUS palette.”

<p align="center">
<a href="examples/browsergym/"><img src="assets/colors/browsergym.svg" width="420" alt="BrowserGym palette: #337E78 #66A7C1 #CBE1EA #FAF1D2 #F0D67C"></a>
<a href="examples/saver/"><img src="assets/colors/saver.svg" width="420" alt="SAVER palette: #247AAB #198672 #C08927 #B55080 #7554A0"></a>
<a href="examples/pearl-tokens/"><img src="assets/colors/pearl-tokens.svg" width="420" alt="PEARL palette: #3D69C2 #839FD8 #D4DEF2 #DFA499 #C55D48"></a>
<a href="examples/airbench/"><img src="assets/colors/airbench.svg" width="420" alt="AIR-Bench palette: #7297CA #A8BFDE #C8D6EA #F9D6C1 #EF9761"></a>
<a href="examples/litmus/"><img src="assets/colors/litmus.svg" width="420" alt="LITMUS palette: #52759B #83AC67 #F3BE40 #C05A56 #B598C3"></a>
<a href="examples/internagent/"><img src="assets/colors/internagent.svg" width="420" alt="InternAgent palette: #2F6DB5 #9FD2E8 #CFCFEF #F0A8B8 #F7D07A"></a>
<a href="examples/cell-synergy/"><img src="assets/colors/cell-synergy.svg" width="420" alt="Cell synergy palette: #4C72B0 #7FC6C3 #B8C6A3 #E1B955 #C97A7A"></a>
<a href="examples/deepagent/"><img src="assets/colors/deepagent.svg" width="420" alt="DeepAgent palette: #0B3D91 #794B9B #C1A9D5 #A9D18E #548235"></a>
<a href="examples/energy/"><img src="assets/colors/energy.svg" width="420" alt="Energy palette: #5C869F #A2BAC8 #EAEFF2 #D9B3AC #BC796D"></a>
<a href="examples/textgrad/"><img src="assets/colors/textgrad.svg" width="420" alt="TextGrad palette: #374E9D #B5D3EA #006D39 #E62472 #900F1D"></a>
<a href="examples/safepro-stages/"><img src="assets/colors/safepro-stages.svg" width="420" alt="SAFE-PRO palette: #3A9555 #A2CB7B #F8E39E #E6B074 #CA4541"></a>
<a href="examples/matinvent/"><img src="assets/colors/matinvent.svg" width="420" alt="MatInvent palette: #0D0887 #7E03A8 #CC4778 #F89540 #F0F921"></a>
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
<td align="center" valign="middle"><a href="assets/ref/metagpt-sop.webp"><img src="assets/thumb/ref/metagpt-sop.webp" loading="lazy" width="100%" alt="MetaGPT · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/metagpt-sop.webp"><img src="assets/thumb/metagpt-sop.webp" loading="lazy" width="100%" alt="MetaGPT · Fig. 1 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/metagpt-sop/">MetaGPT · Fig. 1</a></strong> · Agents collaborating along a developing SOP<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/metagpt-sop/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2308.00352">Paper</a> · <a href="examples/metagpt-sop/draw.py">Python</a> · <a href="examples/metagpt-sop/figure.svg">SVG</a> · <a href="examples/metagpt-sop/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-metagpt-roles"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/metagpt-roles.webp"><img src="assets/thumb/ref/metagpt-roles.webp" loading="lazy" width="100%" alt="MetaGPT · Fig. 3 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/metagpt-roles.webp"><img src="assets/thumb/metagpt-roles.webp" loading="lazy" width="100%" alt="MetaGPT · Fig. 3 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/metagpt-roles/">MetaGPT · Fig. 3</a></strong> · Role outputs of a 2048 game run<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/metagpt-roles/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2308.00352">Paper</a> · <a href="examples/metagpt-roles/draw.py">Python</a> · <a href="examples/metagpt-roles/figure.svg">SVG</a> · <a href="examples/metagpt-roles/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-swe-agent"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/swe-agent.webp"><img src="assets/thumb/ref/swe-agent.webp" loading="lazy" width="100%" alt="SWE-agent · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/swe-agent.png"><img src="assets/thumb/rebuilt/swe-agent.webp" loading="lazy" width="100%" alt="SWE-agent · Fig. 1 — Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/swe-agent/">SWE-agent · Fig. 1</a></strong> · Agent-computer interface between an LM agent and a computer<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/swe-agent/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2405.15793">Paper</a> · <a href="examples/swe-agent/draw.py">Python</a> · <a href="assets/rebuilt/swe-agent.png">PNG</a> · <a href="examples/swe-agent/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-deepagent"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/deepagent.webp"><img src="assets/thumb/ref/deepagent.webp" loading="lazy" width="100%" alt="DeepAgent · Fig. 3 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/deepagent.png"><img src="assets/thumb/rebuilt/deepagent.webp" loading="lazy" width="100%" alt="DeepAgent · Fig. 3 — Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/deepagent/">DeepAgent · Fig. 3</a></strong> · Framework with memory folding and ToolPO training<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/deepagent/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2510.21618">Paper</a> · <a href="examples/deepagent/draw.py">Python</a> · <a href="assets/rebuilt/deepagent.png">PNG</a> · <a href="examples/deepagent/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-internagent"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/internagent.webp"><img src="assets/thumb/ref/internagent.webp" loading="lazy" width="100%" alt="InternAgent · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/internagent.png"><img src="assets/thumb/rebuilt/internagent.webp" loading="lazy" width="100%" alt="InternAgent · Fig. 2 — Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/internagent/">InternAgent · Fig. 2</a></strong> · Three capabilities of the closed-loop scientist agent<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/internagent/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2505.16938">Paper</a> · <a href="examples/internagent/draw.py">Python</a> · <a href="assets/rebuilt/internagent.png">PNG</a> · <a href="examples/internagent/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-internagent-1.5"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/internagent-1.5.webp"><img src="assets/thumb/ref/internagent-1.5.webp" loading="lazy" width="100%" alt="InternAgent-1.5 · Fig. 3 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/internagent-1.5.png"><img src="assets/thumb/rebuilt/internagent-1.5.webp" loading="lazy" width="100%" alt="InternAgent-1.5 · Fig. 3 — Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/internagent-1.5/">InternAgent-1.5 · Fig. 3</a></strong> · Generation, Verification and Evolution subsystems<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/internagent-1.5/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2602.08990">Paper</a> · <a href="examples/internagent-1.5/draw.py">Python</a> · <a href="assets/rebuilt/internagent-1.5.png">PNG</a> · <a href="examples/internagent-1.5/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-isc-framework"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/isc-framework.webp"><img src="assets/thumb/ref/isc-framework.webp" loading="lazy" width="100%" alt="ISC · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/isc-framework.png"><img src="assets/thumb/rebuilt/isc-framework.webp" loading="lazy" width="100%" alt="isc-framework · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/isc-framework/">ISC · Fig. 2</a></strong> · Agent workspaces<br><sub><a href="https://arxiv.org/pdf/2603.23509v2#page=3">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/isc-framework/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/isc-framework/draw.py">Python</a> · <a href="assets/rebuilt/isc-framework.png">PNG</a> · <a href="examples/isc-framework/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-isc-agents"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/isc-agents.webp"><img src="assets/thumb/ref/isc-agents.webp" loading="lazy" width="100%" alt="ISC · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/isc-agents.png"><img src="assets/thumb/rebuilt/isc-agents.webp" loading="lazy" width="100%" alt="isc-agents · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/isc-agents/">ISC · Fig. 1</a></strong> · Chat and file edits<br><sub><a href="https://arxiv.org/pdf/2603.23509v2#page=2">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/isc-agents/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/isc-agents/draw.py">Python</a> · <a href="assets/rebuilt/isc-agents.png">PNG</a> · <a href="examples/isc-agents/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-agentoccam"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/agentoccam.webp"><img src="assets/thumb/ref/agentoccam.webp" loading="lazy" width="100%" alt="AgentOccam · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/agentoccam.png"><img src="assets/thumb/rebuilt/agentoccam.webp" loading="lazy" width="100%" alt="agentoccam · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/agentoccam/">AgentOccam · Fig. 1</a></strong> · Action alignment<br><sub><a href="https://arxiv.org/abs/2410.13825">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/agentoccam/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/agentoccam/draw.py">Python</a> · <a href="assets/rebuilt/agentoccam.png">PNG</a> · <a href="examples/agentoccam/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-cua-lite"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/cua-lite.webp"><img src="assets/thumb/ref/cua-lite.webp" loading="lazy" width="100%" alt="CUA-Lite · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/cua-lite.png"><img src="assets/thumb/rebuilt/cua-lite.webp" loading="lazy" width="100%" alt="cua-lite · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/cua-lite/">CUA-Lite · Fig. 1</a></strong> · Interaction traces<br><sub><a href="https://arxiv.org/abs/2610.26071v1">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/cua-lite/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/cua-lite/draw.py">Python</a> · <a href="assets/rebuilt/cua-lite.png">PNG</a> · <a href="examples/cua-lite/#standalone-template">Standalone template</a></sub></td></tr>
</table>

### Benchmarks and data pipelines

<a id="pair-multitrust"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/multitrust.webp"><img src="assets/thumb/ref/multitrust.webp" loading="lazy" width="100%" alt="MultiTrust · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/multitrust.png"><img src="assets/thumb/rebuilt/multitrust.webp" loading="lazy" width="100%" alt="MultiTrust · Fig. 1 — Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/multitrust/">MultiTrust · Fig. 1</a></strong> · Framework of the MultiTrust benchmark<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/multitrust/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2406.07057">Paper</a> · <a href="examples/multitrust/draw.py">Python</a> · <a href="assets/rebuilt/multitrust.png">PNG</a> · <a href="examples/multitrust/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-medmemorybench"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/medmemorybench.webp"><img src="assets/thumb/ref/medmemorybench.webp" loading="lazy" width="100%" alt="MedMemoryBench · Fig. 3 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/medmemorybench.png"><img src="assets/thumb/rebuilt/medmemorybench.webp" loading="lazy" width="100%" alt="MedMemoryBench · Fig. 3 — Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/medmemorybench/">MedMemoryBench · Fig. 3</a></strong> · Four-stage data construction pipeline<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/medmemorybench/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2605.11814">Paper</a> · <a href="examples/medmemorybench/draw.py">Python</a> · <a href="assets/rebuilt/medmemorybench.png">PNG</a> · <a href="examples/medmemorybench/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-stegomemory"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/stegomemory.webp"><img src="assets/thumb/ref/stegomemory.webp" loading="lazy" width="100%" alt="StegoMemory · Fig. 3 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/stegomemory.png"><img src="assets/thumb/rebuilt/stegomemory.webp" loading="lazy" width="100%" alt="StegoMemory · Fig. 3 — Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/stegomemory/">StegoMemory · Fig. 3</a></strong> · Attacks and benchmarks targeting agent memory<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/stegomemory/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2610.04589">Paper</a> · <a href="examples/stegomemory/draw.py">Python</a> · <a href="assets/rebuilt/stegomemory.png">PNG</a> · <a href="examples/stegomemory/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-litmus"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/litmus.webp"><img src="assets/thumb/ref/litmus.webp" loading="lazy" width="100%" alt="LITMUS · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/litmus.png"><img src="assets/thumb/rebuilt/litmus.webp" loading="lazy" width="100%" alt="litmus · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/litmus/">LITMUS · Fig. 2</a></strong> · Dataset structure<br><sub><a href="https://arxiv.org/abs/2605.10779">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/litmus/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/litmus/draw.py">Python</a> · <a href="assets/rebuilt/litmus.png">PNG</a> · <a href="examples/litmus/#standalone-template">Standalone template</a></sub><br><img src="assets/rebuilt/litmus.svg" alt="#cc5652 #f2d624 #a0c18e #b597c3 #e8dac4" title="#cc5652 #f2d624 #a0c18e #b597c3 #e8dac4" width="134"></td></tr>
</table>

<a id="pair-safepro-stages"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/safepro-stages.webp"><img src="assets/thumb/ref/safepro-stages.webp" loading="lazy" width="100%" alt="SAFE-PRO · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/safepro-stages.webp"><img src="assets/thumb/safepro-stages.webp" loading="lazy" width="100%" alt="SAFE-PRO · Fig. 2 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/safepro-stages/">SAFE-PRO · Fig. 2</a></strong> · Six-stage pipeline<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/safepro-stages/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2610.22068">Paper</a> · <a href="examples/safepro-stages/draw.py">Python</a> · <a href="examples/safepro-stages/figure.svg">SVG</a> · <a href="examples/safepro-stages/figure.pdf">PDF</a></sub></td></tr>
</table>

### Tables

<a id="pair-vsi-bench"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/vsi-bench.webp"><img src="assets/thumb/ref/vsi-bench.webp" loading="lazy" width="100%" alt="VSI-Bench · Table 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/vsi-bench.png"><img src="assets/thumb/rebuilt/vsi-bench.webp" loading="lazy" width="100%" alt="VSI-Bench · Table 1 — Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/vsi-bench/">VSI-Bench · Table 1</a></strong> · Evaluation results with radar chart<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/vsi-bench/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2412.14171">Paper</a> · <a href="examples/vsi-bench/draw.py">Python</a> · <a href="assets/rebuilt/vsi-bench.png">PNG</a> · <a href="examples/vsi-bench/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-supergpqa"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/supergpqa.webp"><img src="assets/thumb/ref/supergpqa.webp" loading="lazy" width="100%" alt="SuperGPQA · Table 14 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/supergpqa.png"><img src="assets/thumb/rebuilt/supergpqa.webp" loading="lazy" width="100%" alt="SuperGPQA · Table 14 — Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/supergpqa/">SuperGPQA · Table 14</a></strong> · Top five models per subfield<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/supergpqa/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2502.14739">Paper</a> · <a href="examples/supergpqa/draw.py">Python</a> · <a href="assets/rebuilt/supergpqa.png">PNG</a> · <a href="examples/supergpqa/#standalone-template">Standalone template</a></sub></td></tr>
</table>

### Multi-panel science figures

<a id="pair-scamper"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/scamper.webp"><img src="assets/thumb/ref/scamper.webp" loading="lazy" width="100%" alt="SCAMPER · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/scamper.png"><img src="assets/thumb/rebuilt/scamper.webp" loading="lazy" width="100%" alt="SCAMPER · Fig. 1 — Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/scamper/">SCAMPER · Fig. 1</a></strong> · Four training stages<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/scamper/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2610.27279">Paper</a> · <a href="examples/scamper/draw.py">Python</a> · <a href="assets/rebuilt/scamper.png">PNG</a> · <a href="examples/scamper/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-matinvent"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/matinvent.webp"><img src="assets/thumb/ref/matinvent.webp" loading="lazy" width="100%" alt="MatInvent · Fig. 4 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/matinvent.png"><img src="assets/thumb/rebuilt/matinvent.webp" loading="lazy" width="100%" alt="MatInvent · Fig. 4 — Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/matinvent/">MatInvent · Fig. 4</a></strong> · Magnet design: target distribution, progress, examples<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/matinvent/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://www.nature.com/articles/s42256-026-01334-5">Paper</a> · <a href="examples/matinvent/draw.py">Python</a> · <a href="assets/rebuilt/matinvent.png">PNG</a> · <a href="examples/matinvent/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-cell-synergy"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/cell-synergy.webp"><img src="assets/thumb/ref/cell-synergy.webp" loading="lazy" width="100%" alt="Cell synergy · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/cell-synergy.png"><img src="assets/thumb/rebuilt/cell-synergy.webp" loading="lazy" width="100%" alt="cell-synergy · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/cell-synergy/">Cell synergy · Fig. 1</a></strong> · Fusion in CFMs: pipeline, tasks, information decomposition<br><sub><a href="https://www.nature.com/articles/s42256-026-01328-3">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/cell-synergy/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/cell-synergy/draw.py">Python</a> · <a href="assets/rebuilt/cell-synergy.png">PNG</a> · <a href="examples/cell-synergy/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-textgrad"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/textgrad.webp"><img src="assets/thumb/ref/textgrad.webp" loading="lazy" width="100%" alt="TextGrad · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/textgrad.webp"><img src="assets/thumb/textgrad.webp" loading="lazy" width="100%" alt="TextGrad · Fig. 1 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/textgrad/">TextGrad · Fig. 1</a></strong> · Text gradients<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/textgrad/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://www.nature.com/articles/s41586-025-08661-4">Paper</a> · <a href="examples/textgrad/draw.py">Python</a> · <a href="examples/textgrad/figure.svg">SVG</a> · <a href="examples/textgrad/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-flow-grpo"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/flow-grpo.webp"><img src="assets/thumb/ref/flow-grpo.webp" loading="lazy" width="100%" alt="AgentFlow · Flow-GRPO · Fig. 4 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/flow-grpo.png"><img src="assets/thumb/rebuilt/flow-grpo.webp" loading="lazy" width="100%" alt="flow-grpo · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/flow-grpo/">AgentFlow · Flow-GRPO · Fig. 4</a></strong> · Grouped rollouts<br><sub><a href="https://arxiv.org/abs/2510.05592">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/flow-grpo/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/flow-grpo/draw.py">Python</a> · <a href="assets/rebuilt/flow-grpo.png">PNG</a> · <a href="examples/flow-grpo/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-safepro-loops"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/safepro-loops.webp"><img src="assets/thumb/ref/safepro-loops.webp" loading="lazy" width="100%" alt="SAFE-PRO · Fig. 4 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/safepro-loops.webp"><img src="assets/thumb/safepro-loops.webp" loading="lazy" width="100%" alt="SAFE-PRO · Fig. 4 — Code output"></a></td>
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
<td align="center" valign="middle"><a href="assets/ref/browsergym.webp"><img src="assets/thumb/ref/browsergym.webp" loading="lazy" width="100%" alt="BrowserGym · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/browsergym.png"><img src="assets/thumb/rebuilt/browsergym.webp" loading="lazy" width="100%" alt="browsergym · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/browsergym/">BrowserGym · Fig. 1</a></strong> · Browser layers<br><sub><a href="https://arxiv.org/abs/2412.05467">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/browsergym/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/browsergym/draw.py">Python</a> · <a href="assets/rebuilt/browsergym.png">PNG</a> · <a href="examples/browsergym/#standalone-template">Standalone template</a></sub><br><img src="assets/rebuilt/browsergym.svg" alt="#1cc13d #7e8e96 #ff5752 #fdb538 #d1e8f2" title="#1cc13d #7e8e96 #ff5752 #fdb538 #d1e8f2" width="134"></td></tr>
</table>

<a id="pair-pace"></a>

<p align="center"><a href="assets/pace.webp"><img src="assets/thumb/pace.webp" loading="lazy" width="78%" alt="PACE · Standalone template"></a></p>
<p align="center"><strong><a href="examples/pace/">PACE</a></strong> · Model editing<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/pace/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/pace/draw.py">Python</a> · <a href="examples/pace/figure.svg">SVG</a> · <a href="examples/pace/figure.pdf">PDF</a></sub></p>

<a id="pair-agentflow"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/agentflow.webp"><img src="assets/thumb/ref/agentflow.webp" loading="lazy" width="100%" alt="AgentFlow · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/agentflow.png"><img src="assets/thumb/rebuilt/agentflow.webp" loading="lazy" width="100%" alt="agentflow · Layer rebuild"></a></td>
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
<td align="center" valign="middle"><a href="assets/ref/blenderworld.webp"><img src="assets/thumb/ref/blenderworld.webp" loading="lazy" width="100%" alt="BlenderWorld · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/blenderworld.png"><img src="assets/thumb/rebuilt/blenderworld.webp" loading="lazy" width="100%" alt="blenderworld · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/blenderworld/">BlenderWorld · Fig. 1</a></strong> · Radial taxonomy<br><sub><a href="https://arxiv.org/abs/2610.23986">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/blenderworld/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/blenderworld/draw.py">Python</a> · <a href="assets/rebuilt/blenderworld.png">PNG</a> · <a href="examples/blenderworld/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-airbench"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/airbench.webp"><img src="assets/thumb/ref/airbench.webp" loading="lazy" width="100%" alt="AIR-Bench · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/airbench.png"><img src="assets/thumb/rebuilt/airbench.webp" loading="lazy" width="100%" alt="airbench · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/airbench/">AIR-Bench · Fig. 1</a></strong> · Coverage map<br><sub><a href="https://arxiv.org/abs/2407.17436">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/airbench/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/airbench/draw.py">Python</a> · <a href="assets/rebuilt/airbench.png">PNG</a> · <a href="examples/airbench/#standalone-template">Standalone template</a></sub><br><img src="assets/rebuilt/airbench.svg" alt="#6a6f82 #95a3b8 #f2aa84 #bbcce6 #f8d0bb" title="#6a6f82 #95a3b8 #f2aa84 #bbcce6 #f8d0bb" width="134"></td></tr>
</table>

<a id="pair-epireal"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/epireal.webp"><img src="assets/thumb/ref/epireal.webp" loading="lazy" width="100%" alt="EpiRealBench · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/epireal.png"><img src="assets/thumb/rebuilt/epireal.webp" loading="lazy" width="100%" alt="epireal · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/epireal/">EpiRealBench · Fig. 1</a></strong> · Media library<br><sub><a href="https://arxiv.org/abs/2610.11112">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/epireal/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/epireal/draw.py">Python</a> · <a href="assets/rebuilt/epireal.png">PNG</a> · <a href="examples/epireal/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-browsesafe"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/browsesafe.webp"><img src="assets/thumb/ref/browsesafe.webp" loading="lazy" width="100%" alt="BrowseSafe++ · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/browsesafe.png"><img src="assets/thumb/rebuilt/browsesafe.webp" loading="lazy" width="100%" alt="browsesafe · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/browsesafe/">BrowseSafe++ · Fig. 1</a></strong> · Site categories<br><sub><a href="https://arxiv.org/abs/2610.17457">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/browsesafe/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/browsesafe/draw.py">Python</a> · <a href="assets/rebuilt/browsesafe.png">PNG</a> · <a href="examples/browsesafe/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-site-atlas"></a>

<table>
<tr><th width="50%">Earlier version</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/site-atlas.webp"><img src="assets/thumb/ref/site-atlas.webp" loading="lazy" width="100%" alt="Website atlas — Earlier version"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/site-atlas.png"><img src="assets/thumb/rebuilt/site-atlas.webp" loading="lazy" width="100%" alt="site-atlas · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/site-atlas/">Website atlas</a></strong> · Website atlas<br><sub><a href="https://github.com/wuyoscar/code2fig/tree/718ab04/examples/site-atlas">Previous code</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/site-atlas/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/site-atlas/draw.py">Python</a> · <a href="assets/rebuilt/site-atlas.png">PNG</a> · <a href="examples/site-atlas/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-dtap"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/dtap.webp"><img src="assets/thumb/ref/dtap.webp" loading="lazy" width="100%" alt="DTAP · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/dtap.png"><img src="assets/thumb/rebuilt/dtap.webp" loading="lazy" width="100%" alt="dtap · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/dtap/">DTAP · Fig. 2</a></strong> · Environment wheel<br><sub><a href="https://arxiv.org/abs/2605.04808">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/dtap/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/dtap/draw.py">Python</a> · <a href="assets/rebuilt/dtap.png">PNG</a> · <a href="examples/dtap/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="interfaces"></a>

### 03　Interfaces and agent traces

<a id="pair-osworld"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/osworld.webp"><img src="assets/thumb/ref/osworld.webp" loading="lazy" width="100%" alt="OSWorld · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/osworld.png"><img src="assets/thumb/rebuilt/osworld.webp" loading="lazy" width="100%" alt="osworld · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/osworld/">OSWorld · Fig. 1</a></strong> · Desktop traces<br><sub><a href="https://arxiv.org/abs/2404.07972">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/osworld/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/osworld/draw.py">Python</a> · <a href="assets/rebuilt/osworld.png">PNG</a> · <a href="examples/osworld/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-gui-agents"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/gui-agents.webp"><img src="assets/thumb/ref/gui-agents.webp" loading="lazy" width="100%" alt="GUI agent survey · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/gui-agents.png"><img src="assets/thumb/rebuilt/gui-agents.webp" loading="lazy" width="100%" alt="gui-agents · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/gui-agents/">GUI agent survey · Fig. 1</a></strong> · Document workflow<br><sub><a href="https://arxiv.org/abs/2411.18279">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/gui-agents/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/gui-agents/draw.py">Python</a> · <a href="assets/rebuilt/gui-agents.png">PNG</a> · <a href="examples/gui-agents/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-reflexion"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/reflexion.webp"><img src="assets/thumb/ref/reflexion.webp" loading="lazy" width="100%" alt="Reflexion · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/reflexion.png"><img src="assets/thumb/rebuilt/reflexion.webp" loading="lazy" width="100%" alt="reflexion · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/reflexion/">Reflexion · Fig. 1</a></strong> · Reflection traces<br><sub><a href="https://arxiv.org/abs/2303.11366">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/reflexion/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/reflexion/draw.py">Python</a> · <a href="assets/rebuilt/reflexion.png">PNG</a> · <a href="examples/reflexion/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-swebench"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/swebench.webp"><img src="assets/thumb/ref/swebench.webp" loading="lazy" width="100%" alt="SWE-bench · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/swebench.png"><img src="assets/thumb/rebuilt/swebench.webp" loading="lazy" width="100%" alt="swebench · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/swebench/">SWE-bench · Fig. 1</a></strong> · Patch and tests<br><sub><a href="https://arxiv.org/abs/2310.06770">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/swebench/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/swebench/draw.py">Python</a> · <a href="assets/rebuilt/swebench.png">PNG</a> · <a href="examples/swebench/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="training"></a>

### 04　Training and representations

<a id="pair-pearl-tokens"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/pearl-tokens.webp"><img src="assets/thumb/ref/pearl-tokens.webp" loading="lazy" width="100%" alt="PEARL · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/pearl-tokens.png"><img src="assets/thumb/rebuilt/pearl-tokens.webp" loading="lazy" width="100%" alt="pearl-tokens · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/pearl-tokens/">PEARL · Fig. 2</a></strong> · Token sampling<br><sub><a href="https://arxiv.org/abs/2611.05358v1">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/pearl-tokens/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/pearl-tokens/draw.py">Python</a> · <a href="assets/rebuilt/pearl-tokens.png">PNG</a> · <a href="examples/pearl-tokens/#standalone-template">Standalone template</a></sub><br><img src="assets/rebuilt/pearl-tokens.svg" alt="#b4523f #6b727f #4c7ad8 #e4816d #9fb7ea" title="#b4523f #6b727f #4c7ad8 #e4816d #9fb7ea" width="134"></td></tr>
</table>

<a id="pair-pearl-overview"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/pearl-overview.webp"><img src="assets/thumb/ref/pearl-overview.webp" loading="lazy" width="100%" alt="PEARL · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/pearl-overview.png"><img src="assets/thumb/rebuilt/pearl-overview.webp" loading="lazy" width="100%" alt="pearl-overview · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/pearl-overview/">PEARL · Fig. 1</a></strong> · Intervention study<br><sub><a href="https://arxiv.org/abs/2611.05358v1">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/pearl-overview/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/pearl-overview/draw.py">Python</a> · <a href="assets/rebuilt/pearl-overview.png">PNG</a> · <a href="examples/pearl-overview/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-energy"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/energy.webp"><img src="assets/thumb/ref/energy.webp" loading="lazy" width="100%" alt="Shaping Useful Noise · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/energy.png"><img src="assets/thumb/rebuilt/energy.webp" loading="lazy" width="100%" alt="energy · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/energy/">Shaping Useful Noise · Fig. 1</a></strong> · Noise distributions<br><sub><a href="https://arxiv.org/abs/2611.11962v1">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/energy/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/energy/draw.py">Python</a> · <a href="assets/rebuilt/energy.png">PNG</a> · <a href="examples/energy/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-refuse"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/refuse.webp"><img src="assets/thumb/ref/refuse.webp" loading="lazy" width="100%" alt="ReFuse · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/refuse.png"><img src="assets/thumb/rebuilt/refuse.webp" loading="lazy" width="100%" alt="refuse · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/refuse/">ReFuse · Fig. 1</a></strong> · Decision boundary<br><sub><a href="https://arxiv.org/abs/2611.10258v1">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/refuse/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/refuse/draw.py">Python</a> · <a href="assets/rebuilt/refuse.png">PNG</a> · <a href="examples/refuse/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-deception"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/deception.webp"><img src="assets/thumb/ref/deception.webp" loading="lazy" width="100%" alt="DeceptionBench · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/deception.png"><img src="assets/thumb/rebuilt/deception.webp" loading="lazy" width="100%" alt="deception · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/deception/">DeceptionBench · Fig. 1</a></strong> · Two-axis pyramid<br><sub><a href="https://arxiv.org/abs/2510.15501v2">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/deception/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/deception/draw.py">Python</a> · <a href="assets/rebuilt/deception.png">PNG</a> · <a href="examples/deception/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="datasets"></a>

### 05　Dataset construction and review

<a id="pair-mmjailbench"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/mmjailbench.webp"><img src="assets/thumb/ref/mmjailbench.webp" loading="lazy" width="100%" alt="MMJailBench · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/mmjailbench.webp"><img src="assets/thumb/mmjailbench.webp" loading="lazy" width="100%" alt="MMJailBench · Fig. 2 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/mmjailbench/">MMJailBench · Fig. 2</a></strong> · Benchmark design<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/mmjailbench/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2608.25490">Paper</a> · <a href="examples/mmjailbench/draw.py">Python</a> · <a href="examples/mmjailbench/figure.svg">SVG</a> · <a href="examples/mmjailbench/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-obligation"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/obligation.webp"><img src="assets/thumb/ref/obligation.webp" loading="lazy" width="100%" alt="ObligationBench · Fig. 4 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/obligation.png"><img src="assets/thumb/rebuilt/obligation.webp" loading="lazy" width="100%" alt="obligation · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/obligation/">ObligationBench · Fig. 4</a></strong> · Human review<br><sub><a href="https://arxiv.org/abs/2610.11773">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/obligation/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/obligation/draw.py">Python</a> · <a href="assets/rebuilt/obligation.png">PNG</a> · <a href="examples/obligation/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-wildteaming"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/wildteaming.webp"><img src="assets/thumb/ref/wildteaming.webp" loading="lazy" width="100%" alt="WildTeaming · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/wildteaming.png"><img src="assets/thumb/rebuilt/wildteaming.webp" loading="lazy" width="100%" alt="wildteaming · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/wildteaming/">WildTeaming · Fig. 1</a></strong> · Paired workflows<br><sub><a href="https://arxiv.org/abs/2406.18510">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/wildteaming/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/wildteaming/draw.py">Python</a> · <a href="assets/rebuilt/wildteaming.png">PNG</a> · <a href="examples/wildteaming/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-asb"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/asb.webp"><img src="assets/thumb/ref/asb.webp" loading="lazy" width="100%" alt="ASB · Fig. 3 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/asb.png"><img src="assets/thumb/rebuilt/asb.webp" loading="lazy" width="100%" alt="asb · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/asb/">ASB · Fig. 3</a></strong> · Agent configurations<br><sub><a href="https://arxiv.org/abs/2410.02644">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/asb/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/asb/draw.py">Python</a> · <a href="assets/rebuilt/asb.png">PNG</a> · <a href="examples/asb/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="feedback"></a>

### 06　Multi-panel figures and feedback loops

<a id="pair-gmai"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/gmai.webp"><img src="assets/thumb/ref/gmai.webp" loading="lazy" width="100%" alt="GMAI-MMBench · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/gmai.webp"><img src="assets/thumb/gmai.webp" loading="lazy" width="100%" alt="GMAI-MMBench · Fig. 2 — Code output"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/gmai/">GMAI-MMBench · Fig. 2</a></strong> · Anatomy callouts<br><sub><a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/gmai/rebuild.zip"><strong>ZIP</strong></a> · <a href="https://arxiv.org/abs/2408.03361">Paper</a> · <a href="examples/gmai/draw.py">Python</a> · <a href="examples/gmai/figure.svg">SVG</a> · <a href="examples/gmai/figure.pdf">PDF</a></sub></td></tr>
</table>

<a id="pair-saver"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/saver.webp"><img src="assets/thumb/ref/saver.webp" loading="lazy" width="100%" alt="SAVER · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/saver.png"><img src="assets/thumb/rebuilt/saver.webp" loading="lazy" width="100%" alt="saver · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/saver/">SAVER · Fig. 2</a></strong> · Governance map<br><sub><a href="https://arxiv.org/abs/2610.00093">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/saver/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/saver/draw.py">Python</a> · <a href="assets/rebuilt/saver.png">PNG</a> · <a href="examples/saver/#standalone-template">Standalone template</a></sub><br><img src="assets/rebuilt/saver.svg" alt="#156082 #e47a93 #baa7e0 #edabba #f5e9d5" title="#156082 #e47a93 #baa7e0 #edabba #f5e9d5" width="134"></td></tr>
</table>

<a id="pair-webthinker"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/webthinker.webp"><img src="assets/thumb/ref/webthinker.webp" loading="lazy" width="100%" alt="WebThinker · Fig. 3 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/webthinker.png"><img src="assets/thumb/rebuilt/webthinker.webp" loading="lazy" width="100%" alt="webthinker · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/webthinker/">WebThinker · Fig. 3</a></strong> · Search and writing<br><sub><a href="https://arxiv.org/abs/2504.21776">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/webthinker/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/webthinker/draw.py">Python</a> · <a href="assets/rebuilt/webthinker.png">PNG</a> · <a href="examples/webthinker/#standalone-template">Standalone template</a></sub></td></tr>
</table>

<a id="pair-trustvau"></a>

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="assets/ref/trustvau.webp"><img src="assets/thumb/ref/trustvau.webp" loading="lazy" width="100%" alt="TrustVAU · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="assets/rebuilt/trustvau.png"><img src="assets/thumb/rebuilt/trustvau.webp" loading="lazy" width="100%" alt="trustvau · Layer rebuild"></a></td>
</tr>
<tr><td colspan="2" align="center"><strong><a href="examples/trustvau/">TrustVAU · Fig. 1</a></strong> · Event matching<br><sub><a href="https://openreview.net/forum?id=7waVdY1WmW">Paper</a> · <a href="https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/trustvau/rebuild.zip"><strong>ZIP</strong></a> · <a href="examples/trustvau/draw.py">Python</a> · <a href="assets/rebuilt/trustvau.png">PNG</a> · <a href="examples/trustvau/#standalone-template">Standalone template</a></sub><br><img src="assets/rebuilt/trustvau.svg" alt="#2fc0b4 #ee939e #7cdfd6 #fde694 #d3f4f1" title="#2fc0b4 #ee939e #7cdfd6 #fde694 #d3f4f1" width="134"></td></tr>
</table>

<a id="cite"></a>

---

Each example credits its source in the folder. Cite the original paper when you build on its work.

<p align="center">
  <a href="docs/reproduction.md"><strong>Verification&nbsp;notes</strong></a> &nbsp;·&nbsp; <a href="icons/NOTICE.md"><strong>Icon&nbsp;credits</strong></a> &nbsp;·&nbsp; <a href="https://github.com/wuyoscar/GPT-Image2-Skill"><strong>GPT&nbsp;Image&nbsp;Skill</strong></a> &nbsp;·&nbsp; <a href="#top"><strong>Back&nbsp;to&nbsp;top</strong></a>
</p>
