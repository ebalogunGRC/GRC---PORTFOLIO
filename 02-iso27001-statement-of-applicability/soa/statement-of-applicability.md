# Statement of Applicability: CloudNative Analytics Ltd

**Standard:** ISO/IEC 27001:2022, Annex A · **Version:** 1.0 · **Date:** 15 December 2026 · **Prepared by:** Emmanuel Balogun · **Approved by:** CEO (pending management review)

All 93 Annex A controls are listed. **83 apply** and **10 are excluded**. Every included control names the risk it treats and the evidence behind its status. Every exclusion has a full defence in [`/exclusions`](../exclusions/).

Status key: **Implemented** = operating, with evidence on demand · **Partially implemented** = gaps documented, fix dated · **Planned** = approved, owned, not started · **Not applicable** = excluded with justification.

A sortable copy is in [`statement-of-applicability.csv`](statement-of-applicability.csv).

## 5. Organizational (37 controls)

| Control | Name | Applicable | Justification | Risks | Status | Evidence | Owner |
|---|---|---|---|---|---|---|---|
| 5.1 | Policies for information security | Yes | Sets the rules every other control depends on. Customers require it as part of ISO 27001 certification. | R-001, R-003, R-004 | Implemented | EV-01 | Head of Security |
| 5.2 | Information security roles and responsibilities | Yes | Each top risk needs a named owner. Head of Security owns the ISMS; platform owner accountable for AWS. | R-001, R-003, R-004 | Implemented | EV-02 | CEO |
| 5.3 | Segregation of duties | Yes | No single engineer should change and approve production infrastructure. PR approval enforced on app repos; Terraform repo still allows self-merge by 2 admins. | R-003, R-004 | Partially implemented | EV-28 | CTO |
| 5.4 | Management responsibilities | Yes | Leadership must require staff to follow policy. Covered in management review and manager onboarding. | R-004 | Implemented | EV-32 | CEO |
| 5.5 | Contact with authorities | Yes | GDPR requires breach notice to the Irish DPC within 72 hours because customer data is processed in eu-west-1. | R-001 | Implemented | EV-13, EV-15 | Legal Counsel |
| 5.6 | Contact with special interest groups | Yes | AWS security bulletins and a cloud security community give early warning of misconfiguration and service threats. Membership informal; no tracking yet. | R-003 | Partially implemented | EV-24 | Head of Security |
| 5.7 | Threat intelligence | Yes | GuardDuty threat feeds are active, but intelligence is not yet reviewed or reported on a schedule. | R-001, R-003, R-005 | Partially implemented | EV-24 | Head of Security |
| 5.8 | Information security in project management | Yes | New features that touch customer data need a security review before build. Template drafted; go-live Q2. | R-003 | Planned | EV-26 | CTO |
| 5.9 | Inventory of information and other associated assets | Yes | Laptops are fully inventoried in MDM; AWS resources are not yet tagged to owners in one register. | R-001, R-002, R-003 | Partially implemented | EV-04 | IT Lead |
| 5.10 | Acceptable use of information and other associated assets | Yes | Sets rules for company laptops at home, including no printing of customer data. Signed by all staff. | R-002, R-004 | Implemented | EV-05 | Head of Security |
| 5.11 | Return of assets | Yes | Leavers return laptops by prepaid courier; remote wipe if not returned in 10 days. | R-002, R-004 | Implemented | EV-16, EV-04 | IT Lead |
| 5.12 | Classification of information | Yes | Customer analytics data must be handled differently from internal data. Three-level scheme in use. | R-001 | Implemented | EV-06 | Head of Security |
| 5.13 | Labelling of information | Yes | AWS resources holding customer data are tagged by classification; documents in Google Workspace are not yet labelled. | R-001 | Partially implemented | EV-06 | Head of Security |
| 5.14 | Information transfer | Yes | Customer data enters and leaves only through the TLS 1.2+ API. Rules are written into customer contracts. | R-001 | Implemented | EV-12, EV-25 | CTO |
| 5.15 | Access control | Yes | Least privilege for customer data is the main treatment for unauthorized access and insider risk. | R-001, R-004 | Implemented | EV-07, EV-08 | Head of Security |
| 5.16 | Identity management | Yes | One identity per person in Okta, linked to HR records; no shared accounts. | R-001, R-004 | Implemented | EV-08 | IT Lead |
| 5.17 | Authentication information | Yes | Passwords managed in a company password manager; secrets in AWS Secrets Manager. | R-001 | Implemented | EV-08 | IT Lead |
| 5.18 | Access rights | Yes | Access is approved and removed via Okta. Quarterly reviews cover Okta apps but not yet AWS permission sets. | R-001, R-004 | Partially implemented | EV-10 | Head of Security |
| 5.19 | Information security in supplier relationships | Yes | AWS hosts all customer data, so a breach there is a high-rated risk. Suppliers tiered and reviewed. | R-005 | Implemented | EV-11 | COO |
| 5.20 | Addressing information security within supplier agreements | Yes | AWS Customer Agreement and DPA reviewed; security terms recorded for every Tier 1 supplier. | R-005 | Implemented | EV-11 | Legal Counsel |
| 5.21 | Managing information security in the ICT supply chain | Yes | Open-source libraries in the API are scanned in CI; container base images are not yet pinned and scanned. | R-003, R-005 | Partially implemented | EV-26 | CTO |
| 5.22 | Monitoring, review and change management of supplier services | Yes | AWS SOC 2 reviewed annually; other Tier 1 suppliers not yet on a review calendar. | R-005 | Partially implemented | EV-11 | COO |
| 5.23 | Information security for use of cloud services | Yes | 100% of infrastructure is AWS, so the shared-responsibility split must be explicit. | R-003, R-005 | Implemented | EV-11, EV-21 | CTO |
| 5.24 | Information security incident management planning and preparation | Yes | Plan approved and tested in a cloud breach tabletop. Customers expect a defined response. | R-001, R-003, R-005 | Implemented | EV-13 | Head of Security |
| 5.25 | Assessment and decision on information security events | Yes | GuardDuty and Security Hub findings are triaged with severity criteria in the plan. | R-001, R-003 | Implemented | EV-13, EV-24 | Head of Security |
| 5.26 | Response to information security incidents | Yes | Playbooks for leaked keys, public S3 bucket and lost laptop. | R-001, R-003 | Implemented | EV-13 | Head of Security |
| 5.27 | Learning from information security incidents | Yes | Post-incident reviews written, but actions are not tracked to closure. | R-003 | Partially implemented | EV-13 | Head of Security |
| 5.28 | Collection of evidence | Yes | CloudTrail is retained, but there is no written evidence-handling procedure yet. | R-001, R-004 | Partially implemented | EV-23 | Head of Security |
| 5.29 | Information security during disruption | Yes | Security controls must keep working during an AWS regional outage. BC plan exists; security annex missing. | R-006 | Partially implemented | EV-14 | CTO |
| 5.30 | ICT readiness for business continuity | Yes | Single-region (eu-west-1) design; cross-region restore tested once, RTO not yet met. | R-005, R-006 | Partially implemented | EV-14 | CTO |
| 5.31 | Legal, statutory, regulatory and contractual requirements | Yes | GDPR and customer contract duties are listed in one register. | R-001 | Implemented | EV-15 | Legal Counsel |
| 5.32 | Intellectual property rights | Yes | Open-source licence terms and customer data ownership are tracked. | R-004 | Implemented | EV-15 | Legal Counsel |
| 5.33 | Protection of records | Yes | Retention set for customer data, logs and ISMS records. | R-001 | Implemented | EV-15, EV-23 | Legal Counsel |
| 5.34 | Privacy and protection of PII | Yes | GDPR processor duties apply. Records of processing exist; DPIAs not done for two newer features. | R-001 | Partially implemented | EV-15 | Legal Counsel |
| 5.35 | Independent review of information security | Yes | Certification requires an internal audit before Stage 2. Audit scheduled for month 4. | R-001, R-003 | Planned | EV-31 | CEO |
| 5.36 | Compliance with policies, rules and standards for information security | Yes | AWS Config checks technical rules automatically; non-technical policy checks not yet scheduled. | R-003 | Partially implemented | EV-21 | Head of Security |
| 5.37 | Documented operating procedures | Yes | Most infrastructure is code, but restore and key-rotation runbooks are missing. | R-003, R-006 | Partially implemented | EV-21 | Platform Lead |
## 6. People (8 controls)

