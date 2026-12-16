# The risk in plain language

[← Project README](../README.md)

## The technical finding
PaymentReconciler v3.2 connects to its Oracle database with one shared admin account. The password hasn't changed in 18 months, 15 people know it, it's stored in a configuration file, and the database doesn't record who ran which query.

## What that means for the business

**One key, 15 copies, no record of who used it.**  
Think of it as a master key to the room where FinanceFlow keeps a record of $2 billion in payments and customers' card details. Fifteen people have a copy, nobody has changed the lock in 18 months, a spare is taped inside a drawer (the config file), and there's no camera.

## What could happen

| What | How it could happen | Business effect |
|---|---|---|
| **Card data stolen** | A phished employee, a former employee who still knows the password, or an attacker who finds the config file copies the card data | PCI fines, forensic investigation, card reissue costs, customers leave |
| **Payment records changed** | Someone edits reconciliation records to hide a fraudulent transfer | Direct financial loss; wrong figures in the financial statements |
| **Failed audits** | Assessors find the shared account and hard-coded password | PCI DSS and SOC 2 findings that customers will see |

## Why we might never know
The database doesn't log queries, and everyone uses the same account. If data is copied or changed, we couldn't say **who** did it, **when** or **what** they touched. We also couldn't prove to regulators or the card brands that nothing was taken.
