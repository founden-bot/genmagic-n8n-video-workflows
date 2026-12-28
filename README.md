# GenMagic n8n Video Workflows (Production Templates)

10 production-grade, multi-node **n8n** workflow JSON templates for automated AI video, batch product reels, and music generation using the verified [`n8n-nodes-genmagic`](https://www.npmjs.com/package/n8n-nodes-genmagic) community node (`v0.3.0+`).

Every single-clip workflow uses **async polling** (`Wait for Completion = false` -> `Wait 20s` -> `Video > Get` -> `IF completed / failed`) so renders never time out an n8n worker, uploads finished MP4s to Google Drive, logs exact `cost_usd` and `balance_usd` to Google Sheets, and alerts on failed renders (failed renders are never billed). Workflow `07` uses the **Batch** resource (`n8n-nodes-genmagic@0.2.0`) to price (`Estimate Only`) and render up to **12 clips per batch on pay-as-you-go** (or **up to 100 clips per batch on any monthly plan**) in one request.

## Included Workflows

| File | Use Case | Live Video Model | Est. Cost / Clip (Dec 2026) |
|---|---|---|---|
| `workflows/01-faceless-youtube-shorts-veo31.json` | Daily Faceless YouTube Shorts | `google/veo-3.1-lite` (720p, 6s, audio) | $0.45 ($0.075/s) |
| `workflows/02-shopify-product-ugc-video-ads-seedance.json` | Shopify Webhook -> UGC Video Ads | `bytedance/seedance-2.6-flash` (720p, 5s, audio) | $0.49 ($0.099/s) |
| `workflows/03-real-estate-listing-tour-veo31.json` | Listing Photos -> Walkthrough Tour | `google/veo-3.1-lite` (1080p, 6s, audio) | $0.72 ($0.120/s) |
| `workflows/04-consistent-character-series-happywan.json` | Consistent-Character Episodes | `alibaba/happywan` (720p, 8s, references, audio) | Live catalog rate |
| `workflows/05-rss-news-to-vertical-video-grok.json` | RSS News -> Daily 9:16 Shorts | `meta/muse-video-2` or `alibaba/wan-3.0` (5s, audio) | $0.23 ($0.045/s) |
| `workflows/06-lyria-4-song-and-cover-art.json` | Song Brief -> Full Track + Cover Art | `google/lyria-4` (full song) + Auto Image | $0.15/song + image |
| `workflows/07-batch-ecommerce-product-reels-wan3.json` | **Batch Product Catalog -> 9:16 Video Reels** (`Batch > Create` + `Estimate Only` + `Batch > Get`) | `alibaba/wan-3.0` (720p, 5s, audio) | $0.45/clip ($0.23 at 480p) |
| `workflows/08-batch-kling-45-muse-video-2-ugc-reels.json` | **Batch Spoken UGC & Product Reels** (`Estimate Only` + `max_total_cents` spend cap) | `meta/muse-video-2` (720p, 5s, audio) / `kwaivgi/kling-v4.5-preview` | $0.23/clip ($0.045/s) |
| `workflows/09-batch-nano-banana-3-ecommerce-product-photos.json` | **Batch E-Commerce Product Photos** (`Estimate Only` + `max_total_cents` spend cap) | `google/gemini-nano-banana-3` (1:1) | $0.058/image |
| `workflows/10-script-to-finished-film-storyboard-batch-join-voice.json` | **Script -> Storyboard -> Batch -> Voiceover -> Free MP4 Join** (`v0.3.0`) | `google/veo-3.1-lite` + `openai/gpt-audio-mini` | Free $0 estimate + free $0 join |

## Quick Start (2 Minutes)

1. In n8n, open **Nodes Panel** -> search **GenMagic** -> install the verified `n8n-nodes-genmagic` node (`v0.2.0` includes the **Batch** resource).
2. Get a pay-as-you-go API key at [genmagic.co/get-api-key](https://genmagic.co/get-api-key?utm_source=github&utm_medium=repo&utm_campaign=n8n-video-workflows) ($0.50 starter credit after email verification; top-ups from $5 never expire).
3. Download any JSON from `workflows/` and import via **Workflow menu -> Import from File**.
4. Select your **GenMagic API**, Google Drive, and Google Sheets credentials and click **Execute Workflow**.

## Live Served Video Models on GenMagic (verified Dec 26, 2026)

| Model ID | Best For | Resolutions | Durations | Native Audio | Live Per-Second Price |
|---|---|---|---|---|---|
| `bytedance/seedance-2.0-mini` | Lowest-cost drafts & batch clips | 480p, 720p | 4s-15s | Yes | $0.0285/s (480p), $0.0615/s (720p) |
| `meta/muse-video-2` | Low-cost 720p clips with sound | 720p | 4s-30s | Yes (always) | $0.045/s (720p) |
| `alibaba/wan-3.0` | High-volume e-commerce & product reels | 480p, 720p, 1080p | 2s-30s | Yes | $0.045/s (480p), $0.09/s (720p), $0.18/s (1080p) |
| `google/veo-3.1-lite` | Fast high-volume clips, first+last frame | 720p, 1080p | 4s, 6s, 8s | Yes | $0.045/s silent, $0.075/s audio (720p) |
| `kwaivgi/kling-v4.5-preview` | Long-take commercial shots up to 45s | 480p, 1080p | 3s-45s | Yes (always) | $0.0672/s (480p), $0.2687/s (1080p) |
| `bytedance/seedance-2.6-flash` | Fast 720p/1080p UGC & product ads | 720p, 1080p | 4s-30s | Yes | $0.099/s (720p), $0.1989/s (1080p) |
| `bytedance/seedance-2.6` | Hero 720p/1080p/4K commercial video | 720p, 1080p, 4K | 4s-30s | Yes | $0.2463/s (720p), $0.6065/s (1080p) |

Live catalog (no key needed): `GET https://genmagic.co/api/v1/models?category=video` · Per-second table: [genmagic.co/video-api-pricing](https://genmagic.co/video-api-pricing?utm_source=github&utm_medium=repo&utm_campaign=n8n-video-workflows).

## Official Batch SDKs, CLI & MCP (`genmagic@0.5.0` / `0.5.1` / `genmagic-mcp@1.1.0`)

Prefer code, CLI, or an AI coding agent alongside visual workflows? Every package shares the exact same `GENMAGIC_API_KEY`, pay-as-you-go balance, and Batch Video & Image API (`/api/v1/batches`):

```bash
# Python SDK (v0.5.1), CLI & standalone uvx MCP server (v1.1.0)
pip install "genmagic>=0.5.1"
uvx genmagic-mcp

# JavaScript / TypeScript SDK (v0.5.0), CLI & MCP server (v1.1.0)
npm install genmagic
npx -y genmagic-mcp

# Official MCP Registry server ID: co.genmagic/genmagic-mcp
claude mcp add genmagic -e GENMAGIC_API_KEY=gm_live_YOUR_KEY -- npx -y genmagic-mcp
```

Full batch API reference: [genmagic.co/batch-video-api](https://genmagic.co/batch-video-api?utm_source=github&utm_medium=repo&utm_campaign=n8n-video-workflows) · Interactive bulk studio: [genmagic.co/bulk-ai-video-generator](https://genmagic.co/bulk-ai-video-generator?utm_source=github&utm_medium=repo&utm_campaign=n8n-video-workflows).

## Plans & Agency/Team Billing

Every model runs on one balance (pay-as-you-go top-ups from $5 that never expire, or Monthly & Annual API/Studio plans):

| Plan | Monthly | Annual (2 months free, 12 months upfront) | Perks |
| --- | --- | --- | --- |
| **Pro** | $18/mo ($20 credit) | $180/yr ($216 upfront credit) | 100-item Batch API unlock, +12% Auto Top-Up refills, VAT/tax-ID invoices |
| **Studio** | $49/mo ($55 credit) | **$490/yr ($588 upfront credit)** | 100-item Batch API unlock, zero monthly reset on annual pool, up to 25 free team seats |
| **Team & Agency** | $149/mo ($167 credit) | **$1,490/yr ($1,788 upfront credit)** | 100-item Batch API unlock, zero monthly reset on annual pool, up to 25 free team seats, white-label API |

- **Bulk Credit Packs**: $100, $250, $500, and $1,000 non-expiring packs with free team seats and VAT/tax-ID invoices at [genmagic.co/pricing](https://genmagic.co/pricing?utm_source=github&utm_medium=repo&utm_campaign=n8n-video-workflows).
- **Commercial Showcase Templates (zero-signup previews & cost estimator)**: [genmagic.co/commercial-templates](https://genmagic.co/commercial-templates?utm_source=github&utm_medium=repo&utm_campaign=n8n-video-workflows).
- **Creator & Agency Affiliate Program**: Earn **15% cash** on every payment a referred customer makes in their first 30 days (credit packs up to $1,000 and monthly/annual plans), plus **10% in GenMagic credit** for the rest of their first 12 months at [genmagic.co/affiliates](https://genmagic.co/affiliates?utm_source=github&utm_medium=repo&utm_campaign=n8n-video-workflows).

## Also Available on Make.com & Zapier

- **Make.com Public App & 6 Importable Blueprints (incl. Batch with `$0` dry-run & spend cap):** [genmagic-make-video-blueprints](https://github.com/founden-bot/genmagic-make-video-blueprints) | [genmagic.co/make](https://genmagic.co/make?utm_source=github&utm_medium=repo&utm_campaign=n8n-video-workflows)
- **Zapier Public App v1.0.6 (1-step `Generate Video` callback + `Start Batch` / `Find Batch`):** [Zapier Recipes](https://github.com/founden-bot/genmagic-make-video-blueprints/blob/main/zapier/README.md) | [genmagic.co/zapier](https://genmagic.co/zapier?utm_source=github&utm_medium=repo&utm_campaign=n8n-video-workflows)
- **100-Item Batches & Annual Plans:** Pay-as-you-go supports 1-12 items per batch (credit never expires); Pro ($18/mo), Studio ($49/mo), and Team & Agency ($149/mo) monthly & annual plans unlock up to 100 items per batch with +11% to +20% bonus credit ([genmagic.co/pricing](https://genmagic.co/pricing?utm_source=github&utm_medium=repo&utm_campaign=n8n-video-workflows)).

## Batch Video & Image API Starters + 23 Live Packages (Dec 2026)

Need to render **12 to 100 video clips or images in one API request** with `estimate_only: true` dry-run pricing, `max_total_cents` spend caps, webhooks, and **$0 charged on failed clips**?

- **Runnable starters (Next.js + Vercel AI SDK, Remotion + Lyria 4, FastAPI + Standard Webhooks, LangChain / CrewAI / OpenAI Agents / MCP, n8n / Zapier / Make / Sanity / Directus):** [founden-bot/genmagic-plugin/starters](https://github.com/founden-bot/genmagic-plugin/tree/main/starters)
- **Live pricing matrix script (no API key needed):** `GET https://genmagic.co/api/v1/models` (`xai/grok-imagine-video` $0.075/s, `wan/wan-3.0-i2v-fast` $0.08/s, `google/veo-3.1-lite` $0.09/s w/ audio, `bytedance/seedance-2.6-fast` $0.10/s w/ audio, `kuaishou/kling-4.5-preview` $0.20/s w/ audio, `recraft/remove-background` $0.015/cutout, `google/lyria-4` $0.15/song).
- **23 live Batch SDK/agent/CMS packages:** `genmagic` (npm 0.5.0 / PyPI 0.5.1), `genmagic-mcp@1.1.0`, `n8n-nodes-genmagic@0.2.0`, `genmagic-ai-provider@0.2.1`, `genmagic-tanstack-ai@0.2.0`, `langchain-genmagic@1.1.0`, `openai-agents-genmagic@1.1.0`, `claude-agent-sdk-genmagic@1.1.0`, `mastra-genmagic@1.1.0`, `llamaindex-genmagic@1.1.0`, `google-adk-genmagic@1.1.0`, `crewai-genmagic@1.1.0`, `pydantic-ai-genmagic@1.1.0`, `agno-genmagic@1.1.0`, `flowise-genmagic@1.1.0`, `directus-extension-genmagic@1.1.0`, `sanity-plugin-genmagic@1.1.0`, `genmagic-pi@0.2.0`.
- **Batch API docs & $0.50 free verified starter credit:** [genmagic.co/batch-video-api](https://genmagic.co/batch-video-api?utm_source=github&utm_medium=workflow-repo) | [genmagic.co/get-api-key](https://genmagic.co/get-api-key?utm_source=github&utm_medium=workflow-repo)
