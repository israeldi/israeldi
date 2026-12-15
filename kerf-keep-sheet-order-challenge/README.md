# Same parts, one extra sheet

Compare two first-fit layouts for two 30-inch and two 60-inch panels. Each panel spans the 48-inch usable width of a sheet. The usable sheet length is 96 inches. One 1/8-inch kerf is charged per panel because each panel leaves material after its cut.

| Order | Sheet layouts, in inches | Sheets needed | Combined unused length |
| --- | --- | ---: | ---: |
| Short panels first | 30 + 30, 60, 60 | 3 | 107.5 in |
| Long panels first | 60 + 30, 60 + 30 | 2 | 11.5 in |

The first-fit rule places a panel on the first existing sheet with enough room for its length and cut. A sheet with both short panels has 35.75 inches left. Neither 60-inch panel will fit there. Starting with the long panels leaves enough room for one 30-inch panel on each sheet. Each pair uses 90.25 inches, including two kerfs, leaving 5.75 inches on each sheet.

[Try both sheet layouts in your browser](https://israeldi.github.io/kerf-keep/sheet-order-challenge/). For an offline copy, download [index.html](index.html) and open it in a browser. Both versions support keyboard controls. The example runs offline from this one file.

This example holds width, rotation, material and grain fixed. It illustrates one case where the order changes the stock count. Real sheet layouts can have additional constraints. [Try the related offcut sizing challenge](https://israeldi.github.io/kerf-keep/offcut-fit-challenge/)
