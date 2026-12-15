# When the font is the largest file in an HTML5 ad ZIP

Start with the complete archive size and the delivery limit. Then rank the members by their **compressed bytes inside the ZIP**. If a font leads the list, send that measurement to the designer before asking for an image optimization pass.

## A worked handoff

These numbers describe one fictional banner. The 150 KiB limit is an example. Use your destination’s actual ZIP limit.

| Check | Bytes |
| --- | ---: |
| Complete ZIP | 187,216 |
| Delivery limit | 153,600 |
| Over the limit | 33,616 |
| `fonts/brand.woff2` compressed | 160,000 |
| `assets/background.jpg` compressed | 19,000 |
| Other members compressed | 7,000 |
| Headers and directory | 1,216 |

On this layout, the font by itself already exceeds the budget by **6,400 bytes** at its current packed size. Even if the background contributed zero compressed data, the other current bytes would still total **168,216**, or **14,616 bytes over**. A new ZIP can have different member compression and overhead, so rebuild it to measure the actual result.

Send this with the archive:

> The ZIP is 187,216 bytes against a 153,600-byte limit. The packed font takes 160,000 bytes and the background 19,000. Can we use a licensed smaller font file or an approved fallback? Please send back a complete ZIP so I can recheck its size and review text wrapping, glyphs, and appearance in the preview.

## Run the same check on your creative

1. Measure your actual complete ZIP in bytes. On a machine with Info-ZIP, run `wc -c < creative.zip` for the complete file and `unzip -v creative.zip` to list the members. The `Size` column shows compressed member bytes. The `Length` column shows uncompressed bytes.
2. Rank the packed files from largest to smallest. Include fonts, images, scripts and other assets. Use the complete file size for the delivery decision because the member table omits archive overhead.
3. After the chosen edit, rebuild the ZIP, measure its complete size, and preview the creative in the destination’s QA environment.

For a case where the images drive the overage, compare the actual measurements, sample ZIP, and free local CreativePack preflight. [Measured image-heavy example](https://github.com/israeldi/creativepack-optimize-action/blob/285481bc980d7e8084e6ed184186864d75b23930/docs/zip-preflight-example.md) · [51-second walkthrough](https://israeldi.github.io/products/creativepack-zip-preflight/)

Written by Israel Diego, maintainer of CreativePack. This example uses invented figures and contains no font files or customer creative.
