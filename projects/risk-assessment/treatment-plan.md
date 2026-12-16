# Treatment plan

[← Project README](README.md) · [Live dashboard](https://ebalogungrc.github.io/GRC---PORTFOLIO/projects/risk-assessment/) · [CSV](../../downloads/01-risk-register.csv)

Open treatments, earliest due date first.

| Due | ID | Risk | Treatment plan | Owner | Status |
|---|---|---|---|---|---|
| Nov 30, 2026 | R-11 | Production secrets leaked from code repositories | Rotate all 11 credentials immediately, move secrets to AWS Secrets Manager, enable push protection on every repository. | AppSec Lead | In progress |
| Dec 15, 2026 | R-06 | Business email compromise and payment fraud | Block legacy authentication tenant-wide, require call-back verification for bank-detail changes, add impossible-travel alerts on finance mailboxes. | IT Operations Manager | In progress |
| Dec 15, 2026 | R-10 | Lost or stolen laptop with PHI | Block non-compliant devices from Microsoft 365 through Conditional Access, report compliance weekly to IT Operations. | IT Operations Manager | In progress |
| Dec 31, 2026 | R-04 | Exploitation of internet-facing systems | Isolate and replace the fax gateway, enforce 15-day SLA for internet-facing criticals with automatic CISO escalation at day 10, add attack-surface monitoring. | IT Operations Manager | In progress |
| Dec 31, 2026 | R-09 | Public exposure through cloud misconfiguration | Enforce Block Public Access through an SCP in every account, move Config rules to auto-remediation, add IaC scanning to the deployment pipeline. | Cloud Platform Lead | In progress |
| Dec 31, 2026 | R-18 | Malware spreads across endpoints | Deploy EDR to the remaining 74 devices or isolate them on a kiosk VLAN, alert on agents that stop reporting for 72 hours. | IT Operations Manager | In progress |
| Dec 31, 2026 | R-19 | Vulnerabilities age without an owner | Assign ownership by asset tag, publish SLAs in the vulnerability standard, introduce a time-bound risk-acceptance form signed by the asset owner and CISO. | CISO | In progress |
| Dec 31, 2026 | R-20 | Unapproved change reaches production | Remove admin bypass on branch protection, link every deployment to an approved change, report unlinked deployments weekly. | Engineering Director | In progress |
| Jan 15, 2027 | R-05 | PHI breach at the EHR integration partner | Restrict the tunnel to the two FHIR endpoints, require a corrective action plan from Clinilink, confirm cyber insurance covers vendor-originated breach costs. | Vendor Risk Manager | Residual accepted |
| Jan 31, 2027 | R-01 | Privileged account takeover | Enforce phishing-resistant MFA (FIDO2) for every privileged role, move roles to PIM with approval and 2-hour activation, alert on role activation outside change windows. | IAM Manager | In progress |
| Jan 31, 2027 | R-14 | Former staff and contractors keep access | Drive deprovisioning from the HR system through SCIM, bring the 9 non-SSO apps under SSO, reconcile leavers weekly. | IAM Manager | In progress |
| Jan 31, 2027 | R-15 | PHI sent to the wrong recipient | Deploy Purview DLP with policy tips for MRN and SSN patterns, auto-encrypt external mail containing PHI. | Privacy Officer | Not started |
| Jan 31, 2027 | R-21 | PHI entered into unapproved AI tools | Publish an AI acceptable-use policy, provide an approved enterprise AI assistant, block unapproved AI domains for users with PHI access. | Compliance Director | In progress |
| Feb 28, 2027 | R-03 | Unauthorized PHI access through over-broad cloud roles | Replace wildcard policies with resource-scoped roles, enable RDS audit logging on all PHI databases, review IAM Access Analyzer findings monthly. | Cloud Platform Lead | In progress |
| Feb 28, 2027 | R-08 | Insider misuse of patient records | Restrict search to assigned clinics, require a ticket number to open a record, run a weekly anomaly report reviewed by the Privacy Officer. | Privacy Officer | Not started |
| Feb 28, 2027 | R-22 | SOC 2 report qualified for missing evidence | Stand up a central evidence repository with owners and due dates per control, run quarterly internal control self-assessments. | Compliance Director | In progress |
| Feb 28, 2027 | R-24 | Malicious open-source package enters the build | Run SCA on every repository, pin dependencies, replace runner keys with short-lived OIDC credentials. | AppSec Lead | Not started |
| Mar 31, 2027 | R-02 | Ransomware halts patient portal and claims | Move backups to an isolated vault account with AWS Backup Vault Lock, restore-test Tier 1 services quarterly, pre-approve a ransomware playbook with legal and comms. | BCDR Manager | In progress |
| Mar 31, 2027 | R-07 | Delayed detection of an intrusion | Onboard the 14 missing log sources in priority order, write detections for the top 10 ATT&CK techniques relevant to the environment, measure mean time to detect quarterly. | SOC Manager | In progress |
| Mar 31, 2027 | R-12 | Unsupported software in production | Migrate the claims scheduler to a supported platform and decommission all seven hosts. | IT Operations Manager | In progress |
| Apr 30, 2027 | R-13 | Recovery of the EHR integration hub exceeds tolerance | Codify the full hub in Terraform, document the queue rebuild runbook, run a timed restore each quarter until RTO is met twice in a row. | BCDR Manager | In progress |
| Jun 30, 2027 | R-16 | Extended AWS regional outage | Accept for FY2027 with a documented manual-contingency procedure for clinics; revisit when contracts require a sub-24-hour recovery commitment. | CTO | Residual accepted |
