# Commerce

Answers: What belongs in a product list item?; what should a product page and its images show?; what should customers see and edit in the cart?; what order should checkout steps follow?; what should we show after a payment redirect or delay?; how should subscription cancellation work?; which persuasion tactics should we refuse?; is this a dark pattern?

## Product list items

Rules:

- Each item shows price, title, thumbnail, average rating with the number of ratings, and the variants that decide a shortlist, such as colours or desk sizes. Price is visible without hover or another step. (EC-08)
- Add the attributes customers use to rule products in or out in that category, such as the dimensions of a freestanding appliance, in the same form on every item. (EC-08)

Check: give a customer a budget and a fit constraint. They can shortlist without opening each product page.

Related: [Product search](navigation-and-search.md#product-search), [Filters and facets](navigation-and-search.md#filters-and-facets), and for list length, [Items loaded by default](collections.md#items-loaded-by-default).

## Product pages

Rules:

- Show sizes as buttons, with stock status visible, not hidden in a drop-down. (EC-09)
- When the selected variant changes the price or the look, update both. (synthesis)
- Show the lowest shipping cost, or an estimate with its conditions, near the buy button. Show or link the return policy from the main product content. (EC-09)
- Give the specifications that establish fit or compatibility. Include an in-scale image, the product beside a person or an object of known size, and enough resolution to inspect details that affect the purchase. (EC-09, EC-10)
- On desktop, show additional images as selectable thumbnails. On mobile, users swipe through the gallery whatever the indicator; thumbnails help those looking for one specific view. (EC-06)

Check: on narrow and wide screens, select an unavailable variant, then a different available variant. Find a detail image, identify the expected shipping cost and check whether the item can be returned.

Gallery controls: [Carousel](layout-and-disclosure.md#carousel).

## Cart

Rules:

- Each cart line shows the selected variant and quantity, with a link back to the product page. (EC-10)
- Change quantity with plus and minus buttons together with a text field; a typed value replaces the old one instead of appending to it. (EC-01, EC-10)
- The cart total includes discounts and known shipping, taxes and mandatory fees. If a charge depends on the destination, label the total an estimate and name that charge. (EC-10, EC-11)
- Keep cart items across visits without requiring an account. Cross-sells and promotions never push the items, total or checkout action out of view. (EC-10)

Check: change a quantity, remove an item and resume shopping. Return to verify the remaining items and the recalculated total. Try a cart whose shipping cost depends on destination.

## Checkout

Rules:

- Order the steps: account choice, shipping address and contact, delivery method, payment, review, place order. Skip physical delivery for digital-only orders. (EC-11, synthesis)
- Offer every fulfilment option, delivery and pickup, in one selector, each with its cost and a delivery or collection date or range rather than a speed. Show the order cutoff for a date as a countdown. (EC-01)
- Settle delivery choices that change the total before payment details. A change to the total appears at once, next to the input that caused it. (EC-11)
- Show fees, interest and payment schedules with the payment method they apply to. A price per instalment comes with the number of payments and the total cost. (EC-11, EC-12)
- Start a payment handoff, where the customer moves to a provider such as PayPal to authenticate or pay, only after they choose that method. Label the button for it ("Continue to PayPal") and say they will return to the site. If the provider can commit the purchase, put the order review before the handoff. (EC-11, synthesis)
- Review introduces no new costs and lets the customer edit each detail in place. The final button names the commitment, such as "Place order" or "Pay and place order", and is the most prominent element. (EC-11)
- For a subscription, show every material term (renewal price, billing interval, when charges start, how to cancel) before collecting billing details, and get an explicit opt-in to recurring charges before charging. (EC-12)

Check: walk a shipped order, a digital order and a provider handoff where offered. Change the destination or payment method and check when the total updates, what the customer sees before committing and which action commits the order. For a subscription, verify that renewal terms appear before billing fields and that recurring charges require an explicit opt-in.

Related: [Guest checkout](accounts.md#guest-checkout), [Multi-step forms and check answers](forms-and-errors.md#multi-step-forms-and-check-answers), [Addresses](forms-and-errors.md#addresses), [Payment card fields](forms-and-errors.md#payment-card-fields).

## Payment states

Use when: the customer returns from a payment handoff (a provider page or sheet where they authenticate or pay), or reopens an order whose payment is not settled. (EC-11)

Rules:

- Read the current status of the existing payment attempt from the payment system; never infer it from the return URL. Fulfil from server-side payment events, because the customer can leave before the client sees the result. In Stripe, the PaymentIntent holds this status. (EC-05)
- Keep payment status apart from order status. Show the order reference once the order exists, "paid" only once verified, and dispatch or access only once fulfilment happens. (EC-05, synthesis)

| Payment system status | What the customer sees |
|---|---|
| Customer action required | The action still needed and a way to resume the same attempt. (EC-05, synthesis) |
| Processing, or current status unavailable | Say whether payment is processing or its outcome is still unverified. Give the customer a way to return to the same order and check again. Hold any new payment attempt until the existing one has been reconciled. (EC-05, synthesis) |
| Authorised, awaiting capture | Where authorisation and collection are separate, say that the amount was authorised and collection is pending. (EC-05, synthesis) |
| Failed or cancelled | Show the outcome. Offer a retry or another payment method once the payment system rules out a charge from the prior attempt. In Stripe, retry on the same PaymentIntent. (EC-05, synthesis) |

Check: simulate interrupted authentication, a delayed success after the customer closes the page, and a failed payment. Reopen the same order and verify its status and whether a new charge can be made.

Message content and placement: [Service errors](forms-and-errors.md#service-errors).

## Subscription cancellation

Rules:

- Put cancellation where customers manage the subscription. They can cancel through the same channel they subscribed in, with no more effort than subscribing took. If another provider bills, such as an app store, link straight to its subscription management. (EC-12, H04, synthesis)
- Surveys and retention offers never block or delay the path. Where a keep option appears, the action to continue cancelling is at least as prominent. (EC-12, synthesis)
- Before the final action, say when access and billing end and what happens to remaining charges or refunds. Afterwards, show the effective date and that renewal is off. (synthesis)

Check: start where a subscriber checks their next bill. Cancel without accepting an offer or giving a reason, reopen the subscription and check the access end date and renewal status.

## Honest persuasion

A deceptive pattern tricks customers into choices they would not otherwise make: misrepresenting the offer, hiding the cost or obstructing the choice. (H04, EC-12)

Rules:

- Refuse invented reviews, testimonials and activity claims ("20 people have this in their cart"). Show when an endorser was paid, given the product or connected to the seller. (EC-12)
- Ask all customers for reviews, not only likely positive ones, and never tie an incentive to a positive review. Moderate positive and negative reviews by the same rules, publish all genuine ones and do not feature the positive ones more prominently. (EC-13)
- Mark paid placement wherever it affects a ranking or recommendation. (EC-12)
- Tie a low-stock claim to real stock for that item or variant, and a countdown to a real offer end or delivery cutoff. Refuse timers that reset or vanish while the terms stay the same, and "sale" prices measured against a price never charged. (EC-12, EC-01)
- Paid extras need a deliberate choice: no pre-checked add-ons, items added to the cart, fees revealed late, or wording that shames the customer for declining. (EC-12, H04)

Check: trace a rating, trust badge, stock claim and countdown to their evidence. Refresh after the deadline and verify the offer or delivery estimate changes as promised. Compare who receives review invitations and where favourable and critical reviews appear. Follow the purchase path while declining every extra and compare the total with the chosen items.

Consent to cookies and data use: [Cookie consent](permissions-and-privacy.md#cookie-consent), [Optional data-use consent](permissions-and-privacy.md#optional-data-use-consent).
