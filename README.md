# Where is my money?

### A live status tracker for stuck UPI payments

A product management case study using public NPCI data on the 50 largest UPI payer banks.

👉 **Start here: [case study](docs/00_case_study.md)** (3-minute read)

📱 **Try it: [clickable prototype](https://diyashrimal.github.io/upi-payment-status-tracker/)**. It uses example data and makes no real payment.

![Debit reversals by month](outputs/02_reversals_by_month.png)

## Summary
- **Problem:** when a UPI payment gets stuck, users can't tell whether their money has gone.
- **Scale:** 1.13 billion debit reversals in the 12 months to November 2026, about 1 for every 265 payments.
- **Proposal:** replace the loading screen with a status card that shows what is confirmed, a refund date and a warning before paying twice.
- **Status:** a proposal with a clickable demo. The real feature has not been built or tested with users.

## Documents

| Document | What it covers |
|---|---|
| [Case study](docs/00_case_study.md) | The whole story on one page |
| [Feature decision](docs/01_feature_decision.md) | Four options compared, and why one was chosen |
| [Prototype](https://diyashrimal.github.io/upi-payment-status-tracker/) | Five situations, from a delayed success to a late refund |![Uploading image.png…]()

| [App comparison](docs/03_app_comparison.md) | What Google Pay, PhonePe and Paytm already say about stuck payments |
| [PRD](docs/02_prd_status_tracker.md) | Screens, states, rules, metrics, release plan and risks |

## Data
- **Source:** National Payments Corporation of India (NPCI), UPI Ecosystem Statistics, "Top 50 Member Performance", payer (remitter) banks. All credit for the data goes to NPCI.
- **Months used:** November 2025 to November 2026, plus November 2022, 2023 and 2024 for the long-term view.
- **Raw files are not included.** Only summary tables and charts made from them are shared.
- November 2022 and 2023 could not be downloaded, so their totals were worked out from the tables on NPCI's page.

**Terms**
- **Business decline:** a payment refused for reasons such as a wrong PIN, low balance or a limit.
- **Technical decline:** a payment that failed because a system or network was unavailable.
- **Debit reversal:** an instruction to return money to the payer when a payment fails. It is not proof that a customer lost money.

## Run it again
1. Download the monthly files from NPCI's UPI Ecosystem Statistics page (Top 50 Member Performance, Remitter) into `data/raw/`.
2. Run:

```bash
pip install -r requirements.txt
python build_table.py
python charts.py
```

## Limitations
- The data is monthly totals by bank, with no individual payments.
- NPCI does not publish how many payments get stuck, or for how long.
- User insight comes from informal conversations, not formal research.
