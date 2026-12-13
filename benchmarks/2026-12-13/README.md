# AI media API benchmarks: price and render time per model

Price per output and real render time for every image, video, voice and music model on GenMagic's API: 67 image, 33 video and 4 audio models, with median and 90th-percentile wall-clock seconds from production traffic. Use it to pick a model for a batch job, budget a pipeline, or set timeouts.

Snapshot: **2026-12-13**. Data license: CC BY 4.0 (credit "GenMagic AI media API benchmarks"). Code: MIT.

Run every model below with one API key: [quickstart](https://genmagic.co/developers?utm_source=npm&utm_medium=benchmark&utm_campaign=benchmarks-2026-12) · [get a key](https://genmagic.co/get-api-key?utm_source=npm&utm_medium=benchmark&utm_campaign=benchmarks-2026-12) · [pricing](https://genmagic.co/pricing?utm_source=npm&utm_medium=benchmark&utm_campaign=benchmarks-2026-12)

## Install

```bash
npm install ai-media-api-benchmarks
npx ai-media-api-benchmarks image            # cheapest image models
npx ai-media-api-benchmarks video --speed    # fastest video models by median render time
```

```js
const bench = require("ai-media-api-benchmarks");
bench.cheapest("image", { measured: true, edits: true, limit: 5 }); // cheapest image editors with a measured render time
bench.fastest("video", { limit: 3 });                              // fastest video models
bench.estimate("google/veo-3.1-lite", { seconds: 8, resolution: "1080p" }); // USD for one clip at snapshot prices
await bench.live();                                                // today's prices and times from the public endpoints
```

TypeScript types are included. The snapshot is versioned by date (`bench.snapshot`); `live()` reads the same public sources the snapshot was built from.

## Key findings

- 67 image models priced; 13 have enough production runs for a render time.
- Price per image runs from $0.0100 to $0.4500 (median $0.0580): a 45x spread for the same request.
- Fastest measured model: Recraft V4.1 Flash at a median 1 s.
- Price and speed frontier (no other measured model is both cheaper and faster): Recraft V4.1 Flash ($0.0105, 1 s).

## Measured image models (price and render time)

| Model | Maker | USD per image | USD per 1,000 | Edits | Median | p90 | Runs (30 d) |
|---|---|---|---|---|---|---|---|
| Recraft V4.1 Flash (`recraft/recraft-v4.1-flash`) | Recraft | $0.0105 | $10.50 | no | 1 s | 2 s | 10 |
| Nano Banana 2 (Gemini 3.1 Flash Image) (`google/gemini-3.1-flash-image`) | Google | $0.1161 | $116.10 | yes | 9 s | 13 s | 8 |
| MAI-Image-2.7 Flash (`microsoft/mai-image-2.7-flash`) | Microsoft | $0.0193 | $19.35 | yes | 11 s | 12 s | 10 |
| Hy Image 3.5 Preview (`tencent/hy-image-v3.5-preview`) | Tencent | $0.0360 | $36.00 | yes | 11 s | 14 s | 14 |
| Nano Banana 3 (`google/gemini-nano-banana-3`) | Google | $0.0580 | $58.05 | yes | 11 s | 23 s | 12 |
| FLUX 3 Image Klein (`black-forest-labs/flux-3-image-klein`) | Black Forest Labs | $0.0135 | $13.50 | yes | 12 s | 18 s | 22 |
| Nano Banana 2.1 (`google/gemini-nano-banana-2.1`) | Google | $0.0580 | $58.05 | yes | 15 s | 23 s | 940 |
| GPT Image 2.5 Sunburst (`openai/gpt-image-2.5-sunburst`) | OpenAI | $0.0232 | $23.22 | yes | 20 s | 44 s | 67 |
| Seedream 5.5 (`bytedance-seed/seedream-5-5`) | ByteDance | $0.0300 | $30.00 | yes | 22 s | 29 s | 57 |
| MAI-Image-2.7 (`microsoft/mai-image-2.7`) | Microsoft | $0.0658 | $65.79 | yes | 23 s | 24 s | 8 |
| GPT Image 2.6 Sunburst (`openai/gpt-image-2.6-sunburst`) | OpenAI | $0.0375 | $37.49 | yes | 25 s | 45 s | 61 |
| GPT Image 2 (`openai/gpt-image-2`) | OpenAI | $0.0580 | $58.05 | yes | 32 s | 36 s | 10 |
| Seedream 5.0 Pro (`bytedance-seed/seedream-5-0-pro`) | ByteDance | $0.0675 | $67.50 | yes | 38 s | 85 s | 22 |

## Every image model by price

| Model | Maker | USD per image | USD per 1,000 | Edits | Median | p90 | Runs (30 d) |
|---|---|---|---|---|---|---|---|
| HY-World 2.1 Panorama (`tencent/hy-world-2.1-panorama`) | Tencent | $0.0100 | $10.02 | no |  |  |  |
| Recraft V4.1 Flash V2 (`recraft/recraft-v4.1-flash-v2`) | Recraft | $0.0105 | $10.50 | no |  |  |  |
| Recraft V4.1 Flash (`recraft/recraft-v4.1-flash`) | Recraft | $0.0105 | $10.50 | no | 1 s | 2 s | 10 |
| FLUX 3.1 Image (`black-forest-labs/flux-3-1-image`) | Black Forest Labs | $0.0112 | $11.25 | yes |  |  |  |
| FLUX 3 Image Klein (`black-forest-labs/flux-3-image-klein`) | Black Forest Labs | $0.0135 | $13.50 | yes | 12 s | 18 s | 22 |
| Muse Image (`meta/muse-image`) | Meta | $0.0150 | $15.00 | yes |  |  |  |
| MAI-Image-2.7 Flash (`microsoft/mai-image-2.7-flash`) | Microsoft | $0.0193 | $19.35 | yes | 11 s | 12 s | 10 |
| FLUX.2 Klein 4B (`black-forest-labs/flux.2-klein-4b`) | Black Forest Labs | $0.0210 | $21.00 | yes |  |  |  |
| Krea 2 Medium Turbo (`krea/krea-2-medium-turbo`) | Krea | $0.0225 | $22.50 | yes |  |  |  |
| GPT Image 2.5 Sunburst (`openai/gpt-image-2.5-sunburst`) | OpenAI | $0.0232 | $23.22 | yes | 20 s | 44 s | 67 |
| Seedream 5.0 Flash (`bytedance-seed/seedream-5-0-flash`) | ByteDance | $0.0270 | $27.00 | yes |  |  |  |
| Qwen Image 2.1 Turbo (`qwen/qwen-image-2.1-turbo`) | Qwen | $0.0276 | $27.60 | yes |  |  |  |
| Riverflow V2.5 Fast (`sourceful/riverflow-v2.5-fast`) | Sourceful | $0.0285 | $28.50 | yes |  |  |  |
| Seedream 5.5 (`bytedance-seed/seedream-5-5`) | ByteDance | $0.0300 | $30.00 | yes | 22 s | 29 s | 57 |
| Riverflow V2 Fast (`sourceful/riverflow-v2-fast`) | Sourceful | $0.0300 | $30.00 | yes |  |  |  |
| MiniMax H3 Image (`minimax/minimax-h3-image`) | MiniMax | $0.0320 | $31.97 | yes |  |  |  |
| Recraft V2 (`recraft/recraft-v2`) | Recraft | $0.0330 | $33.00 | no |  |  |  |
| Hy Image 3.5 Preview (`tencent/hy-image-v3.5-preview`) | Tencent | $0.0360 | $36.00 | yes | 11 s | 14 s | 14 |
| MAI-Image-2.6 Flash (`microsoft/mai-image-2.6-flash`) | Microsoft | $0.0368 | $36.77 | yes |  |  |  |
| GPT Image 2.6 Sunburst (`openai/gpt-image-2.6-sunburst`) | OpenAI | $0.0375 | $37.49 | yes | 25 s | 45 s | 61 |
| GPT Image 2.6 Flare (`openai/gpt-image-2.6-flare`) | OpenAI | $0.0375 | $37.49 | yes |  |  |  |
| Qwen Image 3 (`qwen/qwen-image-3`) | Qwen | $0.0450 | $45.00 | yes |  |  |  |
| Krea 2 Medium (`krea/krea-2-medium`) | Krea | $0.0450 | $45.00 | yes |  |  |  |
| FLUX.2 Pro (`black-forest-labs/flux.2-pro`) | Black Forest Labs | $0.0450 | $45.00 | yes |  |  |  |
| Recraft V4 Styles (`recraft/recraft-v4-styles`) | Recraft | $0.0525 | $52.50 | yes |  |  |  |
| Seedream 5.0 Lite (`bytedance-seed/seedream-5-0-lite`) | ByteDance | $0.0525 | $52.50 | yes |  |  |  |
| Recraft V4.1 Utility (`recraft/recraft-v4.1-utility`) | Recraft | $0.0525 | $52.50 | yes |  |  |  |
| Recraft V4.1 (`recraft/recraft-v4.1`) | Recraft | $0.0525 | $52.50 | yes |  |  |  |
| Nano Banana 3 (`google/gemini-nano-banana-3`) | Google | $0.0580 | $58.05 | yes | 11 s | 23 s | 12 |
| MiniMax H3 Image Highspeed (`minimax/minimax-h3-image-highspeed`) | MiniMax | $0.0580 | $57.98 | yes |  |  |  |
| Nano Banana 2.1 (`google/gemini-nano-banana-2.1`) | Google | $0.0580 | $58.05 | yes | 15 s | 23 s | 940 |
| GPT Image 2.5 Flare (`openai/gpt-image-2.5-flare`) | OpenAI | $0.0580 | $58.05 | yes |  |  |  |
| Nano Banana 2 Lite (Gemini 3.1 Flash Lite Image) (`google/gemini-3.1-flash-lite-image`) | Google | $0.0580 | $58.05 | yes |  |  |  |
| GPT Image 2 (`openai/gpt-image-2`) | OpenAI | $0.0580 | $58.05 | yes | 32 s | 36 s | 10 |
| GPT-5.4 Image 2 (`openai/gpt-5.4-image-2`) | OpenAI | $0.0580 | $58.05 | yes |  |  |  |
| Nano Banana (Gemini 2.5 Flash Image) (`google/gemini-2.5-flash-image`) | Google | $0.0580 | $58.05 | yes |  |  |  |
| MAI-Image-2.6 (`microsoft/mai-image-2.6`) | Microsoft | $0.0584 | $58.37 | yes |  |  |  |
| Qwen Image 3 Pro (`qwen/qwen-image-3-pro`) | Qwen | $0.0600 | $60.00 | yes |  |  |  |
| Recraft V4 (`recraft/recraft-v4`) | Recraft | $0.0600 | $60.00 | yes |  |  |  |
| Recraft V3 (`recraft/recraft-v3`) | Recraft | $0.0600 | $60.00 | yes |  |  |  |
| Seedream 4.5 (`bytedance-seed/seedream-4.5`) | ByteDance | $0.0600 | $60.00 | yes |  |  |  |
| MAI-Image-2.7 (`microsoft/mai-image-2.7`) | Microsoft | $0.0658 | $65.79 | yes | 23 s | 24 s | 8 |
| Seedream 5.0 Pro (`bytedance-seed/seedream-5-0-pro`) | ByteDance | $0.0675 | $67.50 | yes | 38 s | 85 s | 22 |
| Qwen Image 2.1 Pro (`qwen/qwen-image-2.1-pro`) | Qwen | $0.0690 | $69.00 | yes |  |  |  |
| FLUX 3 Image (`black-forest-labs/flux-3-image`) | Black Forest Labs | $0.0720 | $72.00 | yes |  |  |  |
| Recraft V4 Styles Vector (`recraft/recraft-v4-styles-vector`) | Recraft | $0.0750 | $75.00 | yes |  |  |  |
| K3 Edit (`krea/k3-edit`) | Krea | $0.0900 | $90.00 | yes |  |  |  |
| Grok Imagine Image 2.0 (`x-ai/grok-imagine-image-2.0`) | xAI | $0.0900 | $90.01 | yes |  |  |  |
| Krea 2 Large (`krea/krea-2-large`) | Krea | $0.0900 | $90.00 | yes |  |  |  |
| FLUX.2 Flex (`black-forest-labs/flux.2-flex`) | Black Forest Labs | $0.0900 | $90.00 | yes |  |  |  |
| FLUX.2 Max (`black-forest-labs/flux.2-max`) | Black Forest Labs | $0.1050 | $105.00 | yes |  |  |  |
| Nano Banana 2 (Gemini 3.1 Flash Image) (`google/gemini-3.1-flash-image`) | Google | $0.1161 | $116.10 | yes | 9 s | 13 s | 8 |
| Nano Banana 2 (Gemini 3.1 Flash Image Preview) (`google/gemini-3.1-flash-image-preview`) | Google | $0.1161 | $116.10 | yes |  |  |  |
| Recraft V4.1 Vector (`recraft/recraft-v4.1-vector`) | Recraft | $0.1200 | $120.00 | yes |  |  |  |
| Recraft V4 Vector (`recraft/recraft-v4-vector`) | Recraft | $0.1200 | $120.00 | yes |  |  |  |
| Recraft V4 Styles Pro (`recraft/recraft-v4-styles-pro`) | Recraft | $0.1500 | $150.00 | yes |  |  |  |
| Recraft V4 Styles Pro Vector (`recraft/recraft-v4-styles-pro-vector`) | Recraft | $0.1800 | $180.00 | yes |  |  |  |
| Riverflow V2.6 Pro (`sourceful/riverflow-v2.6-pro`) | Sourceful | $0.1950 | $195.00 | yes |  |  |  |
| Riverflow V2.5 Pro (`sourceful/riverflow-v2.5-pro`) | Sourceful | $0.1950 | $195.00 | yes |  |  |  |
| Riverflow V2 Pro (`sourceful/riverflow-v2-pro`) | Sourceful | $0.2250 | $225.00 | yes |  |  |  |
| Nano Banana Pro (Gemini 3 Pro Image) (`google/gemini-3-pro-image`) | Google | $0.2322 | $232.20 | yes |  |  |  |
| Nano Banana Pro (Gemini 3 Pro Image Preview) (`google/gemini-3-pro-image-preview`) | Google | $0.2322 | $232.20 | yes |  |  |  |
| Recraft V4.1 Utility Pro (`recraft/recraft-v4.1-utility-pro`) | Recraft | $0.3150 | $315.00 | yes |  |  |  |
| Recraft V4.1 Pro (`recraft/recraft-v4.1-pro`) | Recraft | $0.3150 | $315.00 | yes |  |  |  |
| Recraft V4 Pro (`recraft/recraft-v4-pro`) | Recraft | $0.3750 | $375.00 | yes |  |  |  |
| Recraft V4.1 Pro Vector (`recraft/recraft-v4.1-pro-vector`) | Recraft | $0.4500 | $450.00 | yes |  |  |  |
| Recraft V4 Pro Vector (`recraft/recraft-v4-pro-vector`) | Recraft | $0.4500 | $450.00 | yes |  |  |  |

## Key findings

- 33 video models priced per second; 11 have enough production runs for a render time.
- Per-second prices start at $0.007 (median entry price $0.101), so a 60-second minute of finished video at the cheapest setting costs from $0.45.
- Fastest measured model: HeyGen Video at a median 14 s per clip.
- Price and speed frontier: mischief 1 ($0.007/s, 18 s), HeyGen Video ($0.030/s, 14 s).

## Measured video models (price and render time)

| Model | Maker | USD/s from | USD/s 1080p | USD/min 720p | Length | Audio | Median | p90 | Runs (30 d) |
|---|---|---|---|---|---|---|---|---|---|
| HeyGen Video (`heygen/heygen-video-1`) | Heygen | $0.030 | $0.113 |  | 5 to 30 s | yes | 14 s | 25 s | 65 |
| mischief 1 (`tbc/mischief-1`) | Tbc | $0.007 |  | $0.90 | 3 to 5 s | no | 18 s | 20 s | 44 |
| Grok Imagine Video 1.5 Lite (`x-ai/grok-imagine-video-1.5-lite`) | xAI | $0.030 | $0.210 | $2.70 | 1 to 15 s | yes | 32 s | 36 s | 203 |
| Veo 3.1 Lite (`google/veo-3.1-lite`) | Google | $0.075 | $0.075 | $2.70 | 4 to 8 s | yes | 48 s | 91 s | 320 |
| Wan 3.0 Prime (`alibaba/wan-3.0-prime`) | Alibaba | $0.102 | $0.420 | $12.60 | 2 to 30 s | yes | 58 s | 87 s | 95 |
| Seedance 2.5 Flash (`bytedance/seedance-2.5-flash`) | ByteDance | $0.101 |  | $13.61 | 4 to 30 s | yes | 65 s | 119 s | 22 |
| Gemini Omni 1.2 Flash (`google/gemini-omni-1.2-flash`) | Google | $0.035 |  | $2.09 | 3 to 15 s | yes | 81 s | 262 s | 30 |
| Seedance 2.0 Mini (`bytedance/seedance-2.0-mini`) | ByteDance | $0.050 |  | $6.80 | 4 to 15 s | yes | 114 s | 140 s | 60 |
| Wan 3.0 (`alibaba/wan-3.0`) | Alibaba | $0.075 | $0.300 | $9.00 | 2 to 30 s | yes | 159 s | 323 s | 266 |
| Seedance 2.0 (`bytedance/seedance-2.0`) | ByteDance | $0.101 | $0.561 | $13.61 | 4 to 15 s | yes | 181 s | 233 s | 12 |
| HappyWan (`alibaba/happywan`) | Alibaba | $0.075 | $0.300 | $9.00 | 2 to 45 s | yes | 336 s | 513 s | 17 |

## Every video model by entry price per second

| Model | Maker | USD/s from | USD/s 1080p | USD/min 720p | Length | Audio | Median | p90 | Runs (30 d) |
|---|---|---|---|---|---|---|---|---|---|
| mischief 1 (`tbc/mischief-1`) | Tbc | $0.007 |  | $0.90 | 3 to 5 s | no | 18 s | 20 s | 44 |
| Grok Imagine Video 1.5 Lite (`x-ai/grok-imagine-video-1.5-lite`) | xAI | $0.030 | $0.210 | $2.70 | 1 to 15 s | yes | 32 s | 36 s | 203 |
| HeyGen Video (`heygen/heygen-video-1`) | Heygen | $0.030 | $0.113 |  | 5 to 30 s | yes | 14 s | 25 s | 65 |
| Gemini Omni 1.2 Flash (`google/gemini-omni-1.2-flash`) | Google | $0.035 |  | $2.09 | 3 to 15 s | yes | 81 s | 262 s | 30 |
| Gemini Omni 1.1 Flash (`google/gemini-omni-1.1-flash`) | Google | $0.035 |  | $2.09 | 3 to 10 s | yes |  |  |  |
| FLUX Video Edit (`black-forest-labs/flux-video-edit`) | Black Forest Labs | $0.045 |  | $2.70 |  | no |  |  |  |
| FLUX Video Upscale (`black-forest-labs/flux-video-upscale`) | Black Forest Labs | $0.048 |  | $2.90 |  | no |  |  |  |
| Seedance 2.0 Mini (`bytedance/seedance-2.0-mini`) | ByteDance | $0.050 |  | $6.80 | 4 to 15 s | yes | 114 s | 140 s | 60 |
| HappyWan (`alibaba/happywan`) | Alibaba | $0.075 | $0.300 | $9.00 | 2 to 45 s | yes | 336 s | 513 s | 17 |
| Avatar 6 Turbo (`heygen/heygen-avatar-6-turbo`) | Heygen | $0.075 | $0.075 |  |  | no |  |  |  |
| H3 Max (`minimax/hailuo-3-max`) | MiniMax | $0.075 |  |  | 5 to 15 s | no |  |  |  |
| Wan 3.0 (`alibaba/wan-3.0`) | Alibaba | $0.075 | $0.300 | $9.00 | 2 to 30 s | yes | 159 s | 323 s | 266 |
| Avatar IV (`heygen/avatar-iv`) | Heygen | $0.075 | $0.075 | $4.50 |  | no |  |  |  |
| Grok Imagine Video (`x-ai/grok-imagine-video`) | xAI | $0.075 |  | $6.30 | 1 to 15 s | yes |  |  |  |
| Veo 3.1 Lite (`google/veo-3.1-lite`) | Google | $0.075 | $0.075 | $2.70 | 4 to 8 s | yes | 48 s | 91 s | 320 |
| Seedance 2.0 Fast (`bytedance/seedance-2.0-fast`) | ByteDance | $0.081 |  | $10.89 | 4 to 15 s | yes |  |  |  |
| Seedance 2.5 Flash (`bytedance/seedance-2.5-flash`) | ByteDance | $0.101 |  | $13.61 | 4 to 30 s | yes | 65 s | 119 s | 22 |
| Seedance 2.0 (`bytedance/seedance-2.0`) | ByteDance | $0.101 | $0.561 | $13.61 | 4 to 15 s | yes | 181 s | 233 s | 12 |
| HappyWan Prime (`alibaba/happywan-prime`) | Alibaba | $0.102 | $0.420 | $12.60 | 2 to 45 s | yes |  |  |  |
| Wan 3.0 Prime (`alibaba/wan-3.0-prime`) | Alibaba | $0.102 | $0.420 | $12.60 | 2 to 30 s | yes | 58 s | 87 s | 95 |
| Grok Imagine Video 1.5 (`x-ai/grok-imagine-video-1.5`) | xAI | $0.120 | $0.375 | $12.60 | 1 to 15 s | yes |  |  |  |
| Hailuo 2.3 (`minimax/hailuo-2.3`) | MiniMax | $0.123 | $0.123 |  | 6 to 10 s | no |  |  |  |
| HappyHorse 1.1 (`alibaba/happyhorse-1.1`) | Alibaba | $0.148 | $0.192 | $8.89 | 3 to 15 s | yes |  |  |  |
| HappyHorse 1.0 (`alibaba/happyhorse-1.0`) | Alibaba | $0.148 | $0.254 | $8.89 | 3 to 15 s | yes |  |  |  |
| Avatar 6 (`heygen/heygen-avatar-6`) | Heygen | $0.150 | $0.150 |  |  | no |  |  |  |
| Veo 3.1 Fast (`google/veo-3.1-fast`) | Google | $0.150 | $0.150 | $7.20 | 4 to 8 s | yes |  |  |  |
| Seedance 2.5 (`bytedance/seedance-2.5`) | ByteDance | $0.154 | $0.853 | $20.80 | 4 to 30 s | yes |  |  |  |
| FLUX 3.1 Video (`black-forest-labs/flux-3-1-video`) | Black Forest Labs | $0.180 | $0.330 | $10.80 | 5 to 20 s | yes |  |  |  |
| Gen-4.5 (`runway/gen-4.5`) | Runway | $0.180 |  | $10.80 | 2 to 10 s | no |  |  |  |
| H3 (`minimax/hailuo-3`) | MiniMax | $0.195 |  |  | 5 to 15 s | yes |  |  |  |
| FLUX 3 Video (`black-forest-labs/flux-3-video`) | Black Forest Labs | $0.255 | $0.435 | $15.30 | 5 to 20 s | yes |  |  |  |
| Aleph 2.0 (`runway/aleph-2`) | Runway | $0.420 |  | $25.20 |  | no |  |  |  |
| Veo 3.1 (`google/veo-3.1`) | Google | $0.600 | $0.300 | $18.00 | 4 to 8 s | yes |  |  |  |

## Voice and music models

| Model | Maker | USD | Median | p90 | Runs (30 d) |
|---|---|---|---|---|---|
| Lyria 3 Clip Preview (`google/lyria-3-clip-preview`) | Google | $0.0600 per generation |  |  |  |
| Lyria 3 Pro Preview (`google/lyria-3-pro-preview`) | Google | $0.1200 per generation | 33 s | 45 s | 236 |
| GPT Audio (`openai/gpt-audio`) | OpenAI | $0.1256 per minute | 2 s | 4 s | 22 |
| GPT Audio Mini (`openai/gpt-audio-mini`) | OpenAI | $0.0059 per minute | 4 s | 14 s | 78 |

## Method

- **Prices** are the listed USD prices on GenMagic on 2026-12-13, read from the public model list (https://genmagic.co/api/v1/models). Image prices are per image at the model's default size; video prices are per second of finished video (from the cheapest resolution, and at 1080p where offered); audio is per generation or per minute as noted. Nothing is charged for a failed generation.
- **Render times** are wall-clock seconds from the API request to the finished result, for completed customer runs on GenMagic in the 30 days before 2026-12-13 (https://genmagic.co/api/models/speed). A model appears with a time once it has at least 8 completed runs from at least 2 accounts; the rest show only a price. Times are what a production caller waited, queueing included, so they are not a lab measurement of the model alone. Video times depend on the clip length and resolution each customer chose.
- **No synthetic load was generated** for this snapshot: every time comes from real traffic, every price from the live list.
- Refresh it yourself at any time: both sources are public JSON and need no key.


## Use these models from code

Every model here runs through one OpenAI-compatible endpoint, so the official OpenAI SDKs work by changing the base URL:

```python
from openai import OpenAI
client = OpenAI(base_url="https://genmagic.co/api/v1", api_key="YOUR_GENMAGIC_KEY")
img = client.images.generate(model="recraft/recraft-v4.1-flash", prompt="studio photo of a ceramic mug on oak")
print(img.data[0].url)
```

Video is asynchronous: `POST /api/v1/videos` starts a job and `GET /api/v1/videos/{id}` returns it when finished (OpenAI's Videos API shape also works).

Live versions of these tables: [image API prices](https://genmagic.co/image-api-pricing?utm_source=npm&utm_medium=benchmark&utm_campaign=benchmarks-2026-12), [video API prices](https://genmagic.co/video-api-pricing?utm_source=npm&utm_medium=benchmark&utm_campaign=benchmarks-2026-12), [render times](https://genmagic.co/models/speed?utm_source=npm&utm_medium=benchmark&utm_campaign=benchmarks-2026-12).
