# Choosing the feature

**Problem:** when a UPI payment gets stuck, the user can't tell whether money left their account, or when it will come back.

**Decision:** build a live status tracker that replaces the loading screen, with a pay-again warning inside it.

## Options compared

| Option | Answers "Where is my money?" | When it helps | Size we can measure | Effort (our estimate) |
|---|---|---|---|---|
| **1. Live status tracker** | Yes | From the moment a payment is stuck until it is settled | 94 million debit reversals a month | High |
| 2. Pay-again warning | No, it only prevents a second payment | At the moment of retry | Not published | Low |
| 3. Automatic complaint | Partly | Only after the refund deadline passes | Not published | Medium |
| 4. Bank reliability alert | No, it helps before paying | Before payment | 73 million technical declines a month | High |

Monthly averages, December 2025 to November 2026, 50 largest payer banks (NPCI).

## Why option 1
- It is the only option that answers the user's question directly.
- The RBI already sets refund deadlines, so the app can show a real date.
- It gives options 2 and 3 a natural place to live later.

## Why not the others
- **Pay-again warning:** cheap and useful, but the user still doesn't know where the money is. Included as one part of the tracker.
- **Automatic complaint:** the user has already waited days. A good second release.
- **Bank reliability alert:** technical declines come in spells (44 to 129 million a month), so an alert could be wrong often. It also doesn't help a payment that is already stuck.

## Why there is no RICE score
Two of the four options have no published reach. A score would look precise but rest on guesses, so the options are compared on what is known.

## What would change this decision
If banks can't confirm a debit quickly, the tracker can't say much more than apps do today. In that case, release the pay-again warning first.
