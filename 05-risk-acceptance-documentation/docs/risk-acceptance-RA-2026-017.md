# RISK ACCEPTANCE

[← Project README](../README.md)

| | |
|---|---|
| **Risk ID** | RA-2026-017 |
| **System** | PaymentReconciler v3.2 (Oracle 12c, PCI CDE) |
| **Risk owner** | Chief Financial Officer |
| **Prepared by** | Emmanuel Balogun, GRC Analyst |
| **Date** | 15 December 2026 |
| **Valid until** | 15 June 2027 (6 months), unless a condition is missed |

---

## 1. Executive summary
PaymentReconciler connects to its database with one shared admin password that 15 people know, that hasn't changed in 18 months, and that is stored in a configuration file. The database doesn't record who runs which query. If the password is misused, card data could be stolen or payment records changed, and we would not be able to tell who did it.

I estimate a **20–35% chance** of misuse in the next 12 months and a most likely cost of **$10–15M** if it happens.

**Recommendation: Option E (staged fix).** Quick fixes within 2 weeks, partial remediation within 90 days ($170K), and full replacement budgeted for FY2027. This document asks the CFO to accept the **remaining** risk while that work is done.

## 2. What could happen
- **Card data stolen:** fines, investigation costs, card reissue costs and lost customers.
- **Payment records changed** to hide fraud: direct losses of up to about $8M (one business day of volume) before detection.
- **Audit failures:** the gap breaks PCI DSS requirements 8.2.2, 8.6.2, 8.6.3 and 10.2.1, and will appear in the PCI assessment and possibly the SOC 2 report.

## 3. Risk assessment
| Factor | Today | After Option E (90 days) |
|---|---|---|
| Likelihood (12 months) | Moderate-High (20–35%) | Low-Moderate (5–10%) |
| Impact | $10–15M | $8–12M (faster detection) |
| Detection | None | Database activity alerts |
| Accountability | None (shared account) | Every use tied to a named person |

Detail: [likelihood and impact](likelihood-and-impact.md).

## 4. Options considered
A Full replacement · B Partial remediation · C Accept as is · D Accept with quick fixes · **E Staged fix**. See [options analysis](options-analysis.md).

## 5. Selected option: E (staged fix)

**Within 2 weeks (by 29 December 2026)**
1. Rotate the database password.
2. Reduce knowledge of it to **5 named people**, listed in an appendix to this document.
3. Search source control, backups and shared drives for the old password and remove it.

**Within 90 days (by 15 March 2027)**
4. Move the credential into the password vault with individual checkout and automatic rotation after each use. After this, **no person knows the password.**
5. Remove the password from the config file; the application retrieves it from the vault.
6. Turn on database activity monitoring with alerts for bulk reads and record changes outside the batch window.
7. Restrict database connections to the application server's IP address.

**FY2027**
8. Budget **$0.8–1.2M** for replacement, with requirements work starting in Q1 FY2027.

## 6. Residual risk acknowledgment
After the 90-day steps, these risks **remain**:
- The application still uses one database account. The vault tells us which person checked out the credential, but not which application user caused a change made through the app.
- Database activity monitoring detects misuse; it doesn't prevent it.
- There is no MFA on direct database access until the system is replaced.
- The PCI DSS requirements above remain **not in place** until the 90-day steps are verified, and will be reported to the QSA as such.

**Until the 90-day steps are complete, if a breach occurs we will likely NOT be able to:**
- identify whose credentials were used,
- determine what data was accessed or changed,
- show regulators or the card brands that adequate controls were in place.

## 7. Conditions
This acceptance is **void** if any of these is not met, and the risk must be re-escalated to the CFO and CISO:
1. Steps 1–3 complete by **29 December 2026**.
2. Steps 4–7 complete by **15 March 2027**.
3. Access stays limited to the 5 named people until step 4.
4. Replacement budget included in the FY2027 plan.
5. Any suspected misuse of the account is treated as a security incident.
6. Reviewed by the CFO and CISO at **90 days** and at **6 months**.

See [conditions and review schedule](conditions-and-review.md).

## 8. Signatures

**Risk owner (business)**  
By signing, I confirm that I understand the risk described above and accept it on behalf of FinanceFlow under the stated conditions.

Name: ______________________  Title: Chief Financial Officer  Date: __________  Signature: ______________________

**Security review**  
By signing, I confirm the risk has been described accurately and the assessment is complete.

Name: ______________________  Title: Chief Information Security Officer  Date: __________  Signature: ______________________

**Compliance review**  
By signing, I confirm the PCI DSS and SOC 2 implications have been considered and will be disclosed to assessors.

Name: ______________________  Title: Head of Compliance  Date: __________  Signature: ______________________