| Control | Name | Applicable | Justification | Risks | Status | Evidence | Owner |
|---|---|---|---|---|---|---|---|
| 6.1 | Screening | Yes | Staff with production access can read customer data, so background checks are done before start. | R-004 | Implemented | EV-16 | Head of People |
| 6.2 | Terms and conditions of employment | Yes | Contracts include security and confidentiality clauses. | R-004 | Implemented | EV-16 | Head of People |
| 6.3 | Information security awareness, education and training | Yes | Staff mistakes drive phishing, laptop loss and misconfiguration. 100% completion this year. | R-001, R-002, R-003, R-004 | Implemented | EV-17 | Head of Security |
| 6.4 | Disciplinary process | Yes | A clear process deters insider misuse. | R-004 | Implemented | EV-16 | Head of People |
| 6.5 | Responsibilities after termination or change of employment | Yes | Confidentiality duties continue after leaving; access removed same day via Okta. | R-004 | Implemented | EV-16 | Head of People |
| 6.6 | Confidentiality or non-disclosure agreements | Yes | Signed by every employee and contractor. | R-004 | Implemented | EV-16 | Legal Counsel |
| 6.7 | Remote working | Yes | All 85 staff work remotely, so this is a core control, not an edge case. | R-002, R-004 | Implemented | EV-05, EV-18 | Head of Security |
| 6.8 | Information security event reporting | Yes | Staff report lost laptops and phishing through one Slack channel and form. | R-001, R-002 | Implemented | EV-13 | Head of Security |
## 7. Physical (14 controls)

