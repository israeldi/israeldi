# The statement shows $11. Why is it missing from the total?

In Monthstack’s fictional March Etsy example, a USD sale row has a `Net` value of `$11.00` and a malformed `Amount` of `$12.3.4`. The review keeps the original row visible and leaves its numbers out of the subtotal. The example shows how to trace an excluded value before you rely on a monthly total.

<details open>
<summary>Watch the 22-second visual walkthrough</summary>

![A fictional Etsy row shows an $11 Net value. The Amount field is malformed, so the original row stays visible without contributing to the USD subtotal.](monthstack-why-the-11-is-missing.gif)

</details>

[Download the MP4](monthstack-why-the-11-is-missing.mp4).

## Follow the original row

1. Open the [free Monthstack sample workspace](https://monthstack-product-demo.idiego612.chatgpt.site/#workspace). It uses fictional records and opens without an account or a file upload.
2. In **Monthly totals**, scroll to **March 2026 USD**. The **Sale** row shows **No included Net value** and **1 of 1 row excluded**.
3. Choose **File 3 · row 3**. Under **Original source fields**, compare `Amount` (`$12.3.4`) and `Net` (`$11.00`). This is one excluded row with an inspectable source value.
4. Close the source panel. The separate **March 2026 EUR** subtotal shows **EUR 23.50**. Read it in its own currency group.

## Read the coverage before using a total

January’s fictional deposit row shows **Missing** for a different reason. Its source supplies no monetary values, and Monthstack displays it separately from statement activity. March’s USD row has a source number, but contributes no value because it is excluded. The table shows coverage and opens the original fields for both cases.

Use the [free statement-format checker](https://monthstack-product-demo.idiego612.chatgpt.site/statement-check) to screen a supported English monthly statement header or a single file in your browser. The paid organizer and sample outputs are described on the [official Monthstack page](https://israeldi.github.io/monthstack/). Etsy explains where monthly statements appear in its [Payment Account guide](https://help.etsy.com/hc/en-us/articles/115015747228-How-to-Manage-Your-Payment-Account).
