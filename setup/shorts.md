# Create daily vertical clips from a Google Sheets shot list with GenMagic and Drive

## Quick overview
Schedule the shots for a faceless Short in Google Sheets. On the chosen day, prepare up to twelve separate vertical video clips and file them in Drive for editing.

## How it works
1. Once a day the workflow reads the Shots tab and selects only rows dated today. A day without rows ends there.
2. GenMagic estimates the full batch. The workflow checks the price and available credit. By default it ends after the estimate.
3. When enabled, it submits 6-second 9:16 clips with a per-run spending limit and waits up to ten minutes.
4. Once all shots are ready, it saves each MP4 to Drive and logs its cost. If a batch stops or times out, check it by ID before starting another run.

## Setup
1. Connect Google Sheets. Create a **Shots** tab with plain text columns day, shot and prompt. Use dates like 2027-01-15 in the workflow timezone. Enter one row per shot, with unique short names.
2. Install the verified GenMagic node with Batch support (0.2.0 or later). Add your [GenMagic API key](https://genmagic.co/get-api-key?utm_source=github&utm_medium=n8n&utm_campaign=studio-cuts-shorts) to the three GenMagic steps.
3. Connect Drive and Sheets. Choose the destination folder and a Clips tab. Name the columns batch_id, shot, job_id, model, cost_usd, drive_file, in that order.
4. Run a test and open **Quote the batch**. Only after checking the cost, edit **Prepare daily shots**, set the limit in cents and switch render to true. Each trigger can then spend credit. Keep execution data private.

## Requirements
Use a dated Google Sheets shot list, a GenMagic account with credit for renders, Google Drive and Google Sheets.

## Customization
Change the time in **Daily schedule** and review the workflow timezone. Remove processed rows before a manual rerun on the same day. Assemble the clips in your editor.
