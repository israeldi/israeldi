# Five lines, three CSV records

How many items does this inspection file contain?

```csv
item,note
coil,packed
gauge,"calibrated,
needs new case"
probe,ready
```

The file has **five physical lines and three data records**. The first line names the columns. The gauge note contains a comma and a line break inside its quotes, so the parser reads both as part of one note. The gauge record ends on line four.

[Try the free CSV worksheet](https://israeldi.github.io/practice/python-count-csv-records/) · [Watch the 18-second example](five-lines-three-records.mp4) · [Plain-text captions](five-lines-three-records.srt)

[Run the notebook in JupyterLite](https://jupyter.org/try-jupyter/lab/index.html?fromURL=https%3A%2F%2Fraw.githubusercontent.com%2Fisraeldi%2Fisraeldi%2Fa52f3b35cf5bc6d13c0fa632fa38ca04ab41f592%2Fpython-count-csv-records%2Fcsv-records-and-line-breaks.ipynb) or [read the worked notebook](https://nbviewer.org/github/israeldi/israeldi/blob/a52f3b35cf5bc6d13c0fa632fa38ca04ab41f592/python-count-csv-records/csv-records-and-line-breaks.ipynb). To run it, select Python (Pyodide) when prompted and choose Run All Cells from the Run menu.

## Try it

Keep [`inspection.csv`](inspection.csv) and [`count_records.py`](count_records.py) in the same folder and run `python3 count_records.py`. The exercise uses Python’s standard library.

```text
5 physical lines, 3 data records
coil ends on line 2
gauge ends on line 4
probe ends on line 5
```

`csv.DictReader` gives you one dictionary per data record. Use `sum(1 for _ in reader)` if you only need a count. `reader.line_num` is useful for locating a record in the file because it reports how far the parser has read. Open the file with `newline=""` so the CSV module handles line endings itself.

## Check your prediction

Add an empty line between the coil and gauge rows and run it again. The file now has six physical lines and still has three data records. The gauge record ends on line five. Then replace the line break inside the gauge note with a space. The gauge record now fits on a single physical line.

[Python’s CSV documentation](https://docs.python.org/3/library/csv.html#csv.csvreader.line_num) · [More free Python data exercises](https://israeldi.github.io/practice/python-data-science-exercises/)
