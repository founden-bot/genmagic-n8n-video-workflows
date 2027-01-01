# Price a video order from Google Sheets in n8n

[Import the workflow](https://raw.githubusercontent.com/founden-bot/genmagic-n8n-video-workflows/main/production/compare-video-batches.json) · [Sample shot list](sample-shots.csv) · [n8n's exported quote](sample-quote.csv) · [Get a key for the first clip](https://genmagic.co/get-api-key?utm_source=github&utm_medium=n8n&utm_campaign=video-rows&model=google%2Fveo-3.1-lite)

Open a blank n8n workflow. Choose **Import from URL** in the menu and paste the workflow address above. Execute once. The sample uses only built-in nodes and public prices. No account or payment with GenMagic is needed.

## Can I make all 24 shots for $10?

These two lists each have 24 kitchen products and a $10 budget. In both tests the allowance covers three additional successful takes at the model's highest per-clip price on that list. No video was ordered. The CSV files are the exports from n8n on January 1, 2027. Rerun to check current prices.

| Model | First shot | All 24 | With 3 retakes | Budget left or needed |
| --- | ---: | ---: | ---: | ---: |
| Veo 3.1 Lite | $0.27 | $6.48 | $7.29 | $2.71 left |
| Seedance 2.0 Mini | $0.369 | $8.856 | $9.963 | $0.037 left |
| Wan 3.0 | $0.54 | $12.96 | $14.58 | $4.58 needed |

Each shot here lasts six seconds, with no opening photo or sound, at 720p. For real product imagery, supply a photo for each item. A text description alone will not preserve a product's exact appearance.

### What changes with sound, photos and longer shots?

The [mixed list](mixed-shots.csv) starts with nine four-second shots with photos and sound, then ten eight-second shots and five six-second shots. The illustrative photo addresses are for price checks only. Replace them with images you own before making any clips.

| Model | All 24 | With 3 retakes | What fits in $10 |
| --- | ---: | ---: | --- |
| Veo 3.1 Lite | $7.65 | $8.73 | Order and retakes |
| Seedance 2.0 Mini | $8.979 | $10.455 | Order only |
| Wan 3.0 | $13.14 | $15.30 | Neither |

[Mixed list quote](mixed-quote.csv). Clip times in both exports are measured across recent clips on the model. The median is the time by which half finished. The 90th percentile is the time by which nine in ten finished. Neither tells you how long an entire list will take.

## Use your own list

1. Import either CSV into Google Sheets or use your own tab. Supply a unique **sku** and a **prompt** for each of 1 to 100 rows. You may add **seconds** (4, 6 or 8), **sound** (TRUE or FALSE) and **photo_url** (a public HTTPS opening photo). Leave out any products you do not want priced.
2. Connect Google Sheets in **Read the shot list**. Set **sheet_url**, **sheet_tab**, **budget_usd** and **extra_takes** in **Set the production budget**. Leave the URL empty for the example.
3. Run and inspect **Compare cost against budget**, then download **video-budget.csv** from **Export the comparison**. To keep a dated copy, connect **File the quote in Drive**, select a folder and set **save_to_drive** to true.
4. Only model IDs, counts and video settings go to the price endpoint. The CSV omits prompts, IDs and photos. Your n8n execution history may contain the original input.

## Check the first shot on your account

[Import the first-shot workflow](https://raw.githubusercontent.com/founden-bot/genmagic-n8n-video-workflows/main/production/check-first-shot.json) to check one example on Veo. It starts with **Estimate Only** on and a limit of 27 cents. Connect a GenMagic API credential to the middle node and execute. The last step reports the price, whether your balance covers it and whether you placed an order. We checked it in n8n with GenMagic 0.5.2 and 0.6.0. Both returned $0.27 with no order. Keep the workflow and execution history private.

For another model, use its **get_key** link in the CSV. Save the key in an n8n credential. Keep keys out of workflow JSON and sheets.

With **GenMagic 0.6.0 or later**, connect a group of rows with the same settings to **Batch > Make Videos From Rows**. Select the model, seconds, shape and sound. Match the prompt, ID and optional photo columns. Keep **First Row Only** selected and **Start Rendering** off to check the price and balance.

With an earlier node that supports **Batch > Create**, select video, the same model, length, shape, audio and 720p. Turn **Estimate Only** on before running. For the six-second sample, paste this in **Items (JSON)**.

```json
[
  {
    "custom_id": "table-01",
    "prompt": "Slow camera push toward a slate blue teapot on an oak table. Late sunlight crosses the surface. Keep the product still and centered."
  }
]
```

Check the output before spending. A $5 top-up covers a $0.27 first clip from a zero balance. A $10 top-up covers all 24 on Veo. You can order up to 12 items per batch before purchase, up to 100 after one top-up or with a plan. The credit purchase and the price of an individual clip are separate.

Only when you are ready, set a spending limit in whole cents and enable rendering (or disable **Estimate Only** for **Create**). Use **Batch > Get** with the returned ID. Check that the product, framing and movement look right before ordering more. Keep the input order fixed, omit the first shot from the next order and submit each group of settings separately.
