# Python for Data Science: partner guide

This guide explains the creator-approved affiliate program for [Python for Data Science](https://diego612.gumroad.com/l/bmkmqv). The program covers this workbook only. Applications are reviewed manually; applying does not automatically make you an approved affiliate.

## 1. Try the free exercise

Start with the [complete free notebook](https://github.com/israeldi/israeldi/blob/main/python-data-science-workbook-preview.ipynb), or [run that exercise in your browser](https://jupyter.org/try-jupyter/lab/index.html?fromURL=https://raw.githubusercontent.com/israeldi/israeldi/main/python-data-science-workbook-preview.ipynb). It includes a worked solution and checks, so you can assess the teaching approach before recommending the product.

The paid workbook is **US$39** for one ZIP containing **40 exercises, 10 practice notebooks and 10 solution notebooks**, fictional datasets, a five-page PDF guide, pinned dependencies and a validation receipt. It requires local Python/Jupyter setup. The recorded tested environment is **Linux x86-64 with Python 3.12**; TensorFlow is used in module 10 only. The browser exercise demonstrates the free sample, not browser compatibility for the paid workbook.

AI assistance was used in developing the workbook and preparing this guide.

### Embed or link the free challenge

[Open the free activity and publisher tools](https://israeldi.github.io/practice/share-python-sets/) for a live preview, copyable webpage embed, and plain-link or newsletter copy. Learners can check predictions without signing up, then open the complete Python lesson and notebook.

[See the illustrated Python sets example](assets/python-sets-count-unique-buyers.png) for a quick preview of how duplicate payment rows become one recorded buyer.

An optional public source label distinguishes direct workbook campaign links. It is **not an affiliate link** and does not create commission eligibility. Follow the application and issued-link instructions below for the existing affiliate program.

### Facilitate a 20–25 minute practice session

Use the [free Python lesson](https://israeldi.github.io/practice/python-data-science-exercises/) and the notebook above for a short group session.

**Prerequisites:** Learners can read basic Python variables, loops and dictionaries. Introduce sets as collections of unique IDs and `&` as set intersection. The free notebook needs only a browser; select **Python (Pyodide)** if prompted.

| Time | Facilitation |
|---|---|
| 0–3 minutes | Open the notebook and run the data cell. Explain that the 11 fictional rows record visits, paid events and a declined payment. Keep the worked solution for the review. |
| 3–7 minutes | Ask learners to list each channel’s unique visitor IDs and paid IDs, then predict the overlap counts. |
| 7–14 minutes | Have learners write their approach in a new code cell before the worked solution. Count the intersection of visit and paid IDs, divide by unique visitors, and use `None` for an empty visitor set. |
| 14–20 minutes | Compare with the worked solution and run its checks. Discuss the edge cases and prediction question below. |
| Optional 20–25 minutes | Ask learners to explain what the result measures and what additional event timing would be needed to investigate visit-before-payment order. |

**Expected results** — the numerator counts IDs present in both the channel’s visit and paid sets.

| Channel | Overlap / unique visitors | Displayed result |
|---|---|---|
| search | 1/3 | 33.3% |
| email | 1/2 | 50.0% (50%) |
| partner | 0/0 | unmeasured (`None`) |

**Discussion:** Repeated visits and paid events for `search,a` count once per set. The paid ID `email,f` has no recorded email visit, so it is excluded from the overlap numerator. Partner has no recorded visitors; its fraction is undefined and displayed as unmeasured. These results describe recorded-ID overlap within the supplied log; they do not establish visit-before-payment order or campaign attribution.

**Prediction question:** If every row in the event log is duplicated, which channel’s result changes, and why? Have learners predict before running the existing `events + events` check. All results stay the same because the sets retain unique IDs.

## 2. Apply with your audience and plan

Use the [public affiliate application](https://diego612.gumroad.com/affiliates). In the **Promotion** field, include:

- A link to your public teaching channel, study group, newsletter or other relevant publication.
- Who your audience is and why this workbook fits their experience and learning needs.
- How you would introduce the material, such as a lesson, exercise review or clearly disclosed recommendation.

Sign in with your own verified Gumroad account when prompted. Affiliates need their own Gumroad account and completed payout settings to receive payments. Review the sample first, and describe only material you have actually assessed.

## 3. After approval, use your issued referral link

Gumroad sends approved affiliates their personal link and lists it in their affiliated-products dashboard. Use the actual link Gumroad issues, usually containing **`/a/`**.

The public application URL and ordinary product URL above are **not commission-tracking links**. Adding a homemade tracking label does not create an affiliate relationship. Replace the placeholder below with your issued link before sharing.

## Commission and attribution

Approved partners receive **40% commission on eligible sales credited to their link**, less their proportional share of Gumroad and payment-processing fees. This uses Gumroad's **Your Affiliates** program, with its normal **30-day referral window**. Gumroad generally credits the most recently clicked affiliate link; tracking conditions apply. Refunds reverse the associated commission, and payout timing depends on Gumroad's payout rules and account eligibility.

See the official [affiliate rules](https://gumroad.com/help/article/333-affiliates-on-gumroad), [fees](https://gumroad.com/help/article/66-gumroads-fees) and [payout documentation](https://gumroad.com/help/article/13-getting-paid). This guide explains the existing program; it does not replace those rules or promise earnings.

## A paragraph you can adapt

Use this only after approval. Keep the commission disclosure visible and do not imply you created the workbook or tested material you have not reviewed.

> **Affiliate disclosure:** I may earn a commission if you buy through my link. Python for Data Science is a $39 download with 40 exercises across 10 practice notebooks and 10 solution notebooks. A complete free exercise is available to review before buying. The paid workbook requires local Python/Jupyter setup; Linux x86-64 with Python 3.12 is the recorded tested environment. AI assistance was used in its development. Read the preview and product details to decide whether it fits your learning: [YOUR ISSUED AFFILIATE LINK]
