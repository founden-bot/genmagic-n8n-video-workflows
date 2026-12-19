# GenMagic n8n Video Workflows (Production Templates)

6 production-grade, multi-node **n8n** workflow JSON templates for automated AI video generation using the verified [`n8n-nodes-genmagic`](https://www.npmjs.com/package/n8n-nodes-genmagic) community node.

Every workflow uses **async polling** (`Wait for Completion = false` -> `Wait 20s` -> `Video > Get` -> `IF completed / failed`) so renders never time out an n8n worker, uploads finished MP4s to Google Drive, logs exact `cost_usd` and `balance_usd` to Google Sheets, and alerts on failed renders (failed renders are never billed).

## Included Workflows

| File | Use Case | Live Video Model | Est. Cost / Clip |
|---|---|---|---|
| `workflows/01-faceless-youtube-shorts-veo31.json` | Daily Faceless YouTube Shorts | `google/veo-3.1-lite` (720p, 6s, audio) | ~$0.27 |
| `workflows/02-shopify-product-ugc-video-ads-seedance.json` | Shopify Webhook -> UGC Video Ads | `bytedance/seedance-2.5-flash` (720p, 5s, audio) | ~$1.13 |
| `workflows/03-real-estate-listing-tour-veo31.json` | Listing Photos -> Walkthrough Tour | `google/veo-3.1-lite` (1080p, 6s, audio) | ~$0.45 |
| `workflows/04-consistent-character-series-happywan.json` | Consistent-Character Episodes | `alibaba/happywan` (720p, 8s, references, audio) | ~$1.20 |
| `workflows/05-rss-news-to-vertical-video-grok.json` | RSS News -> Daily 9:16 Shorts | `x-ai/grok-imagine-video-1.5-lite` (720p, 5s, audio) | ~$0.23 |
| `workflows/06-lyria-4-song-and-cover-art.json` | Song Brief -> Full Track + Cover Art | `google/lyria-4` (full song) + Auto Image | ~$0.22 |

## Quick Start (2 Minutes)

1. In n8n, open **Nodes Panel** -> search **GenMagic** -> install the verified `n8n-nodes-genmagic` node.
2. Get a pay-as-you-go API key at [genmagic.co/get-api-key](https://genmagic.co/get-api-key?utm_source=github&utm_medium=repo&utm_campaign=n8n-video-workflows) ($0.50 starter credit after email verification; top-ups from $5 never expire).
3. Download any JSON from `workflows/` and import via **Workflow menu -> Import from File**.
4. Select your **GenMagic API**, Google Drive, and Google Sheets credentials and click **Execute Workflow**.

## Live Served Video Models on GenMagic

| Model ID | Best For | Resolutions | Durations | Native Audio | Starting Price |
|---|---|---|---|---|---|
| `google/veo-3.1-lite` | Fast high-volume clips, first+last frame | 720p, 1080p | 4s, 6s, 8s | Yes | $0.045/sec (720p) |
| `google/veo-3.1-fast` | Crisp 1080p/4K commercial shots | 720p, 1080p, 4K | 4s, 6s, 8s | Yes | $0.12/sec (720p) |
| `x-ai/grok-imagine-video-1.5-lite` | Ultra-low-cost batch shorts & drafts | 480p, 720p, 1080p | 1s-15s | Yes | $0.03/sec (480p) |
| `alibaba/happywan` | Consistent characters & up to 45s clips | 480p, 720p, 1080p | 2s-45s | Yes | $0.075/sec (480p) |
| `bytedance/seedance-2.0-fast` | Dynamic motion & product ads | 480p, 720p | 4s-15s | Yes | $0.081/sec (480p) |
| `bytedance/seedance-2.5-flash` | Multi-reference consistent characters | 480p, 720p | 4s-30s | Yes | $0.101/sec (480p) |
| `black-forest-labs/flux-3-1-video` | High-detail 1080p-4K product visuals | 720p, 1080p, 2K, 4K | 5s-20s | Yes | $0.09/sec (720p) |
| `runway/gen-4.5` | Cinematic camera control | 720p | 2s-10s | No | $0.18/sec (720p) |
| `minimax/hailuo-2.3` | Stylized character motion | 1080p | 6s, 10s | No | $0.123/sec (1080p) |


## For Agencies & YouTube Creators

- **Agency Bulk Credit Packs**: $100, $250, $500, and $1,000 packs with free team seats and VAT/tax-ID invoices at [genmagic.co/pricing](https://genmagic.co/pricing?utm_source=github&utm_medium=repo&utm_campaign=n8n-video-workflows).
- **Monthly API Plans (+12% free credit + 12% Auto Top-Up bonus)**: Pro (- **Agency Bulk Credit Packs**: $100, $250, $500, and $1,000 packs with free team seats and VAT/tax-ID invoices at [genmagic.co/pricing](https://genmagic.co/pricing?utm_source=github&utm_medium=repo&utm_campaign=n8n-video-workflows).8/mo -> $20 credit), Studio ($49/mo -> $55 credit), and Team & Agency (- **Agency Bulk Credit Packs**: $100, $250, $500, and $1,000 packs with free team seats and VAT/tax-ID invoices at [genmagic.co/pricing](https://genmagic.co/pricing?utm_source=github&utm_medium=repo&utm_campaign=n8n-video-workflows).49/mo -> - **Agency Bulk Credit Packs**: $100, $250, $500, and $1,000 packs with free team seats and VAT/tax-ID invoices at [genmagic.co/pricing](https://genmagic.co/pricing?utm_source=github&utm_medium=repo&utm_campaign=n8n-video-workflows).67 credit) with 60-day rollover, up to 25 free team seats, and VAT/tax-ID invoices at [genmagic.co/pricing#plans](https://genmagic.co/pricing#plans?utm_source=github&utm_medium=repo&utm_campaign=genmagic-n8n-video-workflows).
- **Creator & Agency Affiliate Program**: Earn **15% cash** on every payment a referred customer makes in their first 30 days (credit packs up to $1,000 and monthly/annual plans), plus **10% in GenMagic credit** for the rest of their first 12 months. Instant sign-up: [genmagic.co/affiliates](https://genmagic.co/affiliates?utm_source=github&utm_medium=repo&utm_campaign=n8n-video-workflows).
## Official SDKs, CLI & MCP (`genmagic@0.2.0`)

Prefer code, CLI, or an AI coding agent alongside visual workflows? Every tool shares the exact same `GENMAGIC_API_KEY` and pay-as-you-go balance (or Annual Pro `$180/yr` -> `$216` credit / Studio `$490/yr` -> `$588` credit):

```bash
# Python SDK, CLI & standalone uvx MCP server
pip install genmagic
uvx genmagic-mcp

# JavaScript / TypeScript SDK, CLI & MCP server
npm install genmagic
npx -y genmagic-mcp

# CrewAI, LangChain / LangGraph & Flowise packages
pip install crewai-genmagic langchain-genmagic
npm install langchain-genmagic flowise-genmagic
```

Get your instant `$0.50` starter API key at [genmagic.co/get-api-key](https://genmagic.co/get-api-key?utm_source=github&utm_medium=repo&utm_campaign=sdk-020).

## Live Pay-As-You-Go Pricing (Dec 2026, No Subscription)

One non-expiring GenMagic balance ($0.50 free verified starter credit, top-ups from $5, $0 billed on failed renders) powers every workflow:

- **Video:** [from $0.037/clip](https://genmagic.co/pay-as-you-go-ai-video-generator) (Veo 3.1, Seedance 2.0 & 2.5, Wan 3.0, HappyWan, Grok Imagine, Runway Gen-4.5; [per-second table](https://genmagic.co/video-api-pricing))
- **Images:** [from $0.01/image](https://genmagic.co/pay-as-you-go-ai-image-generator) (Nano Banana 3, GPT Image 2.6 Sunburst, FLUX 3, Seedream 5)
- **Vector SVG & Cutouts:** [Recraft Vector SVG API](https://genmagic.co/svg-api) (from $0.075/SVG, $0.12 for V4.1 Vector) and [Background Removal API](https://genmagic.co/background-removal-api) ($0.015/image)
- **Music:** [Google Lyria 4 ($0.15/song) & Lyria 3 ($0.12/song, $0.06/30s clip)](https://genmagic.co/pay-as-you-go/lyria)
- **Interactive Browser Templates:** [Seedance 2.5 Image-to-Video Ad](https://genmagic.co/n8n/workflows/seedance-image-to-video-ad), [Google Lyria 4 Song + Cover Art](https://genmagic.co/n8n/workflows/lyria-4-song-and-cover-art), and [all n8n workflows](https://genmagic.co/n8n)
- **Unified OpenAI-compatible API:** [Pay-as-you-go AI API](https://genmagic.co/pay-as-you-go-ai-api) (`GET https://genmagic.co/api/v1/models`)

## Plans & Agency/Team Billing

Every model runs on one balance (pay-as-you-go top-ups from $5 that never expire, or Monthly & Annual API/Studio plans):

| Plan | Monthly | Annual (2 months free, 12 months upfront) | Perks |
| --- | --- | --- | --- |
| **Pro** | $18/mo ($20 credit) | $180/yr ($216 upfront credit) | +12% Auto Top-Up refills, VAT/tax-ID invoices |
| **Studio** | $49/mo ($55 credit) | **$490/yr ($588 upfront credit)** | Zero monthly reset on annual pool, up to 25 free team seats |
| **Team & Agency** | $149/mo ($167 credit) | **$1,490/yr ($1,788 upfront credit)** | Zero monthly reset on annual pool, up to 25 free team seats, white-label API |

- **Agencies & production studios:** [genmagic.co/agencies](https://genmagic.co/agencies)
- **White-label AI video & image API (unbranded outputs, `X-Cost-Cents` per-call headers):** [genmagic.co/white-label-ai-video-api](https://genmagic.co/white-label-ai-video-api)
- **Claude & Gemini Agent SDKs:** `npm install claude-agent-sdk-genmagic google-adk-genmagic` / `pip install google-adk-genmagic`
