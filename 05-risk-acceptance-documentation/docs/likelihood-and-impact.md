# Likelihood and impact assessment

[← Project README](../README.md)

## Likelihood

**Rating: Moderate-High. My estimate: a 20–35% chance of misuse or compromise in the next 12 months.**

This is an analyst estimate, not a statistic. It is built from the factors below so anyone can challenge it.

| Factor | Evidence | Effect on likelihood |
|---|---|---|
| Number of people who know the password | 15 people | ⬆ Each one can be phished, can make a mistake, or can misuse it |
| Time since last change | 18 months | ⬆ Anyone who left in that time may still know it |
| Where the password is stored | A plain config file on the server | ⬆ Also likely in backups and possibly source control |
| Value of the target | $2B a year of payment records and card data | ⬆ Attractive to criminals and to insiders |
| Detection | No database query logging | ⬆ Misuse can continue unnoticed |
| Network position | Inside the PCI CDE, segmented from corporate | ⬇ An outsider must first get into the CDE |
| History | No known incidents | ⬇ But with no logging, we would not know |

**What would raise the estimate:** finding the password in source control, or confirming that some of the 15 have already left.  
**What would lower it:** rotating the password and cutting the list of people who know it (Option D, in 2 weeks).

## Impact

**Most likely: $10–15M. Range: $5–20M.** Built bottom-up for the main scenario, a breach of card data from the database.

| Cost driver | Estimate | Assumption |
|---|---|---|
| Forensic investigation (PCI Forensic Investigator) and incident response | $0.2–0.5M | Required by card brands after a suspected breach |
| Card brand fines and fraud and reissue assessments | $1.5–3.0M | About 500,000 cards in the database × $3–6 per card |
| Customer notification, legal and regulatory costs | $1.0–2.0M | Notification to card issuers, legal counsel, regulators |
| Lost customers | $5.0–7.5M | 10–15% of $50M ARR lost within a year of a public breach |
| Higher compliance costs | $0.5–1.0M | Likely move to PCI Level 1 with an on-site assessment; higher processing fees |
| Remediation done in a hurry | $1.0–1.5M | The replacement project, rushed and done under pressure |
| **Total** | **$9.2–15.5M** | Rounded to **$10–15M** |

**A second scenario: records changed to hide fraud.** One business day of transactions is about $8M ($2B ÷ 250 days). An undetected change to reconciliation records could lose up to that amount before it's noticed, plus restatement costs.

## Expected annual loss (to compare against fix costs)

| | Likelihood | Impact | Expected loss per year |
|---|---|---|---|
| **Today** | 20–35% | $12M (midpoint) | **$2.4–4.2M** |
| After Option D (2 weeks) | 12–20% | $12M | $1.4–2.4M |
| After Option E (90 days) | 5–10% | $10M (faster detection limits damage) | $0.5–1.0M |
| After Option A (replacement) | under 5% | $10M | under $0.5M |

> These ranges are for decision-making, not accounting. The point is the size of the gap: a $170K fix against a multimillion-dollar expected loss.
