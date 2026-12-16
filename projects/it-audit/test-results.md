# Test results

[← Project README](README.md) · [Live dashboard](https://ebalogungrc.github.io/GRC---PORTFOLIO/projects/it-audit/) · [CSV](../../downloads/03-itgc-testing.csv)

| ID | Area | Control | Frequency | Population | Sample | Exceptions | Result |
|---|---|---|---|---|---|---|---|
| ITGC-01 | Access management | Leaver accounts are disabled within 1 business day of the HR termination date. | Per event | 48 | 25 | 3 | Deficiency |
| ITGC-02 | Access management | Privileged access to production is reviewed and recertified each quarter. | Quarterly | 2 | 2 | 2 | Significant deficiency |
| ITGC-03 | Access management | New access requires a ticket approved by the system owner before provisioning. | Per event | 612 | 25 | 0 | Effective |
| ITGC-04 | Access management | Passwords and MFA settings meet the authentication standard. | Continuous | 1 | 1 | 1 | Deficiency |
| ITGC-05 | Change management | Production changes are approved before deployment. | Many per day | 1124 | 25 | 2 | Deficiency |
| ITGC-06 | Change management | Developers cannot deploy their own code to production without peer review. | Continuous | 14 | 14 | 0 | Effective |
| ITGC-07 | Change management | Changes are tested in staging before production. | Many per day | 1124 | 25 | 0 | Effective |
| ITGC-08 | IT operations | Backup jobs are monitored and failures resolved within 2 business days. | Daily | 184 | 25 | 1 | Deficiency |
| ITGC-09 | IT operations | Restore tests are performed quarterly for Tier 1 systems. | Quarterly | 3 | 2 | 2 | Significant deficiency |
| ITGC-10 | IT operations | Critical patches are applied within 15 days of release. | Monthly | 10 | 2 | 2 | Deficiency |
| ITGC-11 | IT operations | Security events are logged and retained for 12 months. | Continuous | 1 | 1 | 0 | Effective |
| ITGC-12 | IT operations | Service accounts have a named owner and are reviewed annually. | Annual | 86 | 86 | 23 | Deficiency |
| ITGC-13 | Governance | Security policies are reviewed and approved annually. | Annual | 15 | 15 | 3 | Deficiency |
| ITGC-14 | Governance | Workforce completes security awareness training annually. | Annual | 903 | 25 | 0 | Effective |

## Test procedures
- **ITGC-01:** Matched HR termination report to Entra ID disable timestamps for a random sample.
- **ITGC-02:** Inspected Q1–Q2 review evidence; reperformed the Q2 review against the AWS IAM and Entra role exports.
- **ITGC-03:** Selected new-access grants from Entra audit logs and traced each to an approved ticket.
- **ITGC-04:** Inspected Entra password policy, Conditional Access policies and MFA registration report.
- **ITGC-05:** Pulled deployment logs from GitHub Actions and matched each deployment to an approved change ticket.
- **ITGC-06:** Inspected branch protection settings on 14 production repositories.
- **ITGC-07:** For the ITGC-05 sample, inspected pipeline runs for a successful staging deployment and test stage.
- **ITGC-08:** Inspected AWS Backup job history and the related tickets for failed jobs.
- **ITGC-09:** Requested Q1–Q3 restore test records for the 4 Tier 1 systems.
- **ITGC-10:** Compared scanner results to the patching SLA for two sampled months.
- **ITGC-11:** Inspected SIEM retention settings and confirmed log presence for 3 sampled dates.
- **ITGC-12:** Exported service accounts from Entra ID and Active Directory; checked owner and last review fields.
- **ITGC-13:** Inspected approval dates for the policy and its 14 supporting standards.
- **ITGC-14:** Inspected LMS completion report and traced 25 employees to completion records.
