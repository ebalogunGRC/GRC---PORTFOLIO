# Risk register

[← Project README](README.md) · [Live dashboard](https://ebalogungrc.github.io/GRC---PORTFOLIO/projects/risk-assessment/) · [CSV](../../downloads/01-risk-register.csv)

25 risks scored on a 5×5 scale (likelihood × impact). Inherent = before treatment; residual = after the treatment plan.

| ID | Risk | Domain | Inherent | Treatment | Residual | Owner | Due | Status |
|---|---|---|---|---|---|---|---|---|
| R-01 | Privileged account takeover | Identity & Access | 20 Critical | Mitigate | 8 Moderate | IAM Manager | Jan 31, 2027 | In progress |
| R-02 | Ransomware halts patient portal and claims | Resilience | 20 Critical | Mitigate | 9 Moderate | BCDR Manager | Mar 31, 2027 | In progress |
| R-03 | Unauthorized PHI access through over-broad cloud roles | Cloud & Data | 15 High | Mitigate | 8 Moderate | Cloud Platform Lead | Feb 28, 2027 | In progress |
| R-04 | Exploitation of internet-facing systems | Vulnerability Management | 20 Critical | Mitigate | 8 Moderate | IT Operations Manager | Dec 31, 2026 | In progress |
| R-05 | PHI breach at the EHR integration partner | Third-Party Risk | 15 High | Mitigate & transfer | 10 High | Vendor Risk Manager | Jan 15, 2027 | Residual accepted |
| R-06 | Business email compromise and payment fraud | Identity & Access | 12 High | Mitigate | 6 Moderate | IT Operations Manager | Dec 15, 2026 | In progress |
| R-07 | Delayed detection of an intrusion | Security Monitoring | 16 High | Mitigate | 8 Moderate | SOC Manager | Mar 31, 2027 | In progress |
| R-08 | Insider misuse of patient records | Cloud & Data | 12 High | Mitigate | 8 Moderate | Privacy Officer | Feb 28, 2027 | Not started |
| R-09 | Public exposure through cloud misconfiguration | Cloud & Data | 15 High | Mitigate | 5 Moderate | Cloud Platform Lead | Dec 31, 2026 | In progress |
| R-10 | Lost or stolen laptop with PHI | Endpoint | 9 Moderate | Mitigate | 4 Low | IT Operations Manager | Dec 15, 2026 | In progress |
| R-11 | Production secrets leaked from code repositories | Application Security | 20 Critical | Mitigate | 5 Moderate | AppSec Lead | Nov 30, 2026 | In progress |
| R-12 | Unsupported software in production | Vulnerability Management | 12 High | Avoid | 4 Low | IT Operations Manager | Mar 31, 2027 | In progress |
| R-13 | Recovery of the EHR integration hub exceeds tolerance | Resilience | 15 High | Mitigate | 8 Moderate | BCDR Manager | Apr 30, 2027 | In progress |
| R-14 | Former staff and contractors keep access | Identity & Access | 12 High | Mitigate | 6 Moderate | IAM Manager | Jan 31, 2027 | In progress |
| R-15 | PHI sent to the wrong recipient | Cloud & Data | 12 High | Mitigate | 6 Moderate | Privacy Officer | Jan 31, 2027 | Not started |
| R-16 | Extended AWS regional outage | Resilience | 10 High | Accept | 10 High | CTO | Jun 30, 2027 | Residual accepted |
| R-17 | Broken object-level authorization in the patient API | Application Security | 15 High | Mitigate | 5 Moderate | AppSec Lead | Nov 30, 2026 | Complete |
| R-18 | Malware spreads across endpoints | Endpoint | 9 Moderate | Mitigate | 6 Moderate | IT Operations Manager | Dec 31, 2026 | In progress |
| R-19 | Vulnerabilities age without an owner | Vulnerability Management | 12 High | Mitigate | 6 Moderate | CISO | Dec 31, 2026 | In progress |
| R-20 | Unapproved change reaches production | Application Security | 12 High | Mitigate | 6 Moderate | Engineering Director | Dec 31, 2026 | In progress |
| R-21 | PHI entered into unapproved AI tools | AI & Data | 16 High | Mitigate | 8 Moderate | Compliance Director | Jan 31, 2027 | In progress |
| R-22 | SOC 2 report qualified for missing evidence | Governance | 12 High | Mitigate | 4 Low | Compliance Director | Feb 28, 2027 | In progress |
| R-23 | Denial of service against the patient portal | Resilience | 6 Moderate | Mitigate | 4 Low | Cloud Platform Lead | Dec 31, 2026 | Complete |
| R-24 | Malicious open-source package enters the build | Application Security | 12 High | Mitigate | 6 Moderate | AppSec Lead | Feb 28, 2027 | Not started |
| R-25 | Out-of-date HIPAA risk analysis | Governance | 12 High | Mitigate | 4 Low | Compliance Director | Dec 15, 2026 | Complete |

## Full records
### R-01 · Privileged account takeover
| | |
|---|---|
| **Domain** | Identity & Access |
| **Threat event** | Phishing or MFA-fatigue attack against an Entra ID administrator. |
| **Vulnerability / condition** | 14 of 38 privileged role holders use push-notification MFA; all 38 roles are permanently assigned with no just-in-time elevation. |
| **Existing controls** | MFA enforced for all users; admin accounts separate from daily accounts. |
| **Inherent score** | Likelihood 4 × Impact 5 = **20 (Critical)** |
| **Treatment** | Mitigate: Enforce phishing-resistant MFA (FIDO2) for every privileged role, move roles to PIM with approval and 2-hour activation, alert on role activation outside change windows. |
| **Residual score** | Likelihood 2 × Impact 4 = **8 (Moderate)** |
| **Owner · due · status** | IAM Manager · Jan 31, 2027 · In progress |
| **NIST SP 800-53** | AC-2, AC-6, IA-2(1) |
| **ISO 27001 Annex A** | A.5.15, A.8.2, A.8.5 |
| **Linked records** | CIA-01, CIA-02, ITGC-02 |

### R-02 · Ransomware halts patient portal and claims
| | |
|---|---|
| **Domain** | Resilience |
| **Threat event** | Ransomware operator encrypts production EC2/RDS workloads and attempts to delete backups. |
| **Vulnerability / condition** | Backups are stored in the same AWS account as production with no object lock; the last full restore test of the EHR hub took 31 hours against a 4-hour RTO. |
| **Existing controls** | Daily snapshots, EDR on servers, network segmentation between web and data tiers. |
| **Inherent score** | Likelihood 4 × Impact 5 = **20 (Critical)** |
| **Treatment** | Mitigate: Move backups to an isolated vault account with AWS Backup Vault Lock, restore-test Tier 1 services quarterly, pre-approve a ransomware playbook with legal and comms. |
| **Residual score** | Likelihood 3 × Impact 3 = **9 (Moderate)** |
| **Owner · due · status** | BCDR Manager · Mar 31, 2027 · In progress |
| **NIST SP 800-53** | CP-9, CP-10, SI-3, IR-4 |
| **ISO 27001 Annex A** | A.8.13, A.5.29, A.8.7 |
| **Linked records** | BIA-02, BIA-03, CSF RC.RP-03 |

### R-03 · Unauthorized PHI access through over-broad cloud roles
| | |
|---|---|
| **Domain** | Cloud & Data |
| **Threat event** | An attacker with a compromised workload role, or an engineer, reads PHI tables outside business need. |
| **Vulnerability / condition** | Six IAM roles carry rds:* and s3:* on PHI resources; database audit logging is enabled on 2 of 5 PHI databases. |
| **Existing controls** | Encryption at rest with KMS; VPC isolation for data tier. |
| **Inherent score** | Likelihood 3 × Impact 5 = **15 (High)** |
| **Treatment** | Mitigate: Replace wildcard policies with resource-scoped roles, enable RDS audit logging on all PHI databases, review IAM Access Analyzer findings monthly. |
| **Residual score** | Likelihood 2 × Impact 4 = **8 (Moderate)** |
| **Owner · due · status** | Cloud Platform Lead · Feb 28, 2027 · In progress |
| **NIST SP 800-53** | AC-3, AC-6, AU-2, AU-12 |
| **ISO 27001 Annex A** | A.8.3, A.8.15 |
| **Linked records** | CIA-08, CIA-09 |

### R-04 · Exploitation of internet-facing systems
| | |
|---|---|
| **Domain** | Vulnerability Management |
| **Threat event** | Opportunistic exploitation of a known vulnerability on a public host. |
| **Vulnerability / condition** | 9 of 29 critical/high findings on internet-facing assets are past SLA; a legacy fax-to-EHR gateway still runs a Log4j 2.14 component. |
| **Existing controls** | Weekly authenticated scanning, WAF on the patient portal. |
| **Inherent score** | Likelihood 4 × Impact 5 = **20 (Critical)** |
| **Treatment** | Mitigate: Isolate and replace the fax gateway, enforce 15-day SLA for internet-facing criticals with automatic CISO escalation at day 10, add attack-surface monitoring. |
| **Residual score** | Likelihood 2 × Impact 4 = **8 (Moderate)** |
| **Owner · due · status** | IT Operations Manager · Dec 31, 2026 · In progress |
| **NIST SP 800-53** | RA-5, SI-2, CM-8 |
| **ISO 27001 Annex A** | A.8.8, A.8.9 |
| **Linked records** | VM-01, VM-02, CSF ID.RA-01 |

### R-05 · PHI breach at the EHR integration partner
| | |
|---|---|
| **Domain** | Third-Party Risk |
| **Threat event** | Compromise of Clinilink Systems, which holds a persistent VPN tunnel into the integration hub. |
| **Vulnerability / condition** | Clinilink's SOC 2 Type II report carries a qualified opinion on logical access; the tunnel allows any-to-any traffic into the hub subnet. |
| **Existing controls** | BAA in place; annual questionnaire. |
| **Inherent score** | Likelihood 3 × Impact 5 = **15 (High)** |
| **Treatment** | Mitigate & transfer: Restrict the tunnel to the two FHIR endpoints, require a corrective action plan from Clinilink, confirm cyber insurance covers vendor-originated breach costs. |
| **Residual score** | Likelihood 2 × Impact 5 = **10 (High)** |
| **Owner · due · status** | Vendor Risk Manager · Jan 15, 2027 · Residual accepted |
| **NIST SP 800-53** | SR-3, SR-6, SA-9, SC-7 |
| **ISO 27001 Annex A** | A.5.19, A.5.20, A.5.22 |
| **Linked records** | TPR-02 |

### R-06 · Business email compromise and payment fraud
| | |
|---|---|
| **Domain** | Identity & Access |
| **Threat event** | Attacker takes over a finance mailbox and redirects a vendor payment. |
| **Vulnerability / condition** | Legacy authentication is still allowed for 3 shared mailboxes; vendor bank-detail changes are approved by email only. |
| **Existing controls** | Email filtering, annual awareness training. |
| **Inherent score** | Likelihood 4 × Impact 3 = **12 (High)** |
| **Treatment** | Mitigate: Block legacy authentication tenant-wide, require call-back verification for bank-detail changes, add impossible-travel alerts on finance mailboxes. |
| **Residual score** | Likelihood 2 × Impact 3 = **6 (Moderate)** |
| **Owner · due · status** | IT Operations Manager · Dec 15, 2026 · In progress |
| **NIST SP 800-53** | IA-2, AC-17, AT-2 |
| **ISO 27001 Annex A** | A.5.14, A.6.3, A.8.5 |
| **Linked records** | CIA-04 |

### R-07 · Delayed detection of an intrusion
| | |
|---|---|
| **Domain** | Security Monitoring |
| **Threat event** | An attacker operates for weeks before anyone notices. |
| **Vulnerability / condition** | The SIEM ingests 23 of 37 required log sources (62%); AWS CloudTrail data events and Entra sign-in risk events are not ingested. |
| **Existing controls** | Outsourced SOC monitors EDR alerts 24/7. |
| **Inherent score** | Likelihood 4 × Impact 4 = **16 (High)** |
| **Treatment** | Mitigate: Onboard the 14 missing log sources in priority order, write detections for the top 10 ATT&CK techniques relevant to the environment, measure mean time to detect quarterly. |
| **Residual score** | Likelihood 2 × Impact 4 = **8 (Moderate)** |
| **Owner · due · status** | SOC Manager · Mar 31, 2027 · In progress |
| **NIST SP 800-53** | AU-6, SI-4, IR-4 |
| **ISO 27001 Annex A** | A.8.15, A.8.16 |
| **Linked records** | CSF DE.CM-01, CSF DE.AE-03 |

### R-08 · Insider misuse of patient records
| | |
|---|---|
| **Domain** | Cloud & Data |
| **Threat event** | A support agent browses or exports records without a ticket-driven reason. |
| **Vulnerability / condition** | The support console lets 64 agents search any patient; record views are logged but never reviewed. |
| **Existing controls** | Background checks, acceptable use policy. |
| **Inherent score** | Likelihood 3 × Impact 4 = **12 (High)** |
| **Treatment** | Mitigate: Restrict search to assigned clinics, require a ticket number to open a record, run a weekly anomaly report reviewed by the Privacy Officer. |
| **Residual score** | Likelihood 2 × Impact 4 = **8 (Moderate)** |
| **Owner · due · status** | Privacy Officer · Feb 28, 2027 · Not started |
| **NIST SP 800-53** | AC-6, AU-6, PS-6 |
| **ISO 27001 Annex A** | A.5.18, A.8.3 |
| **Linked records** | CSF DE.CM-03 |

### R-09 · Public exposure through cloud misconfiguration
| | |
|---|---|
| **Domain** | Cloud & Data |
| **Threat event** | A storage bucket or security group is opened to the internet during a release. |
| **Vulnerability / condition** | S3 Block Public Access is not enforced at the account level in 2 of 6 accounts; no preventive guardrails in CI. |
| **Existing controls** | AWS Config rules in report-only mode. |
| **Inherent score** | Likelihood 3 × Impact 5 = **15 (High)** |
| **Treatment** | Mitigate: Enforce Block Public Access through an SCP in every account, move Config rules to auto-remediation, add IaC scanning to the deployment pipeline. |
| **Residual score** | Likelihood 1 × Impact 5 = **5 (Moderate)** |
| **Owner · due · status** | Cloud Platform Lead · Dec 31, 2026 · In progress |
| **NIST SP 800-53** | CM-6, CM-7, AC-3 |
| **ISO 27001 Annex A** | A.8.9, A.8.27 |
| **Linked records** | CIA-10 |

### R-10 · Lost or stolen laptop with PHI
| | |
|---|---|
| **Domain** | Endpoint |
| **Threat event** | A clinic-support laptop is stolen from a vehicle. |
| **Vulnerability / condition** | BitLocker is enforced on 96% of laptops; 41 devices are out of compliance in Intune for more than 30 days. |
| **Existing controls** | Intune device management, remote wipe. |
| **Inherent score** | Likelihood 3 × Impact 3 = **9 (Moderate)** |
| **Treatment** | Mitigate: Block non-compliant devices from Microsoft 365 through Conditional Access, report compliance weekly to IT Operations. |
| **Residual score** | Likelihood 2 × Impact 2 = **4 (Low)** |
| **Owner · due · status** | IT Operations Manager · Dec 15, 2026 · In progress |
| **NIST SP 800-53** | SC-28, MP-5, AC-19 |
| **ISO 27001 Annex A** | A.8.1, A.7.9 |
| **Linked records** | CIA-05 |

### R-11 · Production secrets leaked from code repositories
| | |
|---|---|
| **Domain** | Application Security |
| **Threat event** | Static credentials committed to source code are harvested and used against production. |
| **Vulnerability / condition** | A secrets scan found 11 live credentials in 4 repositories, including an RDS master password for a PHI database. |
| **Existing controls** | Private repositories, SSO for GitHub. |
| **Inherent score** | Likelihood 4 × Impact 5 = **20 (Critical)** |
| **Treatment** | Mitigate: Rotate all 11 credentials immediately, move secrets to AWS Secrets Manager, enable push protection on every repository. |
| **Residual score** | Likelihood 1 × Impact 5 = **5 (Moderate)** |
| **Owner · due · status** | AppSec Lead · Nov 30, 2026 · In progress |
| **NIST SP 800-53** | IA-5, SA-11, SC-12 |
| **ISO 27001 Annex A** | A.5.17, A.8.4, A.8.28 |
| **Linked records** | VM-06 |

### R-12 · Unsupported software in production
| | |
|---|---|
| **Domain** | Vulnerability Management |
| **Threat event** | A vulnerability with no available patch is exploited on an end-of-life system. |
| **Vulnerability / condition** | Seven Windows Server 2012 R2 hosts remain in production, including the claims batch scheduler. |
| **Existing controls** | Hosts are on an internal subnet; ESU not purchased. |
| **Inherent score** | Likelihood 3 × Impact 4 = **12 (High)** |
| **Treatment** | Avoid: Migrate the claims scheduler to a supported platform and decommission all seven hosts. |
| **Residual score** | Likelihood 1 × Impact 4 = **4 (Low)** |
| **Owner · due · status** | IT Operations Manager · Mar 31, 2027 · In progress |
| **NIST SP 800-53** | SA-22, CM-8, SI-2 |
| **ISO 27001 Annex A** | A.8.8, A.5.9 |
| **Linked records** | VM-05 |

### R-13 · Recovery of the EHR integration hub exceeds tolerance
| | |
|---|---|
| **Domain** | Resilience |
| **Threat event** | A regional outage or corruption event forces a rebuild of the integration hub. |
| **Vulnerability / condition** | Recovery depends on two engineers and an undocumented message-queue rebuild; last test: 31 hours vs 4-hour RTO. |
| **Existing controls** | Daily RDS snapshots; infrastructure partly in Terraform. |
| **Inherent score** | Likelihood 3 × Impact 5 = **15 (High)** |
| **Treatment** | Mitigate: Codify the full hub in Terraform, document the queue rebuild runbook, run a timed restore each quarter until RTO is met twice in a row. |
| **Residual score** | Likelihood 2 × Impact 4 = **8 (Moderate)** |
| **Owner · due · status** | BCDR Manager · Apr 30, 2027 · In progress |
| **NIST SP 800-53** | CP-2, CP-4, CP-10 |
| **ISO 27001 Annex A** | A.5.30, A.8.14 |
| **Linked records** | BIA-02 |

### R-14 · Former staff and contractors keep access
| | |
|---|---|
| **Domain** | Identity & Access |
| **Threat event** | A leaver uses an account that should have been disabled. |
| **Vulnerability / condition** | In a sample of 25 terminations, 3 accounts stayed active more than 5 business days; SaaS apps outside SSO are deprovisioned by hand. |
| **Existing controls** | HR ticket triggers AD disable. |
| **Inherent score** | Likelihood 4 × Impact 3 = **12 (High)** |
| **Treatment** | Mitigate: Drive deprovisioning from the HR system through SCIM, bring the 9 non-SSO apps under SSO, reconcile leavers weekly. |
| **Residual score** | Likelihood 2 × Impact 3 = **6 (Moderate)** |
| **Owner · due · status** | IAM Manager · Jan 31, 2027 · In progress |
| **NIST SP 800-53** | AC-2(3), PS-4 |
| **ISO 27001 Annex A** | A.5.18, A.6.5 |
| **Linked records** | ITGC-01, CIA-06 |

### R-15 · PHI sent to the wrong recipient
| | |
|---|---|
| **Domain** | Cloud & Data |
| **Threat event** | Staff email unencrypted PHI externally or to the wrong clinic. |
| **Vulnerability / condition** | No DLP policy for PHI identifiers; 6 misdirected-email incidents logged in the past year. |
| **Existing controls** | Policy prohibits unencrypted PHI by email. |
| **Inherent score** | Likelihood 4 × Impact 3 = **12 (High)** |
| **Treatment** | Mitigate: Deploy Purview DLP with policy tips for MRN and SSN patterns, auto-encrypt external mail containing PHI. |
| **Residual score** | Likelihood 2 × Impact 3 = **6 (Moderate)** |
| **Owner · due · status** | Privacy Officer · Jan 31, 2027 · Not started |
| **NIST SP 800-53** | SC-8, AC-4, SI-4 |
| **ISO 27001 Annex A** | A.5.14, A.8.12 |
| **Linked records** | — |

### R-16 · Extended AWS regional outage
| | |
|---|---|
| **Domain** | Resilience |
| **Threat event** | us-west-2 is unavailable for more than 24 hours. |
| **Vulnerability / condition** | All production runs in a single region; a warm standby would cost about $310K per year. |
| **Existing controls** | Multi-AZ deployment for databases. |
| **Inherent score** | Likelihood 2 × Impact 5 = **10 (High)** |
| **Treatment** | Accept: Accept for FY2027 with a documented manual-contingency procedure for clinics; revisit when contracts require a sub-24-hour recovery commitment. |
| **Residual score** | Likelihood 2 × Impact 5 = **10 (High)** |
| **Owner · due · status** | CTO · Jun 30, 2027 · Residual accepted |
| **NIST SP 800-53** | CP-2, CP-7 |
| **ISO 27001 Annex A** | A.5.30 |
| **Linked records** | BIA-01 |

### R-17 · Broken object-level authorization in the patient API
| | |
|---|---|
| **Domain** | Application Security |
| **Threat event** | A patient changes an ID in an API call and retrieves another patient's records. |
| **Vulnerability / condition** | The 2026 penetration test confirmed one BOLA flaw on /appointments; no automated authorization tests exist. |
| **Existing controls** | WAF, OAuth 2.0 tokens. |
| **Inherent score** | Likelihood 3 × Impact 5 = **15 (High)** |
| **Treatment** | Mitigate: Fix the /appointments flaw, add object-ownership checks to the shared API middleware, add authorization tests to CI. |
| **Residual score** | Likelihood 1 × Impact 5 = **5 (Moderate)** |
| **Owner · due · status** | AppSec Lead · Nov 30, 2026 · Complete |
| **NIST SP 800-53** | AC-3, SA-11, SI-10 |
| **ISO 27001 Annex A** | A.8.26, A.8.29 |
| **Linked records** | VM-03 |

### R-18 · Malware spreads across endpoints
| | |
|---|---|
| **Domain** | Endpoint |
| **Threat event** | Commodity malware moves laterally from one workstation. |
| **Vulnerability / condition** | EDR is missing on 74 of 1,050 endpoints (7%), mostly clinic kiosks and lab machines. |
| **Existing controls** | Defender antivirus, Windows Firewall. |
| **Inherent score** | Likelihood 3 × Impact 3 = **9 (Moderate)** |
| **Treatment** | Mitigate: Deploy EDR to the remaining 74 devices or isolate them on a kiosk VLAN, alert on agents that stop reporting for 72 hours. |
| **Residual score** | Likelihood 2 × Impact 3 = **6 (Moderate)** |
| **Owner · due · status** | IT Operations Manager · Dec 31, 2026 · In progress |
| **NIST SP 800-53** | SI-3, SI-4, CM-8 |
| **ISO 27001 Annex A** | A.8.7, A.8.1 |
| **Linked records** | VM-09 |

### R-19 · Vulnerabilities age without an owner
| | |
|---|---|
| **Domain** | Vulnerability Management |
| **Threat event** | Findings stay open because nobody is accountable for them. |
| **Vulnerability / condition** | 31% of open findings have no assigned owner; there is no exception process for findings that cannot meet SLA. |
| **Existing controls** | Scanner reports emailed weekly to IT. |
| **Inherent score** | Likelihood 4 × Impact 3 = **12 (High)** |
| **Treatment** | Mitigate: Assign ownership by asset tag, publish SLAs in the vulnerability standard, introduce a time-bound risk-acceptance form signed by the asset owner and CISO. |
| **Residual score** | Likelihood 2 × Impact 3 = **6 (Moderate)** |
| **Owner · due · status** | CISO · Dec 31, 2026 · In progress |
| **NIST SP 800-53** | RA-5, CA-5, PM-4 |
| **ISO 27001 Annex A** | A.8.8 |
| **Linked records** | VM program |

### R-20 · Unapproved change reaches production
| | |
|---|---|
| **Domain** | Application Security |
| **Threat event** | A developer deploys directly to production and introduces an outage or a security defect. |
| **Vulnerability / condition** | 2 of 25 sampled production deployments had no approved change ticket; branch protection can be bypassed by repository admins. |
| **Existing controls** | Pull-request reviews required on main. |
| **Inherent score** | Likelihood 3 × Impact 4 = **12 (High)** |
| **Treatment** | Mitigate: Remove admin bypass on branch protection, link every deployment to an approved change, report unlinked deployments weekly. |
| **Residual score** | Likelihood 2 × Impact 3 = **6 (Moderate)** |
| **Owner · due · status** | Engineering Director · Dec 31, 2026 · In progress |
| **NIST SP 800-53** | CM-3, CM-5, SA-10 |
| **ISO 27001 Annex A** | A.8.32, A.8.4 |
| **Linked records** | ITGC-05, ITGC-06 |

### R-21 · PHI entered into unapproved AI tools
| | |
|---|---|
| **Domain** | AI & Data |
| **Threat event** | Staff paste patient data into public generative-AI services. |
| **Vulnerability / condition** | Proxy logs show 340 users reached 11 unapproved AI services in September; no AI acceptable-use policy exists. |
| **Existing controls** | General acceptable use policy. |
| **Inherent score** | Likelihood 4 × Impact 4 = **16 (High)** |
| **Treatment** | Mitigate: Publish an AI acceptable-use policy, provide an approved enterprise AI assistant, block unapproved AI domains for users with PHI access. |
| **Residual score** | Likelihood 2 × Impact 4 = **8 (Moderate)** |
| **Owner · due · status** | Compliance Director · Jan 31, 2027 · In progress |
| **NIST SP 800-53** | PL-4, AC-4, SC-7 |
| **ISO 27001 Annex A** | A.5.10, A.5.12 |
| **Linked records** | AI program |

### R-22 · SOC 2 report qualified for missing evidence
| | |
|---|---|
| **Domain** | Governance |
| **Threat event** | Auditors cannot obtain evidence for key controls, leading to exceptions in the Type II report. |
| **Vulnerability / condition** | Evidence lives in personal drives and email; 4 controls lacked evidence for at least one quarter in FY2026. |
| **Existing controls** | Compliance team requests evidence before fieldwork. |
| **Inherent score** | Likelihood 4 × Impact 3 = **12 (High)** |
| **Treatment** | Mitigate: Stand up a central evidence repository with owners and due dates per control, run quarterly internal control self-assessments. |
| **Residual score** | Likelihood 2 × Impact 2 = **4 (Low)** |
| **Owner · due · status** | Compliance Director · Feb 28, 2027 · In progress |
| **NIST SP 800-53** | CA-2, CA-7, PM-14 |
| **ISO 27001 Annex A** | A.5.35, A.5.36 |
| **Linked records** | ITGC program |

### R-23 · Denial of service against the patient portal
| | |
|---|---|
| **Domain** | Resilience |
| **Threat event** | A volumetric or application-layer attack makes the portal unavailable. |
| **Vulnerability / condition** | The portal sits behind CloudFront with AWS Shield Standard; no rate limiting on login. |
| **Existing controls** | Auto-scaling groups, CloudFront. |
| **Inherent score** | Likelihood 2 × Impact 3 = **6 (Moderate)** |
| **Treatment** | Mitigate: Add WAF rate-based rules on authentication endpoints, document an escalation path to AWS support. |
| **Residual score** | Likelihood 2 × Impact 2 = **4 (Low)** |
| **Owner · due · status** | Cloud Platform Lead · Dec 31, 2026 · Complete |
| **NIST SP 800-53** | SC-5, CP-2 |
| **ISO 27001 Annex A** | A.8.6, A.8.20 |
| **Linked records** | — |

### R-24 · Malicious open-source package enters the build
| | |
|---|---|
| **Domain** | Application Security |
| **Threat event** | A compromised dependency executes code during the CI build. |
| **Vulnerability / condition** | No software composition analysis on 9 of 14 services; build runners have long-lived AWS keys. |
| **Existing controls** | Dependabot alerts on 5 repositories. |
| **Inherent score** | Likelihood 3 × Impact 4 = **12 (High)** |
| **Treatment** | Mitigate: Run SCA on every repository, pin dependencies, replace runner keys with short-lived OIDC credentials. |
| **Residual score** | Likelihood 2 × Impact 3 = **6 (Moderate)** |
| **Owner · due · status** | AppSec Lead · Feb 28, 2027 · Not started |
| **NIST SP 800-53** | SR-3, SA-12, SI-7 |
| **ISO 27001 Annex A** | A.8.28, A.5.21 |
| **Linked records** | — |

### R-25 · Out-of-date HIPAA risk analysis
| | |
|---|---|
| **Domain** | Governance |
| **Threat event** | An OCR investigation finds the required enterprise risk analysis is incomplete. |
| **Vulnerability / condition** | The last formal HIPAA risk analysis was completed in 2023 and does not cover the telehealth app launched in 2025. |
| **Existing controls** | Annual policy review. |
| **Inherent score** | Likelihood 3 × Impact 4 = **12 (High)** |
| **Treatment** | Mitigate: Adopt this assessment as the FY2026 HIPAA risk analysis of record and refresh it annually and after major system changes. |
| **Residual score** | Likelihood 1 × Impact 4 = **4 (Low)** |
| **Owner · due · status** | Compliance Director · Dec 15, 2026 · Complete |
| **NIST SP 800-53** | RA-3, PM-9 |
| **ISO 27001 Annex A** | Clause 6.1.2, Clause 8.2 |
| **Linked records** | — |
