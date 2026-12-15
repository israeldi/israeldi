# The feed says backorder. What happens to four copies in stock?

A fictional bookseller previews an ONIX update for *Field Notes for Winter*. The feed offers a revised title and marks the book as on back order. The shop tracks four copies. Which setting lets the feed revise the title while keeping those four copies in stock?

[Try the stock preview challenge in your browser](https://israeldi.github.io/shelfrelay-stock-preview-challenge/), or [download the practice page](shelfrelay-stock-preview-challenge.html) to use offline. Choose one of the three stock settings, then reveal the outcome. The page uses the existing offline 0.1.3 proof and can run without a store, plugin installation, or API key.

**Answer.** Keep **Stock status** merchant-owned for this quantity-tracked product. The title can update, while the four-copy count and in-stock status stay intact. In the worked case where the feed owns stock status and quantity tracking stays on, the connector blocks the product update. With tracking off, the feed can set the status to On back order, and the product has no tracked count.

[Read the existing stock ownership guide](https://israeldi.github.io/shelfrelay-woocommerce-stock/) · [Watch the one-book preview](https://israeldi.github.io/products/shelfrelay-onix-demo/) · [WooCommerce inventory settings](https://woocommerce.com/document/managing-products/product-editor-settings/#inventory-section)
