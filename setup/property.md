# Animate listing photos into room clips with GenMagic, Google Drive and Sheets

## Quick overview
Turn up to three real room photos into separate six-second landscape clips for a property edit. A private form keeps each room tied to its source photograph.

## How it works
1. A password-protected form accepts a listing reference and room photos. Each photo becomes the opening frame of its own clip.
2. GenMagic estimates the full batch. The workflow checks the price and available credit. By default it ends after the estimate.
3. When enabled, it submits 6-second 16:9 clips with a per-run spending limit and waits up to ten minutes.
4. Once all shots are ready, it saves each MP4 to Drive and logs its cost. If a batch stops or times out, check it by ID before starting another run.

## Setup
1. Choose Basic Auth credentials for **When photos arrive**. Enter a short listing reference and one to three direct HTTPS image URLs. Use photos you can share with GenMagic.
2. Install the verified GenMagic node with Batch support (0.2.0 or later). Add your [GenMagic API key](https://genmagic.co/get-api-key?utm_source=github&utm_medium=n8n&utm_campaign=studio-cuts-property) to the three GenMagic steps.
3. Connect Drive and Sheets. Choose the destination folder and a Clips tab. Name the columns batch_id, shot, job_id, model, cost_usd, drive_file, in that order.
4. Run a test and open **Quote the batch**. Only after checking the cost, edit **Prepare room shots**, set the limit in cents and switch render to true. Each trigger can then spend credit. Keep execution data private.

## Requirements
Use a private n8n form with Basic Auth, a GenMagic account with credit for renders, Google Drive and Google Sheets.

## Customization
Change the motion in **Prepare room shots**. Start with one room. Compare every output with the source photo and discard any clip that changes the property.
