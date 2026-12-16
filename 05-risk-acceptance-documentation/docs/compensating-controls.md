# Compensating controls: an honest evaluation

[← Project README](../README.md)

| Control in place | What it does | What it does **not** do | Effectiveness |
|---|---|---|---|
| Network segmentation (system is in the PCI CDE) | Keeps outsiders on the corporate network from reaching the database directly | Doesn't stop any of the 15 people, or anyone with CDE access, from using the password | **Partial** |
| Application logs | Record actions taken through the app's screens | Don't record direct database queries, which is how the shared account would be misused | **Weak** |
| Employee offboarding | Disables the leaver's personal accounts | Doesn't change a shared password they know | **Not effective** for this risk |
| Config file permissions | Unknown; not evidenced | May be readable by any admin on the server | **Unknown**, treated as not effective |
| Background checks on staff | Reduces chance of hiring someone with intent to misuse | Doesn't stop phishing or mistakes | **Minor** |

## Conclusion
Only network segmentation meaningfully reduces the risk, and only from outsiders. **There is no control that would detect misuse of the account.** It would be misleading to describe the risk as "mitigated by existing controls".

## PCI DSS note
These are **not** valid compensating controls under PCI DSS. A compensating control must meet the intent of the original requirement and go above and beyond other requirements. The gap breaks several PCI DSS v4.0.1 requirements:

| Requirement | What it says | Status |
|---|---|---|
| 8.2.2 | Shared or generic accounts only by exception, with individual accountability | ❌ No individual accountability |
| 8.6.2 | Passwords for system and application accounts not hard-coded in scripts or config files | ❌ Stored in config file |
| 8.6.3 | System and application account passwords protected and changed periodically, based on a targeted risk analysis | ❌ Unchanged for 18 months |
| 10.2.1 | Audit logs capture individual user access to cardholder data | ❌ No database query logging |

A risk acceptance records the business decision. It does **not** change how the QSA will report these requirements.