| Control | Name | Applicable | Justification | Risks | Status | Evidence | Owner |
|---|---|---|---|---|---|---|---|
| 7.1 | Physical security perimeters | **No** | EXCLUDED. No offices, data centers or server rooms. Data center perimeters are AWS's responsibility (see 5.23). | — | Not applicable | EV-30 | Head of Security |
| 7.2 | Physical entry | **No** | EXCLUDED. No company premises to control entry to. | — | Not applicable | EV-30 | Head of Security |
| 7.3 | Securing offices, rooms and facilities | **No** | EXCLUDED. No offices, rooms or facilities are owned or leased. | — | Not applicable | EV-30 | Head of Security |
| 7.4 | Physical security monitoring | **No** | EXCLUDED. No premises to monitor; AWS monitors its data centers (SOC 2). | — | Not applicable | EV-30, EV-11 | Head of Security |
| 7.5 | Protecting against physical and environmental threats | **No** | EXCLUDED. No facilities of our own; environmental protection of hosting is inherited from AWS. | — | Not applicable | EV-30, EV-11 | Head of Security |
| 7.6 | Working in secure areas | **No** | EXCLUDED. There are no secure areas. | — | Not applicable | EV-30 | Head of Security |
| 7.7 | Clear desk and clear screen | Yes | Still applies at home: screens lock after 5 minutes via MDM and printing customer data is not allowed. | R-002 | Implemented | EV-05, EV-18 | IT Lead |
| 7.8 | Equipment siting and protection | **No** | EXCLUDED. No on-premises equipment. Laptops are covered by 7.9 and 8.1. | — | Not applicable | EV-30 | IT Lead |
| 7.9 | Security of assets off-premises | Yes | Every company laptop is off-premises, so this is the main physical control that applies. | R-002 | Implemented | EV-18 | IT Lead |
| 7.10 | Storage media | Yes | USB storage is blocked by MDM and laptop disks are encrypted. | R-002 | Implemented | EV-18 | IT Lead |
| 7.11 | Supporting utilities | **No** | EXCLUDED. No processing facilities of our own; power and cooling for hosting are inherited from AWS. | — | Not applicable | EV-30, EV-11 | Platform Lead |
| 7.12 | Cabling security | **No** | EXCLUDED. No company cabling. Data in transit protected by encryption (8.24). | — | Not applicable | EV-30 | Platform Lead |
| 7.13 | Equipment maintenance | Yes | Laptops need vendor warranty and a refresh cycle to stay supported. | R-002 | Implemented | EV-04 | IT Lead |
| 7.14 | Secure disposal or re-use of equipment | Yes | Returned laptops are wiped with a certificate before re-use or recycling. | R-002 | Implemented | EV-04 | IT Lead |
## 8. Technological (34 controls)

