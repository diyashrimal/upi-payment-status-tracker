# PRD: live status tracker for stuck UPI payments

**Status:** proposal. A [clickable demo](https://diyashrimal.github.io/upi-payment-status-tracker/) shows the screens with example data. The real feature has not been built or tested with users. The demo assumes the first status check is allowed after 90 seconds.

## 1. Problem
A stuck UPI payment shows a loading screen or "Processing". To learn more, the user has to close it, open their transaction history and find the payment. Meanwhile they have to decide whether to pay again, wait or leave, without knowing if their money is gone. A common message says that *if* the amount was debited, it will be returned within a given time. That "if" leaves the user to find out.

## 2. Evidence
- **1.13 billion debit reversals** in 12 months, about 94 million a month, or roughly 1 for every 265 payments.
- Reversals more than doubled between November 2022 (39 million) and November 2026 (96 million). The rate per payment fell; growth in UPI drove the rise.
- Rates vary by bank, from 2.2 to 6.9 per 1,000 payments among the 10 largest.
- In informal conversations, a few UPI users described being unsure whether money had been debited.

**Limits:** NPCI does not publish how many payments show "Processing", or for how long. Debit reversals are the closest public measure, not the same thing. A reversal is also not proof that a customer lost money. Many may finish within seconds, before the user notices, so 94 million a month is an upper guide to the need, not a count of worried users.

## 3. User and need
**User:** someone paying a shop or a person, whose payment is neither successful nor failed.

> When my payment is stuck, I want to know if my money left and when I'll have an answer, so I can decide what to do now.

## 4. Goals and non-goals
**Goals**
1. Show the payment status on the payment screen itself, so nobody has to leave it to find out.
2. Tell the user what is known, and what is not known yet.
3. Give a date by which the money should be back.
4. Reduce accidental double payments.

**Not in this release:** fixing bank failures, faster refunds, automatic complaints, or refunds for payments sent to the wrong person.

## 5. What the user sees

### On the payment screen: no endless loading
The loading screen turns into a status card by itself. The user doesn't have to go to transaction history.

| Time after paying | Payment screen shows |
|---|---|
| 0 to 15 seconds | "Paying City Grocers..." |
| After 15 seconds, no answer | Status card, state A: "Your bank hasn't confirmed this payment yet", with the time of the next check |
| First allowed status check | The card updates in place to B, C, D or E, or stays at A |
| Still no answer | "You can leave this screen. We'll notify you when your bank confirms." |

**Check status button:** on the card until all 3 checks are used. If a new check is allowed, it runs one. If not, it shows the last result and when the next check will happen, so tapping it repeatedly doesn't send extra requests.

```
+--------------------------------------+
|  ₹500 to City Grocers                |
|                                      |
|  Waiting for your bank               |
|  We don't know yet if money has      |
|  left your account.                  |
|                                      |
|  Last checked  6:41 pm               |
|  Next check    in 40 seconds         |
|                                      |
|  [ Check status ]   [ Notify me ]    |
|                                      |
|  Please don't pay again yet          |
+--------------------------------------+
```

The same card appears in transaction history, so both places always agree.

### The six states

| State | Message | Action offered |
|---|---|---|
| **A. Not confirmed** | "Your bank hasn't confirmed this payment yet. We don't know if money has left your account." | Notify me |
| **B. Debited, not completed** | "₹500 left your account but didn't reach the shop. It should be back by 27 December." | See timeline |
| **C. Returned** | "₹500 is back in your account." | Pay again |
| **D. Not debited** | "This payment failed. No money left your account." | Pay again |
| **E. Completed** | "₹500 was paid." | Share receipt |
| **F. Past the deadline** | "Your refund is late. You may be owed ₹100 for each day of delay." | Raise a complaint |

**Pay-again warning:** if the user starts a payment of the same amount to the same person or shop during A or B, show: "Your earlier ₹500 payment isn't settled. Paying now could charge you twice." They can still continue.

### Example screen: state B

```
+--------------------------------------+
|  ₹500 to City Grocers                |
|  22 December, 6:40 pm                |
|                                      |
|  Money left your account             |
|  It didn't reach the shop.           |
|                                      |
|  Back by 27 December                 |
|                                      |
|  (x) Debited          22 Dec, 6:40   |
|  (x) Payment failed   22 Dec, 6:42   |
|  ( ) Refund to your bank             |
|                                      |
|  [ Notify me ]    [ Get help ]       |
+--------------------------------------+
```
Shop name, amount and dates are examples.

## 6. Rules
1. **Never say money is debited or returned until the bank confirms it.** A wrong answer is worse than "not confirmed yet".
2. **Refund date** follows the RBI limit, counted in calendar days from the payment:
   - to a person: next day
   - to a shop: within 5 days
3. After that limit, the RBI sets compensation of ₹100 per day, paid without the customer claiming it.
4. Notify the user when the state changes, not on a schedule.
5. If a bank sends no update, stay in state A and say when the app will check again.
6. **Status checks are limited.** NPCI rules reported in 2025 allow at most 3 checks per payment, preferably within 2 hours. The first can start 45 to 60 seconds after payment in some cases, or 90 seconds in others. The app must spread its checks out, and the button must not go past the limit.

## 7. Success metrics
**Main metric:** share of stuck payments where the user sees a confirmed final state (C, D or E) within 24 hours. The baseline is not public, so measure it before setting a target.

**Supporting metric:** share of stuck payments where the user learns the result without leaving the payment screen.

**Guardrails**

| Guardrail | Why it matters |
|---|---|
| Wrong status shown | Breaks trust; pause the rollout if it rises above the agreed limit |
| Double payments | Should fall, not rise |
| Status checks per payment | Must stay within NPCI's limit |
| Support contacts per 1,000 stuck payments | Should fall; a rise means the messages confuse people |

## 8. Release plan
1. **Measure:** record how long payments stay stuck, by bank. Show users nothing new.
2. **Small release:** a few banks that confirm quickly, for a small share of users, compared with users who see today's screen.
3. **Expand** bank by bank, only where status accuracy meets the agreed limit.

## 9. Risks

| Risk | Response |
|---|---|
| Banks confirm slowly or not at all | Start with banks that respond well; keep state A honest |
| Showing the ₹100 rule increases complaints | Show it only after the deadline |
| Apps already offer part of this | Automatic updates and pay-again advice already exist. Focus on what looks missing: the answer on the payment screen, one refund date, and a confirmed debit status |

## 10. Open questions
1. How quickly does each bank confirm a debit or a reversal?
2. What do UPI apps show today at the moment a payment gets stuck? Public help pages are compared in [03_app_comparison.md](03_app_comparison.md), but the in-app screens have not been checked.
   NPCI's UPI Help should also be reviewed, since it may already provide status checks.
3. What exactly does NPCI count as an unsuccessful reversal?
4. Which first-check time applies to this app: 45 to 60 seconds, or 90? Confirm in the NPCI circulars; this PRD relies on news reports.
5. How many reversals finish before the user notices?

## Sources
- NPCI, UPI Ecosystem Statistics, Top 50 Member Performance (payer banks), November 2022 to November 2026
- RBI circular RBI/2019-20/67, 20 September 2019, on turnaround time and compensation for failed transactions
- News reports on NPCI's 2025 status-check and response-time rules (Business Standard, Inc42, Angel One)
- Google Pay India help page, "Fix issues with orders or payments to merchants"
