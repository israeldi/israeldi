# Pick only what still needs to ship

An order sold four gift kits. Three already shipped. The warehouse export still says **Ordered 4**, and the **Remaining 1** field records what needs packing today.

[Work the partial-shipment exercise in your browser](https://israeldi.github.io/kitgather/partial-shipment/) · [Download the fictional orders](KitGather-Partial-Shipment-Orders.csv) · [Download the kit recipes](KitGather-Partial-Shipment-Recipes.csv)

## Work the batch

| Order | Export | What to gather now |
| --- | --- | --- |
| `WEB:812` | Four refill kits ordered, one remaining. Two loose note cards remaining. | One pouch and two refills for the kit, plus two loose note cards. |
| `POP:812` | Two prepacked refill boxes remaining. | Two closed boxes. This is a separate order from `WEB:812`. |
| `WEB:813` | Two loose refills remaining. The remaining quantity for its prepacked boxes is blank. | Hold the whole order for clarification. It contributes zero to the gather sheet. |

The ready batch has **7 shelf units**. That is one pouch, two refills, two note cards, and two closed boxes. Expanding all four kits from the `Ordered` column would gather three extra pouches and six extra refills.

## Correct the blank and check the next sheet

Ask the order owner for the remaining count on `WEB:813`’s prepacked line. In this exercise, the owner confirms **1**. Enter 1 in the final cell of the orders CSV and rerun the same calculation from the corrected snapshot.

| Shelf SKU | With `WEB:813` held | After confirming one box |
| --- | ---: | ---: |
| `POUCH` | 1 | 1 |
| `REFILL` | 2 | 4 |
| `NOTE-CARD` | 2 | 2 |
| `READY-REFILL` | 2 | 3 |
| **Physical units** | **7** | **10** |

Before handing the batch to a packer, confirm the remaining-quantity column, the order key, and the kit handling on the source export. Check that the packing card still groups components under their sold kit line. Confirm shelf availability through your inventory system.

This is a free worksheet with fictional data. The [KitGather guide](https://israeldi.github.io/kitgather/) explains the gather sheet, packing cards, and source trace. [See the KitGather agent skill on Agensi](https://www.agensi.io/skills/kitgather-kit-assembly-packing-handoff).