| Control | Name | Applicable | Justification | Risks | Status | Evidence | Owner |
|---|---|---|---|---|---|---|---|
| 8.1 | User endpoint devices | Yes | Laptop theft or loss is a Medium risk; encryption, MDM and EDR are the treatment. | R-002 | Implemented | EV-18, EV-19 | IT Lead |
| 8.2 | Privileged access rights | Yes | Production admin access is the highest-impact access. 6 engineers still hold standing AWS admin rights. | R-001, R-003, R-004 | Partially implemented | EV-09 | Head of Security |
| 8.3 | Information access restriction | Yes | Customer datasets are separated per tenant and support access to them is time-boxed. | R-001, R-004 | Implemented | EV-09 | CTO |
| 8.4 | Access to source code | Yes | Source code includes the infrastructure definitions. Write access is limited and branch-protected. | R-003, R-004 | Implemented | EV-26 | CTO |
| 8.5 | Secure authentication | Yes | SSO with phishing-resistant MFA for all staff, including AWS console access. | R-001 | Implemented | EV-08 | IT Lead |
| 8.6 | Capacity management | Yes | Auto Scaling and quotas keep the API available as customer load grows. | R-006 | Implemented | EV-21 | Platform Lead |
| 8.7 | Protection against malware | Yes | EDR on all laptops; uploaded files scanned before processing. | R-002, R-004 | Implemented | EV-19 | IT Lead |
| 8.8 | Management of technical vulnerabilities | Yes | Scans run weekly, but 7 high findings in container images are past their 30-day target. | R-001, R-003 | Partially implemented | EV-20 | Platform Lead |
| 8.9 | Configuration management | Yes | Cloud misconfiguration is the only Critical risk. Infrastructure is in Terraform; drift detection not yet enabled. | R-003 | Partially implemented | EV-21 | Platform Lead |
| 8.10 | Information deletion | Yes | Customer data must be deleted at contract end. Process is manual and not yet verified. | R-001 | Partially implemented | EV-15 | CTO |
| 8.11 | Data masking | Yes | Engineers debug with production samples; masked test datasets planned for month 3. | R-001, R-004 | Planned | EV-26 | CTO |
| 8.12 | Data leakage prevention | Yes | No DLP for laptops or Google Workspace yet; tool selection under way. | R-001, R-004 | Planned | EV-18 | Head of Security |
| 8.13 | Information backup | Yes | Daily AWS Backup with cross-account copies; restore tested quarterly. | R-006 | Implemented | EV-22 | Platform Lead |
| 8.14 | Redundancy of information processing facilities | Yes | Multi-AZ in eu-west-1, but no second region. Gap accepted until month 6 review. | R-005, R-006 | Partially implemented | EV-14 | Platform Lead |
| 8.15 | Logging | Yes | CloudTrail, VPC flow logs and app logs centralized and kept 12 months. | R-001, R-003, R-004 | Implemented | EV-23 | Platform Lead |
| 8.16 | Monitoring activities | Yes | GuardDuty and Security Hub alert, but no one is on call for alerts outside working hours. | R-001, R-003, R-004 | Partially implemented | EV-24 | Head of Security |
| 8.17 | Clock synchronization | Yes | AWS Time Sync keeps log timestamps consistent for investigations. | R-004 | Implemented | EV-21 | Platform Lead |
| 8.18 | Use of privileged utility programs | Yes | Direct database consoles and break-glass roles limited to 2 people and logged. | R-004 | Implemented | EV-09 | Platform Lead |
| 8.19 | Installation of software on operational systems | Yes | Production runs only container images built by the CI pipeline. | R-003 | Implemented | EV-26, EV-28 | Platform Lead |
| 8.20 | Networks security | Yes | VPC design, security groups and WAF protect the API. | R-001, R-003 | Implemented | EV-29 | Platform Lead |
| 8.21 | Security of network services | Yes | AWS network services configured to the baseline; TLS enforced on all endpoints. | R-003, R-005 | Implemented | EV-29 | Platform Lead |
| 8.22 | Segregation of networks | Yes | Separate VPCs and accounts for prod, staging and dev. | R-001, R-003 | Implemented | EV-29 | Platform Lead |
| 8.23 | Web filtering | Yes | DNS filtering on laptops planned to cut malware and phishing risk for remote staff. | R-002 | Planned | EV-18 | IT Lead |
| 8.24 | Use of cryptography | Yes | All customer data encrypted at rest with AWS KMS and in transit with TLS 1.2+. We don't generate our own keys, but key policy and rotation are still ours to manage. | R-001, R-005 | Implemented | EV-25 | Platform Lead |
| 8.25 | Secure development life cycle | Yes | SDLC policy written; threat modelling not yet routine. | R-001, R-003 | Partially implemented | EV-26 | CTO |
| 8.26 | Application security requirements | Yes | API authentication, tenant isolation and rate limits are written requirements. | R-001 | Implemented | EV-26 | CTO |
| 8.27 | Secure system architecture and engineering principles | Yes | Principles agreed; Terraform guardrail modules cover 60% of services. | R-001, R-003 | Partially implemented | EV-29 | CTO |
| 8.28 | Secure coding | Yes | Static analysis and secret scanning run on every pull request. | R-001, R-003 | Implemented | EV-26 | CTO |
| 8.29 | Security testing in development and acceptance | Yes | CI security tests plus an annual third-party penetration test. | R-001, R-003 | Implemented | EV-26, EV-27 | CTO |
| 8.30 | Outsourced development | **No** | EXCLUDED. All development is done by employees; no development suppliers in the supplier register. | — | Not applicable | EV-11, EV-16 | CTO |
| 8.31 | Separation of development, test and production environments | Yes | Separate AWS accounts per environment under AWS Organizations. | R-001, R-003 | Implemented | EV-21 | Platform Lead |
| 8.32 | Change management | Yes | Every production change goes through a reviewed pull request and pipeline. | R-003 | Implemented | EV-28 | CTO |
| 8.33 | Test information | Yes | Policy bans raw customer data in test, but engineers still use production samples (see 8.11). | R-001 | Partially implemented | EV-26 | CTO |
| 8.34 | Protection of information systems during audit testing | Yes | Pen tests and audits run under agreed rules of engagement and AWS testing policy. | R-005 | Implemented | EV-27 | Head of Security |
