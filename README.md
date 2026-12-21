# Zippto Night Owl: CFO Memo

Live dashboard: https://chaitanya25-akula.github.io/zippto-night-owl/dashboard.html

## Verdict
The CFO is right on current economics. Night Owl loses money, and blanket free delivery makes it worse. The growth team is right only that free delivery lifts order frequency among people already using the night service.

## What I cleaned
- Removed duplicate order_ids across app and legacy POS
- Removed test orders, and excluded cancelled and refunded orders from delivered margin
- Converted legacy POS timestamps from UTC to IST; app timestamps were already IST. Without this, the night window is wrong
- Night defined as 12 AM to 4 AM IST. Night orders start 28 Sep 2026, matching experiment assignment

## Margin definition
Margin = 22% of (GMV - discount) + delivery fee - Rs 7 packaging - rider cost by hour - allocated night store cost (Rs 2,300 per store-night spread over that store's night orders)

## Findings
- 29,343 delivered night orders, average GMV Rs 475 vs Rs 576 in the day
- Night margin: -Rs 21.5 per order. Day margin: +Rs 97.3 per order
- Free delivery group: -Rs 32.9 per night order. Control (Rs 25 fee): -Rs 8.3
- Night orders per assigned user: 0.75 free delivery vs 0.65 control
- Active night users: 21.5% vs 21.2%. Almost no new habit formation
- Night margin per assigned user: -Rs 24.6 vs -Rs 5.4
- City margin per night order: Bengaluru -Rs 1.8, Mumbai -Rs 9.4, Gurugram -Rs 50.7, Hyderabad -Rs 52.1
- The fixed Rs 2,300 store-night cost is the killer where order density per store is low

## Recommendation
1. Stop blanket free delivery now; keep the Rs 25 night fee
2. Keep Night Owl only in dense Bengaluru and Mumbai catchments, close to break-even
3. Pause or shrink Gurugram and Hyderabad night stores until density rises
4. Re-test free delivery only as a targeted offer for new night users, with margin per assigned user as the guardrail metric
