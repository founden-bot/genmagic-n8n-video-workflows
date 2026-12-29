# Make one ad into a version for every presenter or product

## Quick overview
You have one ad that works. Give its link and a list of pictures, and get one MP4 for each picture: the same shots, room and movement, with that person or product in it.

## How it works
1. **Your ad** holds the link to the ad, your list of versions and the most one version may cost.
2. **One per version** turns every line of the list into its own request.
3. **Make this version** starts them. A version that is refused, or that would cost more than your limit, does not stop the others.
4. The workflow checks every 45 seconds. **The versions** then gives you each video in its **data** field, with its name, link and cost. A refused or failed version is listed with the reason and costs nothing.

## Setup
1. Install the GenMagic node (n8n-nodes-genmagic) and add your [GenMagic API key](https://genmagic.co/get-api-key?utm_source=github&utm_medium=n8n&utm_campaign=one-ad-many-presenters). Choose that credential in **Make this version** and **Is it ready?**.
2. In **Your ad**, put the public link to your ad: MP4, MOV or WebM, 4 to 30 seconds.
3. Write one line per version, with `|` between the parts:

   ```
   mug | https://example.com/mug.png | Replace the bottle in her hand with the mug in the picture.
   anna | https://example.com/anna.jpg | Replace the presenter with the woman in the picture.
   ```

4. Set `max_cost_cents`. It is the limit for each version, so ten lines can cost ten times that amount.
5. Run it with one line first. Most versions take two to five minutes.

## Cost
A version of a 10-second ad cost $1.18 at 720p with sound in December 2026 ($0.1179 a second). The current price is in the [model list](https://genmagic.co/api/v1/models).

## Requirements
A GenMagic account with credit. Use only videos you have the rights to, and only pictures of adults who agreed to appear in your ad.

## Customization
Add a Google Drive, Slack or ad platform node after **The versions**. To make a single version from the node itself, use **Video > Edit** (from version 0.5.0). More examples, and the same thing without n8n: [replace a person or product in a video](https://genmagic.co/replace-person-in-video?utm_source=github&utm_medium=n8n&utm_campaign=one-ad-many-presenters).
