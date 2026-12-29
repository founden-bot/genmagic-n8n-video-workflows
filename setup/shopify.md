# Create three product video variations from a Shopify photo with GenMagic and Drive

## Quick overview
Make three vertical product clips for a new Shopify product. Compare a close-up, a side move and a pullback, all starting from the same product photograph.

## How it works
1. Shopify supplies the new product ID and the original photo. The workflow pairs that photo with three camera moves.
2. GenMagic estimates the full batch. The workflow checks the price and available credit. By default it ends after the estimate.
3. When enabled, it submits 5-second 9:16 clips with a per-run spending limit and waits up to ten minutes.
4. Once all shots are ready, it saves each MP4 to Drive and logs its cost. If a batch stops or times out, check it by ID before starting another run.

## Setup
1. Connect your Shopify store in **When Shopify adds a product**. Create a test product with a public product photo. Products without a photo stop before pricing.
2. Install the verified GenMagic node with Batch support (0.2.0 or later). Add your [GenMagic API key](https://genmagic.co/get-api-key?utm_source=github&utm_medium=n8n&utm_campaign=studio-cuts-shopify) to the three GenMagic steps.
3. Connect Drive and Sheets. Choose the destination folder and a Clips tab. Name the columns batch_id, shot, job_id, model, cost_usd, drive_file, in that order.
4. Run a test and open **Quote the batch**. Only after checking the cost, edit **Prepare product shots**, set the limit in cents and switch render to true. Each trigger can then spend credit. Keep execution data private.

## Requirements
Use Shopify with Product Created access, a GenMagic account with credit for renders, Google Drive and Google Sheets.

## Customization
Edit the camera directions in **Prepare product shots**. Keep just one direction for a single test clip. Each new product event can start another paid run once enabled.
