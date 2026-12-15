# Same invoice reference, $3.25 difference

The invoice and payment lists both include `INV-204`. One records USD 100.00 and the other records USD 96.75. Open the original rows behind the difference before deciding what the records mean.

[Download the 24-second vertical walkthrough](reconcile-325-amount-difference.mp4).

## Run it in Reconcile

Open the [free Reconcile browser review](https://reconcile-spreadsheet-review.idiego612.chatgpt.site/review/). Under **Invoice records**, choose **Paste data**, paste the invoice CSV including the header, and select **Read this table**. Repeat under **Payment records** with the payment CSV.

| Invoice CSV | Payment CSV |
| --- | --- |
| [Download invoice records](reconcile-short-payment-invoices.csv) | [Download payment records](reconcile-short-payment-payments.csv) |

### Invoice records

```csv
reference,amount,currency
INV-204,100.00,USD
INV-205,85.00,USD
```

### Payment records

```csv
reference,amount,currency
INV-204,96.75,USD
INV-205,85.00,USD
```

The results show one matched reference and one exception. For `INV-204`, Reconcile shows **−$3.25**, calculated as payment minus invoice. Use **Review evidence for INV-204** to see the original USD 100.00 and USD 96.75 rows together. This establishes the difference between the two records. The example leaves the cause open.

Try replacing `96.75` with `100.00` while keeping the reference and currency the same. Predict how the result will change, then run the check again.

If each file totals the same amount but a reference differs, try the [equal-total reference exercise](https://gist.github.com/israeldi/a8441c10ac200ed29121a7fc43e75310). This separate example uses two fictional USD 50 rows under different IDs.
