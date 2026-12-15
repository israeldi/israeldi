# Two cells show `#REF!`. Which one is an error?

In this fictional workbook, two formulas display exactly the same characters. One deliberately returns the text `#REF!`. The other evaluates to a broken-reference error. A reader that compares only the displayed string will miss the difference.

[Make a prediction in the browser](https://israeldi.github.io/calcreceipt/identify-the-formula-error/) · [Download the two-formula workbook](calcreceipt-same-text-different-type.xlsx) or [download the 22-second visual](calcreceipt-same-text-different-type.mp4).

## Check the saved values with Python

Run the snippet beside the downloaded workbook with `openpyxl` installed. This reads the saved results and cell types.

```python
from openpyxl import load_workbook

workbook = load_workbook(
    "calcreceipt-same-text-different-type.xlsx",
    read_only=True,
    data_only=True,
)
try:
    sheet = workbook["Cache types"]
    for address in ("B5", "B6"):
        cell = sheet[address]
        print(cell.coordinate, repr(cell.value), cell.data_type)
finally:
    workbook.close()
```

```text
B5 '#REF!' s
B6 '#REF!' e
```

In this example, `s` identifies the stored text and `e` identifies the calculation error. In the original XLSX package, the corresponding worksheet cells store the same `<v>` text with distinct cell types, `str` and `e`. `data_only=True` opens the stored results. Use `data_only=False` to read the formulas `="#REF!"` and `=#REF!`. [Microsoft’s guide to formulas and saved results](https://learn.microsoft.com/office/open-xml/spreadsheet/working-with-formulas)

If you’re reviewing more than one state, the [free recorded CalcReceipt demo](https://calcreceipt-demo.idiego612.chatgpt.site/) covers missing caches, empty text, stale numbers, and errors. The [CalcReceipt skill on Agensi](https://www.agensi.io/skills/calcreceipt-xlsx-formula-cache-verification) provides agent instructions. Hosted API calls use a separate RapidAPI subscription.
