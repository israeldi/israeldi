# Both exports total $145. Which references are missing?

Suppose you compare two small USD exports at month end. The invoice total and payment total both come to $145.00. One row matches the same reference and amount across the files. The two remaining rows are $50 each and carry different references.

| Source | Reference | Amount |
| --- | --- | ---: |
| Invoice | INV-101 | $95.00 |
| Invoice | INV-102 | $50.00 |
| Payment | INV-101 | $95.00 |
| Payment | INV-MISC | $50.00 |

**Try it first.** Write down the reference you would expect to see only in the invoice file. Then ask how you would find the payment with no invoice reference on the other side.

<details open>
<summary>Watch the 31-second visual walkthrough</summary>

![Both exports total $145. The shared invoice and payment row is $95. The two $50 rows have different references and need separate review.](assets/sql/invoice-reference-walkthrough.gif)

</details>

[Watch the walkthrough with its text explanation](https://israeldi.github.io/practice/sql-invoice-reference-video/) · [Download the 31-second walkthrough (MP4)](assets/sql/invoice-reference-walkthrough.mp4).

## Keep every reference in the comparison

The query groups each source on its own, takes the union of keys, and left joins both summaries to that key list. Grouping first prevents repeated IDs from multiplying rows across the join. Integer cents avoid a floating-point money comparison in this example.

Run this as a single statement in SQLite.

```sql
WITH
invoice_rows(reference, cents) AS (
  VALUES ('INV-101', 9500), ('INV-102', 5000)
),
payment_rows(reference, cents) AS (
  VALUES ('INV-101', 9500), ('INV-MISC', 5000)
),
invoice_totals AS (
  SELECT reference, COUNT(*) AS row_count, SUM(cents) AS cents
  FROM invoice_rows
  GROUP BY reference
),
payment_totals AS (
  SELECT reference, COUNT(*) AS row_count, SUM(cents) AS cents
  FROM payment_rows
  GROUP BY reference
),
reference_keys AS (
  SELECT reference FROM invoice_totals
  UNION
  SELECT reference FROM payment_totals
)
SELECT k.reference, i.cents AS invoice_cents, p.cents AS payment_cents,
  CASE
    WHEN i.reference IS NULL THEN 'Only in payments'
    WHEN p.reference IS NULL THEN 'Only in invoices'
    WHEN i.row_count > 1 OR p.row_count > 1 THEN 'Review repeated reference'
    WHEN i.cents <> p.cents THEN 'Review amount difference'
    ELSE 'Agrees on these fields'
  END AS finding
FROM reference_keys AS k
LEFT JOIN invoice_totals AS i ON i.reference = k.reference
LEFT JOIN payment_totals AS p ON p.reference = k.reference
ORDER BY k.reference;
```

| Reference | Invoice cents | Payment cents | Finding |
| --- | ---: | ---: | --- |
| INV-101 | 9500 | 9500 | Agrees on these fields |
| INV-102 | 5000 | — | Only in invoices |
| INV-MISC | — | 5000 | Only in payments |

An inner join would show the $95 pair and drop the two other references. Starting from invoices with a left join would keep the invoice-only row and miss the payment-only row. The union of keys makes both exceptions visible.

## Try two changes

1. In the invoice input, replace the single $95 row for INV-101 with two rows for the same reference of $40 and $55. The total still agrees. The query now asks you to review the repeated reference.
2. Restore the original invoice rows and change the INV-101 payment to $94. The shared reference now shows an amount difference.

The exercise assumes nonblank text references and one known currency. In real imports, check key normalization rules with the source owner, preserve meaningful leading zeros, and compare currencies explicitly before calling two amounts equal.

For a second exercise with downloadable CSV files, try the [two $50 rows and their reference check](https://gist.github.com/israeldi/a8441c10ac200ed29121a7fc43e75310).

AI assisted with drafting. The base case and both variations were checked in SQLite.
