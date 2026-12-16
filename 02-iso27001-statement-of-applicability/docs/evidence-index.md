# Evidence reference index

Every status in the SoA points to evidence here. Rule: **nothing is marked Implemented unless the evidence can be produced on request.**

| Ref | Evidence | What it shows | Where it lives | Supports controls |
|---|---|---|---|---|
| EV-01 | Information Security Policy v1.2 | Approved by CEO; signed off at management review | Google Drive /ISMS/Policies | 5.1 |
| EV-02 | ISMS roles and responsibilities (RACI) | Names owners for every policy and risk | Google Drive /ISMS | 5.2 |
| EV-04 | Asset register | Laptop inventory from MDM plus AWS account list | MDM export; /ISMS/Assets | 5.9, 5.11, 7.13, 7.14 |
| EV-05 | Acceptable Use and Remote Working Policy | Signed by all staff | HR system acknowledgements | 5.10, 6.7, 7.7 |
| EV-06 | Data Classification Standard | Public, Internal, Customer Confidential | /ISMS/Standards | 5.12, 5.13 |
| EV-07 | Access Control Policy | Least privilege, joiner-mover-leaver rules | /ISMS/Policies | 5.15 |
| EV-08 | Okta configuration export | SSO, MFA policy, lifecycle hooks | Okta admin export (monthly) | 5.15, 5.16, 5.17, 8.5 |
| EV-09 | AWS IAM Identity Center permission sets | Roles, assignments, break-glass accounts | AWS export; IAM Access Analyzer | 8.2, 8.3, 8.18 |
| EV-10 | Quarterly access review records | Okta app reviews with approver sign-off | /ISMS/Access-Reviews | 5.18 |
| EV-11 | Supplier register and due diligence | Tiering, AWS SOC 2 review notes, DPAs | /ISMS/Suppliers | 5.19, 5.20, 5.22, 5.23, 7.4, 7.5, 7.11, 8.30 |
| EV-12 | Customer MSA and DPA security schedule | Contractual security commitments | Legal contract repository | 5.14 |
| EV-13 | Incident Response Plan and tabletop report | Plan v1.1; cloud breach tabletop | /ISMS/Incident | 5.5, 5.24, 5.25, 5.26, 5.27, 6.8 |
| EV-14 | Business continuity and DR plan | RTO/RPO, cross-region restore test | /ISMS/BCDR | 5.29, 5.30, 8.14 |
| EV-15 | Legal and regulatory register | GDPR, contracts, retention schedule | /ISMS/Legal | 5.5, 5.31, 5.32, 5.33, 5.34, 8.10 |
| EV-16 | HR onboarding and offboarding records | Background checks, contracts, NDAs, leaver checklist | HR system | 5.11, 6.1, 6.2, 6.4, 6.5, 6.6, 8.30 |
| EV-17 | Security awareness training records | Completion report and phishing simulation results | LMS export | 6.3 |
| EV-18 | MDM compliance report | Encryption, screen lock, USB block, OS updates | MDM dashboard export | 6.7, 7.7, 7.9, 7.10, 8.1, 8.12, 8.23 |
| EV-19 | EDR coverage report | Agent status on all laptops | EDR console export | 8.1, 8.7 |
| EV-20 | Vulnerability scan and patch reports | Weekly container and host scans | Scanner export | 8.8 |
| EV-21 | Infrastructure-as-code baseline and AWS Config rules | Terraform modules, Config conformance pack | Git repository; AWS Config | 5.23, 5.36, 5.37, 8.6, 8.9, 8.17, 8.31 |
| EV-22 | Backup configuration and restore tests | AWS Backup plans, quarterly restore logs | AWS Backup; /ISMS/BCDR | 8.13 |
| EV-23 | Logging configuration | CloudTrail, VPC flow logs, retention settings | AWS console; SIEM | 5.28, 5.33, 8.15 |
| EV-24 | GuardDuty and Security Hub findings log | Triage notes and tickets | Security Hub; ticketing | 5.6, 5.7, 5.25, 8.16 |
| EV-25 | Cryptography standard and KMS key policies | Key ownership, rotation, TLS policy | /ISMS/Standards; AWS KMS | 5.14, 8.24 |
| EV-26 | SDLC policy and CI security results | PR rules, SAST, dependency and secret scans | Git repository; CI logs | 5.8, 5.21, 8.4, 8.11, 8.19, 8.25, 8.26, 8.28, 8.29, 8.33 |
| EV-27 | Penetration test report | Annual third-party test of API | /ISMS/Assurance | 8.29, 8.34 |
| EV-28 | Change records | Merged pull requests and deployment history | Git repository; CI/CD | 5.3, 8.19, 8.32 |
| EV-29 | Network architecture | VPC diagram, security groups, WAF rules | /ISMS/Architecture; AWS | 8.20, 8.21, 8.22, 8.27 |
| EV-30 | Proof of no physical premises | Registered-agent address, remote-first HR policy, AWS billing, asset register with no servers | Company records; finance | 7.1, 7.2, 7.3, 7.4, 7.5, 7.6, 7.8, 7.11, 7.12 |
| EV-31 | Internal audit plan | ISO 27001 internal audit scope and schedule | /ISMS/Audit | 5.35 |
| EV-32 | Management review minutes | Quarterly ISMS review by leadership | /ISMS/Management-Review | 5.4 |
