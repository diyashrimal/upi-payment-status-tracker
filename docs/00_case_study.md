# Where is my money? Fixing the stuck UPI payment

**In short:** when a UPI payment gets stuck, the user sees a loading screen and has to guess whether their money is gone. This case study proposes replacing that screen with a live status card that says what is known, what isn't, and when the money should be back.

*This is a proposal based on public data. A [clickable demo](https://diyashrimal.github.io/upi-payment-status-tracker/) shows the idea, but the real feature has not been built or tested with users.*

## The problem
You pay a shop ₹500. The screen keeps loading. The shopkeeper hasn't received anything. Do you pay again, wait or leave?

To find out, you close the screen, open your transaction history and look for the payment. It may still say "Processing". A common message says that *if* money was debited, it will be returned within a given time. The user is left to work out the "if".

## What the data shows
The data is NPCI's monthly statistics for the 50 largest payer banks.

**1. Technology is a shrinking share of declines.** Between November 2022 and November 2026, technical declines fell from 1.0% to 0.3% of payments. Business declines, such as a wrong PIN or low balance, rose from 6.2% to 11.1%.

![Declines by year](../outputs/01_declines_by_year.png)

**2. A rare problem is still a big one at this scale.** A debit reversal is meant to return money when a payment fails. There were 1.13 billion in the 12 months to November 2026. That is about 1 for every 265 payments, or 94 million a month.

![Reversals by month](../outputs/02_reversals_by_month.png)

**3. It depends on your bank.** Among the 10 largest, the rate ranges from 2.2 to 6.9 reversals per 1,000 payments.

![Reversals by bank](../outputs/03_reversals_by_bank.png)

## What apps already do
The public help pages of Google Pay, PhonePe and Paytm already describe automatic status updates, and two of them tell users not to pay again. So those parts aren't new. The gap appears to be that the answer sits in transaction history, refunds are given as a range of days, and the user isn't told whether the debit is confirmed. [Full comparison](03_app_comparison.md)

## The decision
Four features were compared: a live status tracker, a pay-again warning, an automatic complaint and a bank reliability alert.

**The status tracker was chosen** because it is the only one that answers "Where is my money?" directly. The pay-again warning is included as a small part of it. [Full comparison](01_feature_decision.md)

There is no RICE score. Two of the four options have no published reach, so a score would rest on guesses.

## The proposal
After about 15 seconds without an answer, the loading screen becomes a status card on the same page:

| Today | Proposed |
|---|---|
| Endless loading | "Your bank hasn't confirmed this payment yet" |
| Leave the screen and search the history | A Check status button on the same card |
| "If debited, it will be returned" | "₹500 left your account. It should be back by 27 December" |
| Pay again and hope | "Paying now could charge you twice" |

Two rules shaped the design:
- **Refund dates come from the RBI.** Money should be back by the next day for payments to people and within 5 days for payments to shops. After that, ₹100 a day is due to the customer.
- **Apps can't keep asking the bank.** NPCI reportedly allows at most 3 status checks per payment, so the button shows the last result and the time of the next check.

**The main principle:** never say money was debited or returned until the bank confirms it. A wrong answer is worse than "we don't know yet".

[Read the PRD](02_prd_status_tracker.md)

## How success would be measured
- **Main metric:** share of stuck payments where the user sees a confirmed final state within 24 hours
- **Guardrails:** wrong status shown, double payments, status checks per payment, and support contacts

The first step is to measure today's baseline, because it isn't public.

## What this case study can't show
- **How many payments get stuck.** NPCI doesn't publish it. Reversals are the closest measure, and many may finish before the user notices.
- **What users feel at scale.** The user problem comes from informal conversations with a few UPI users, not formal research.
- **What each app shows on screen today.** Only public help pages were compared, not the screens inside the apps.
- **The exact status-check limit.** It comes from news reports, which differ on when the first check is allowed.

## What to do next
1. Check the gaps inside the main UPI apps, not just on their help pages.
2. Measure how long payments stay stuck, by bank.
3. Test the status card with a few banks that confirm quickly.
