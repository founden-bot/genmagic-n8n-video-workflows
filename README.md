# GenMagic video workflows for n8n

## Can you make 24 product clips for $10?

[Import this n8n workflow](https://raw.githubusercontent.com/founden-bot/genmagic-n8n-video-workflows/main/production/compare-video-batches.json) · [See the shot lists and quotes](production/) · [Check one shot on your balance](https://raw.githubusercontent.com/founden-bot/genmagic-n8n-video-workflows/main/production/check-first-shot.json) · [Get a key for the first shot](https://genmagic.co/get-api-key?utm_source=github&utm_medium=n8n&utm_campaign=video-rows&model=google%2Fveo-3.1-lite)

Run the sample without credentials, or connect your Google Sheet. It compares three models and exports a CSV. Only counts and settings go to the price endpoint. It never orders clips.

| January 1, 2027 quote | First shot | 24 six-second clips | With 3 extra takes |
| --- | ---: | ---: | ---: |
| Veo 3.1 Lite | $0.27 | $6.48 | $7.29 |
| Seedance 2.0 Mini | $0.369 | $8.856 | $9.963 |
| Wan 3.0 | $0.54 | $12.96 | $14.58 |

The sample uses 720p without sound. [Adding photos, sound and longer shots](production/mixed-quote.csv) puts Seedance over $10 with retakes. Rerun for current prices. The [first-shot instructions](production/#check-the-first-shot-on-your-account) let you check a single row against your balance before spending.

## Workflows for making the clips

Start with one real photo or one row from your shot list. The first three workflows give you a batch quote and stop. Check the amount before you enable rendering. Each of the three saves finished MP4s to Google Drive and writes one Google Sheets row per clip.

1. [Daily vertical clips](workflows/01-faceless-youtube-shorts-veo31.json) reads the shots scheduled for today. Add up to twelve rows with the same date and a different shot name in each. [Setup and sheet columns](setup/shorts.md)
2. [Shopify product videos](workflows/02-shopify-product-ugc-video-ads-seedance.json) takes the product photo from your store and makes three different camera moves. Keep one for the first run. [Setup and trigger](setup/shopify.md)
3. [Property walkthrough shots](workflows/03-real-estate-listing-tour-veo31.json) takes one to three room photos in a password-protected form. Each source photo opens its own clip. [Setup and review](setup/property.md)
4. [One ad, a version for every presenter or product](workflows/11-one-ad-many-presenters.json) takes the link to an ad you already have and a list of pictures. Each picture becomes its own version of the ad, with the same shots, room and movement. A version that would cost more than your limit is not made. [Setup and list format](setup/presenters.md)

Import the JSON in n8n. Use the verified GenMagic node with Batch support, select your credentials and [get an API key](https://genmagic.co/get-api-key?utm_source=github&utm_medium=n8n&utm_campaign=studio-cuts-library). The **Prepare** step starts with `render = false`. Read **Quote the batch** and choose the maximum cents per trigger before changing it to true. A recurring trigger can place a new order every time it runs. Leave it inactive until you have tested an input. An order still processing after ten minutes can be looked up by ID with **Batch > Get**.

[Check credit and plans](https://genmagic.co/pricing?utm_source=github&utm_medium=n8n&utm_campaign=studio-cuts-library) or [try a batch in your browser](https://genmagic.co/bulk-ai-video-generator?utm_source=github&utm_medium=n8n&utm_campaign=studio-cuts-library). You can make up to 12 items per batch before purchase, up to 100 after one credit purchase or with a plan. The daily sheet example limits itself to 12.

## Other workflows

Check the trigger and price settings in each of these before running it. Some start paid work immediately.

| File | Use case | Video model | Example cost in December 2026 |
|---|---|---|---|
| `workflows/04-consistent-character-series-happywan.json` | Consistent-Character Episodes | `alibaba/happywan` (720p, 8s, references, audio) | Live catalog rate |
| `workflows/05-rss-news-to-vertical-video-grok.json` | RSS News -> Daily 9:16 Shorts | `meta/muse-video-2` or `alibaba/wan-3.0` (5s, audio) | $0.23 ($0.045/s) |
| `workflows/06-lyria-4-song-and-cover-art.json` | Song Brief -> Full Track + Cover Art | `google/lyria-4` (full song) + Auto Image | $0.15/song + image |
| `workflows/07-batch-ecommerce-product-reels-wan3.json` | **Batch Product Catalog -> 9:16 Video Reels** (`Batch > Create` + `Estimate Only` + `Batch > Get`) | `alibaba/wan-3.0` (720p, 5s, audio) | $0.45/clip ($0.23 at 480p) |
| `workflows/08-batch-kling-45-muse-video-2-ugc-reels.json` | **Batch Spoken UGC & Product Reels** (`Estimate Only` + `max_total_cents` spend cap) | `meta/muse-video-2` (720p, 5s, audio) / `kwaivgi/kling-v4.5-preview` | $0.23/clip ($0.045/s) |
| `workflows/09-batch-nano-banana-3-ecommerce-product-photos.json` | **Batch E-Commerce Product Photos** (`Estimate Only` + `max_total_cents` spend cap) | `google/gemini-nano-banana-3` (1:1) | $0.058/image |
| `workflows/10-script-to-finished-film-storyboard-batch-join-voice.json` | **Script -> Storyboard -> Batch -> Voiceover -> Free MP4 Join** (`v0.3.0`) | `google/veo-3.1-lite` + `openai/gpt-audio-mini` | Free $0 estimate + free $0 join |
| `workflows/11-one-ad-many-presenters.json` | **One finished ad -> a version per presenter or product** (`max_cost_cents` limit on every version) | `bytedance/seedance-2.6-flash-edit` (720p, 4-30s, audio) | $1.18 for a 10s ad |

## Live Served Video Models on GenMagic (verified Dec 29, 2026)

| Model ID | Best For | Resolutions | Durations | Native Audio | Live Per-Second Price |
|---|---|---|---|---|---|
| `bytedance/seedance-2.0-mini` | Lowest-cost drafts & batch clips | 480p, 720p | 4s-15s | Yes | $0.0285/s (480p), $0.0615/s (720p) |
| `meta/muse-video-2` | Low-cost 720p clips with sound | 720p | 4s-30s | Yes (always) | $0.045/s (720p) |
| `alibaba/wan-3.0` | High-volume e-commerce & product reels | 480p, 720p, 1080p | 2s-30s | Yes | $0.045/s (480p), $0.09/s (720p), $0.18/s (1080p) |
| `google/veo-3.1-lite` | Fast high-volume clips, first+last frame | 720p, 1080p | 4s, 6s, 8s | Yes | $0.045/s silent, $0.075/s audio (720p) |
| `kwaivgi/kling-v4.5-preview` | Long-take commercial shots up to 45s | 480p, 1080p | 3s-45s | Yes (always) | $0.0672/s (480p), $0.2687/s (1080p) |
| `bytedance/seedance-2.6-flash` | Fast 720p/1080p UGC & product ads | 720p, 1080p | 4s-30s | Yes | $0.099/s (720p), $0.1989/s (1080p) |
| `bytedance/seedance-2.6-flash-edit` | Another person or product in a video you already have | 720p | 4s-30s | Yes (always) | $0.1179/s (720p) |
| `bytedance/seedance-2.6` | Hero 720p/1080p/4K commercial video | 720p, 1080p, 4K | 4s-30s | Yes | $0.2463/s (720p), $0.6065/s (1080p) |

Live catalog (no key needed): `GET https://genmagic.co/api/v1/models?category=video` · Per-second table: [genmagic.co/video-api-pricing](https://genmagic.co/video-api-pricing?utm_source=github&utm_medium=repo&utm_campaign=n8n-video-workflows).

## Official Batch SDKs, CLI & MCP (`genmagic` and `genmagic-mcp`)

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

Every model runs on one balance (pay-as-you-go top-ups from $5, valid for 12 months, or Monthly & Annual API/Studio plans):

| Plan | Monthly | Annual (2 months free, 12 months upfront) | Perks |
| --- | --- | --- | --- |
| **Pro** | $18/mo ($20 credit) | $180/yr ($216 upfront credit) | 100 items per batch, +12% Auto Top-Up refills, VAT/tax-ID invoices |
| **Studio** | $49/mo ($55 credit) | **$490/yr ($588 upfront credit)** | 100 items per batch, zero monthly reset on annual pool, up to 25 free team seats |
| **Team & Agency** | $149/mo ($167 credit) | **$1,490/yr ($1,788 upfront credit)** | 100 items per batch, zero monthly reset on annual pool, up to 25 free team seats, white-label API |

- **Bulk Credit Packs**: $100, $250, $500, and $1,000 packs valid for 12 months, with free team seats and VAT/tax-ID invoices at [genmagic.co/pricing](https://genmagic.co/pricing?utm_source=github&utm_medium=repo&utm_campaign=n8n-video-workflows).
- **Commercial Showcase Templates (zero-signup previews & cost estimator)**: [genmagic.co/commercial-templates](https://genmagic.co/commercial-templates?utm_source=github&utm_medium=repo&utm_campaign=n8n-video-workflows).
- **Creator & Agency Affiliate Program**: Earn **15% cash** on every payment a referred customer makes in their first 30 days (credit packs up to $1,000 and monthly/annual plans), plus **10% in GenMagic credit** for the rest of their first 12 months at [genmagic.co/affiliates](https://genmagic.co/affiliates?utm_source=github&utm_medium=repo&utm_campaign=n8n-video-workflows).

## Also Available on Make.com & Zapier

- **Make.com Public App & 6 Importable Blueprints (incl. Batch with `$0` dry-run & spend cap):** [genmagic-make-video-blueprints](https://github.com/founden-bot/genmagic-make-video-blueprints) | [genmagic.co/make](https://genmagic.co/make?utm_source=github&utm_medium=repo&utm_campaign=n8n-video-workflows)
- **Zapier Public App v1.0.6 (1-step `Generate Video` callback + `Start Batch` / `Find Batch`):** [Zapier Recipes](https://github.com/founden-bot/genmagic-make-video-blueprints/blob/main/zapier/README.md) | [genmagic.co/zapier](https://genmagic.co/zapier?utm_source=github&utm_medium=repo&utm_campaign=n8n-video-workflows)
- **Batch limits**. Add credit once (from $5) or choose a plan to raise the batch limit from 12 to 100.

## Batch Video & Image API Starters + 23 Live Packages (Dec 2026)

Need to render **12 to 100 video clips or images in one API request** with `estimate_only: true` dry-run pricing, `max_total_cents` spend caps, webhooks, and **$0 charged on failed clips**?

- **Runnable starters (Next.js + Vercel AI SDK, Remotion + Lyria 4, FastAPI + Standard Webhooks, LangChain / CrewAI / OpenAI Agents / MCP, n8n / Zapier / Make / Sanity / Directus):** [founden-bot/genmagic-plugin/starters](https://github.com/founden-bot/genmagic-plugin/tree/main/starters)
- **Every model and its current price (no API key needed):** `GET https://genmagic.co/api/v1/models`. Copy the model IDs from there or from the table above.
- **23 live Batch SDK/agent/CMS packages:** `genmagic` (npm and PyPI), `genmagic-mcp`, `n8n-nodes-genmagic`, `genmagic-ai-provider@0.2.1`, `genmagic-tanstack-ai@0.2.0`, `langchain-genmagic@1.1.0`, `openai-agents-genmagic@1.1.0`, `claude-agent-sdk-genmagic@1.1.0`, `mastra-genmagic@1.1.0`, `llamaindex-genmagic@1.1.0`, `google-adk-genmagic@1.1.0`, `crewai-genmagic@1.1.0`, `pydantic-ai-genmagic@1.1.0`, `agno-genmagic@1.1.0`, `flowise-genmagic@1.1.0`, `directus-extension-genmagic@1.1.0`, `sanity-plugin-genmagic@1.1.0`, `genmagic-pi@0.2.0`.
- **Batch API docs & $0.50 free verified starter credit:** [genmagic.co/batch-video-api](https://genmagic.co/batch-video-api?utm_source=github&utm_medium=workflow-repo) | [genmagic.co/get-api-key](https://genmagic.co/get-api-key?utm_source=github&utm_medium=workflow-repo)

### Drop-In API Migration & Official SDK Guides

- **Migrating from fal.ai, Replicate, Runway, OpenAI, Kie.ai, or HeyGen:** [Interactive Before/After API Migration Hub](https://genmagic.co/migrate?utm_source=github&utm_medium=readme&utm_campaign=api_migration_2027) and runnable starter repo [founden-bot/genmagic-api-migration-kit](https://github.com/founden-bot/genmagic-api-migration-kit).
- **TypeScript / Next.js & Python SDKs:** [Vercel AI SDK Provider (genmagic-ai-provider@0.3.1)](https://genmagic.co/vercel-ai-sdk?utm_source=github&utm_medium=readme&utm_campaign=api_migration_2027) and [Python SDK (genmagic==0.9.1) + 8 PyPI Agent Frameworks](https://genmagic.co/python-sdk?utm_source=github&utm_medium=readme&utm_campaign=api_migration_2027).
