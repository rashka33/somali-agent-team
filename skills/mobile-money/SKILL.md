# Skill: Mobile Money (MOCK) — EVC Plus / Zaad / Sahal integration practice

> ⚠️ **EVERYTHING IN THIS SKILL IS A MOCK.** Fake payloads, fake numbers, fake server. It exists so you can learn and prototype the *shape* of a mobile-money integration safely. **It moves no real money and connects to no real service.**

**What it does:** teaches the Builder (and the owner) how a mobile-money payment flow is structured — request, confirmation, webhook callback, receipt — using Somalia's three big systems as the model: **EVC Plus** (Hormuud), **Zaad** (Telesom) and **Sahal** (Golis).

**When an agent uses it:** prototyping a shop checkout, learning how payment callbacks work, designing an order flow *before* anyone talks to a real provider.

## The honest truth first — read this before building anything

- **There is no public self-serve API this skill can give you.** Real EVC Plus / Zaad / Sahal merchant integrations are arranged **with the providers themselves** (Hormuud, Telesom, Golis) or through aggregators they approve. Anyone selling you a "secret EVC API" is selling you a problem.
- **Do not** scrape, reverse-engineer, or automate a personal wallet/USSD flow for business payments. Accounts get frozen for exactly this.
- The official doors: your provider's **business/merchant desk** (in person or via their official site) — ask for *merchant API / e-commerce integration* documentation, a **sandbox**, and their **commission and settlement terms**, in writing.

## The flow you are mocking

1. Customer checks out → your system creates an order with a unique `order_id`.
2. Your system sends a **payment request** (mock below) naming amount, currency, customer phone, `order_id`.
3. Customer approves on their phone (PIN) — in the mock, you press a key to simulate this.
4. Provider sends a **webhook callback** to your server: paid / failed, with a transaction id.
5. Your server verifies the callback, marks the order paid **once**, and issues a receipt.

## MOCK payloads (fake — for learning the shape)

Payment request your system *would* send:

```json
{
  "provider": "evc-plus",
  "type": "payment_request",
  "order_id": "SHOP-2026-0001",
  "amount": 15.00,
  "currency": "USD",
  "customer_phone": "+25261XXXXXXX",
  "description": "Order SHOP-2026-0001",
  "callback_url": "https://example.invalid/mock-callback"
}
```

Webhook callback your server *would* receive:

```json
{
  "provider": "evc-plus",
  "event": "payment.completed",
  "order_id": "SHOP-2026-0001",
  "transaction_id": "MOCK-TXN-123456",
  "amount": 15.00,
  "currency": "USD",
  "customer_phone": "+25261XXXXXXX",
  "status": "SUCCESS",
  "timestamp": "2026-01-01T10:00:00Z"
}
```

Same shapes work for Zaad and Sahal practice — change `provider` and the phone prefix. The lesson is the flow, not the brand.

## The webhook checklist (this is the part that protects real money later)

- [ ] **Idempotency:** the same callback can arrive twice (networks retry). Your handler must process each `transaction_id` **exactly once** — store processed ids and ignore repeats. A repeated request must never charge or fulfill twice.
- [ ] **Verify before trusting:** check the callback really comes from the provider (signature/secret, per the provider's real docs) — anyone can POST JSON to your URL.
- [ ] **Match the amount and currency** against your order, not against the callback's claim. Mismatch = stop, flag, no fulfillment.
- [ ] **Match the order_id** to an open order. Unknown id = log it, fulfill nothing.
- [ ] **Never fulfill on the customer's screenshot.** Fulfill on the verified callback (or the provider's own confirmation channel) only.
- [ ] **Log everything:** request, callback, decision. When money and memory disagree, the log is the receipt.
- [ ] **Timeouts are not failures:** if no callback arrives, the order stays *pending* and you check status — you never guess "probably paid."

## Practice exercise

Build the mock with the Builder: a tiny local page that "sends" the request above, waits, receives the mock callback (you trigger it by hand), and prints a receipt — with the idempotency rule working: trigger the callback twice and watch the second one get ignored. When that makes sense to you, you understand 80% of every payment integration you will ever meet.

## Going real — the only honest checklist

1. Open a **merchant account** with Hormuud / Telesom / Golis (or their approved aggregator).
2. Get their **official API documentation and sandbox credentials** from them, in writing.
3. Build against the **sandbox** first; pass the webhook checklist above with their real signature scheme.
4. Agree **commissions, settlement time and dispute process** before the first real customer.
5. Start with small amounts and your own test purchases. Then, and only then, customers.
