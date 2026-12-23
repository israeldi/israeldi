# Shopify purchase order and linked transfer quantities don't match: a read-only check

Shopify's native purchase orders describe the agreement with your supplier; the linked inventory transfer describes the physical movement. When a PO is marked ordered, the transfer is initially populated from the PO, but subsequent changes to one do not automatically update the other. A difference can be intentional; it does not by itself establish a stock error.

[Shopify's current receiving instructions](https://help.shopify.com/en/manual/inventory-and-locations/purchase-orders/creating-inventory-transfers) also specify that a PO supports **one current linked transfer at a time**, which may have multiple shipments. Do not add shipped units on top of planned transfer quantities or count one transfer multiple times because it has several shipments.

## Check the exact cohort

1. Pick the purchase orders you actually want to investigate, and note the as-of time and destination. Record each PO's stable ID, each PO line's ID and inventory item ID, and the current ordered quantity. Use [PO analytics](https://help.shopify.com/en/manual/reports-and-analytics/shopify-reports/report-types/custom-reports/inventory-and-purchasing/purchase-orders) if available in your store.
2. Identify the current linked transfer of each PO from the native records. A matching product name or SKU does not prove the relationship.
3. Record each linked transfer's leaf-level item ID, line ID, destination, planned ordered quantity and current transfer status. The [inventory transfers and shipments report](https://help.shopify.com/en/manual/reports-and-analytics/shopify-reports/report-types/custom-reports/inventory-and-purchasing/inventory-transfers-and-shipments) distinguishes transfers from shipments. Avoid subtotal rows and shipment metrics that exclude unshipped transfer lines.
4. If using [CSV exports](https://help.shopify.com/en/manual/reports-and-analytics/shopify-reports/report-types/custom-reports/export-reports), confirm that the exported rows cover the same selected cohort. A matching calendar filter is insufficient: PO-line creation and shipment creation can be different dates. Keep IDs as text.
5. Compare planned quantities using PO ID + inventory item ID + destination ID. Hold incomplete cohorts, unmapped transfers, ambiguous multiple-current-transfer mappings, inconsistent statuses, cancelled transfers and unknown statuses for review rather than treating them as zero. Verify intentional partial deliveries independently.

## Example (fictional, not a merchant export)

The following deliberately small tables illustrate the three normalized inputs. These are not Shopify's raw CSV column names; map your own fields only after confirming scope.

**Purchase order lines**

| PO ID | PO line ID | Inventory item ID | Destination ID | Ordered |
|---|---|---|---|---:|
| P1 | L1 | I01 | D1 | 10 |
| P1 | L2 | I02 | D1 | 8 |

**Current native linked transfer lines**

| Transfer ID | Transfer line ID | Inventory item ID | Destination ID | Planned | Status |
|---|---|---|---|---:|---|
| T1 | A | I01 | D1 | 10 | in_progress |
| T1 | B | I02 | D1 | 5 | in_progress |

**Explicit link:** P1 → T1.

| PO ID | Item ID | Destination | PO ordered | Transfer planned | PO minus planned | Review outcome |
|---|---|---|---:|---:|---:|---|
| P1 | I01 | D1 | 10 | 10 | 0 | QUANTITY_MATCH |
| P1 | I02 | D1 | 8 | 5 | 3 | DIFFERENCE |

Item I02 has three more ordered units on the PO than planned in the transfer. Find out whether those units were intentionally left out or whether the linked records were edited independently. This says nothing about units actually shipped, received, accepted or physically in stock. Do not use this result to automatically adjust stock.

If you simply need to compare ordered versus received on a transfer, Shopify's [native inventory management guidance](https://help.shopify.com/en/manual/inventory-and-locations/transitioning-from-stocky) may already be sufficient. Use that first.

## Check your input format before ordering

For clarity, here are the exact three **normalized** CSV layouts used for the fictional example above. Copy the header lines into separate local CSV files if you want to check whether your own reports have the necessary fields. Replace identifiers consistently and keep them as text; the sample IDs below are invented, not actual Shopify IDs.

`po_lines.csv`

```csv
po_id,po_line_id,inventory_item_id,destination_id,po_ordered_quantity
P1,L1,I01,D1,10
P1,L2,I02,D1,8
```

`transfer_lines.csv`

```csv
transfer_id,transfer_line_id,inventory_item_id,destination_id,transfer_ordered_quantity,transfer_status
T1,A,I01,D1,10,in_progress
T1,B,I02,D1,5,in_progress
```

`link_map.csv`

```csv
po_id,transfer_id
P1,T1
```

Use whole, nonnegative planned quantities for the comparison. The normalized transfer statuses that enter planned quantity totals are `draft`, `ready_to_ship`, `in_progress`, and `transferred`; other statuses are held for review. These are the review's normalized labels, not a promise that your report uses the same spelling. A status must be consistent across the same transfer, and each PO has at most one current linked transfer. No linked transfer is a review item, not proof of missing stock.

Before paying, check that you can provide the three formats, identify the selected PO cohort, and confirm that all applicable leaf rows and links are included at the same snapshot. If you cannot, the scope is not yet suitable for this fixed-price review. Do not upload your data anywhere merely to check the headers.

## Optional independent quantity review

If the selected cohort is hard to compare, [request the US$125 offline quantity review](https://diego612.gumroad.com/l/shopify-po-transfer-review?utm_source=github&utm_medium=organic&utm_campaign=shopify-po-transfer-review) (one initial slot, 50% upfront and 50% on completion). This is a commissioned report, not a Shopify app or native importer. It covers up to ten POs and 1,000 combined leaf rows, with three sanitized normalized CSVs at most 1 MB each and your explicit completeness confirmation. Consistently replace IDs with fictional identifiers if needed. Do not provide names, addresses, payment details, credentials, restricted information or other sensitive data.

The output is an offline comparison report (CSV and JSON) with review notes, targeted within two business days after usable inputs. No store access, stock writes, receiving guarantee or accounting certification. The method was tested with ten synthetic cases, not actual merchant exports; AI assistance was used in development.

Independent of Shopify. This page is free to read and has no signup or data upload.
