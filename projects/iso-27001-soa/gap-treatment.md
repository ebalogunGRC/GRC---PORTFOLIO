# Controls not yet fully implemented

[← Project README](README.md) · [Live dashboard](https://ebalogungrc.github.io/GRC---PORTFOLIO/projects/iso-27001-soa/) · [CSV](../../downloads/06-statement-of-applicability.csv)

54 applicable controls are partly in place or only planned. These must be closed or accepted before a Stage 2 certification audit.

| Control | Name | Status | What is missing | Owner | Risks |
|---|---|---|---|---|---|
| 5.1 | Policies for information security | Partially implemented | ISP-01 Information Security Policy; policy register | CISO | — |
| 5.7 | Threat intelligence | Partially implemented | CISA KEV feed in the VM process; no formal intelligence reporting yet | SOC Manager | — |
| 5.8 | Information security in project management | Partially implemented | Security review gate in the project template; used inconsistently | CTO | — |
| 5.9 | Inventory of information and other associated assets | Partially implemented | CMDB export; AWS Config inventory. Kiosks and shadow SaaS missing | IT Operations Manager | R-12 |
| 5.10 | Acceptable use of information and other associated assets | Partially implemented | AUP-01 Acceptable Use Policy; no AI acceptable-use rules yet | Compliance Director | R-21 |
| 5.12 | Classification of information | Partially implemented | DC-01 Data Classification Standard; labels not applied in SharePoint | Privacy Officer | R-21 |
| 5.13 | Labelling of information | Planned | Microsoft Purview sensitivity labels scheduled for Q2 2027 | Privacy Officer | — |
| 5.14 | Information transfer | Partially implemented | Encrypted email policy; SFTP standard. Clinic endpoint still allows TLS 1.0 | Privacy Officer | R-06, R-15 |
| 5.15 | Access control | Partially implemented | AC-01 Access Control Policy; ITGC-03 test results | IAM Manager | R-01 |
| 5.16 | Identity management | Partially implemented | Entra ID lifecycle workflows. Service accounts without owners found | IAM Manager | — |
| 5.17 | Authentication information | Partially implemented | Password standard; AWS Secrets Manager rollout in progress | AppSec Lead | R-11 |
| 5.18 | Access rights | Partially implemented | Quarterly access review records; ITGC-01 and ITGC-02 exceptions | IAM Manager | R-08, R-14 |
| 5.19 | Information security in supplier relationships | Partially implemented | TPRM-01 Third-Party Risk Standard; vendor tiering | Vendor Risk Manager | R-05 |
| 5.20 | Addressing information security within supplier agreements | Partially implemented | Contract clause library; one PHI vendor found without a BAA | Vendor Risk Manager | R-05 |
| 5.21 | Managing information security in the ICT supply chain | Planned | Software composition analysis selected; rollout Q1 2027 | AppSec Lead | R-24 |
| 5.22 | Monitoring, review and change management of supplier services | Partially implemented | Review calendar by tier; SOC report review notes | Vendor Risk Manager | R-05 |
| 5.23 | Information security for use of cloud services | Partially implemented | Cloud Security Standard; AWS and Microsoft responsibility matrices | Cloud Platform Lead | — |
| 5.24 | Information security incident management planning and preparation | Partially implemented | IR-01 Incident Response Plan; MSSP runbooks. Third-party roles not exercised | SOC Manager | — |
| 5.26 | Response to information security incidents | Partially implemented | Playbooks for phishing and malware; ransomware playbook not yet approved | SOC Manager | — |
| 5.27 | Learning from information security incidents | Partially implemented | Post-incident review template; reviews not tracked to closure | SOC Manager | — |
| 5.28 | Collection of evidence | Partially implemented | Evidence handling section in IR-01; MSSP forensics retainer | SOC Manager | — |
| 5.29 | Information security during disruption | Partially implemented | BCP security annex; backups not yet isolated from production | BCDR Manager | R-02 |
| 5.30 | ICT readiness for business continuity | Partially implemented | Restore test results; EHR hub restore took 31 hours against a 4-hour RTO | BCDR Manager | R-13, R-16 |
| 5.34 | Privacy and protection of PII | Partially implemented | Privacy program; data flow maps incomplete | Privacy Officer | — |
| 5.35 | Independent review of information security | Partially implemented | SOC 2 report; internal ITGC audit. Evidence gaps risk a qualified opinion | Compliance Director | R-22 |
| 5.36 | Compliance with policies, rules and standards for information security | Partially implemented | Quarterly control self-assessments; not yet in every department | Compliance Director | R-22 |
| 5.37 | Documented operating procedures | Partially implemented | Runbook library in Confluence; restore runbook out of date | IT Operations Manager | — |
| 6.1 | Screening | Partially implemented | HR screening records for employees; contractor attestation missing (TechAssist) | HR Director | — |
| 6.5 | Responsibilities after termination or change of employment | Partially implemented | Exit interview form; mover access not reviewed | HR Director | R-14 |
| 7.9 | Security of assets off-premises | Partially implemented | Intune encryption report; 41 laptops out of compliance for more than 30 days | IT Operations Manager | R-10 |
| 7.10 | Storage media | Partially implemented | USB block policy for most staff; exceptions not reviewed | IT Operations Manager | — |
| 8.1 | User endpoint devices | Partially implemented | Intune compliance report; clinic kiosks missing EDR | IT Operations Manager | R-10, R-18 |
| 8.2 | Privileged access rights | Partially implemented | PIM rollout plan; quarterly privileged access review exceptions | IAM Manager | R-01 |
| 8.3 | Information access restriction | Partially implemented | IAM Access Analyzer findings; role redesign tickets | Cloud Platform Lead | R-03, R-08 |
| 8.5 | Secure authentication | Partially implemented | Conditional Access policies; FIDO2 rollout plan | IAM Manager | R-01, R-06 |
| 8.7 | Protection against malware | Partially implemented | EDR coverage report (kiosks missing); email filtering | SOC Manager | R-02, R-18 |
| 8.8 | Management of technical vulnerabilities | Partially implemented | POA&M; weekly scan reports | IT Operations Manager | R-04, R-12, R-19 |
| 8.9 | Configuration management | Partially implemented | CIS benchmark baselines; AWS Config rules (partial coverage) | Cloud Platform Lead | R-04, R-09 |
| 8.10 | Information deletion | Partially implemented | Retention schedule; deletion not automated for S3 exports | Privacy Officer | — |
| 8.11 | Data masking | Planned | Masked test data set planned for Q2 2027 | Engineering Director | — |
| 8.12 | Data leakage prevention | Planned | Purview DLP policies in pilot | Privacy Officer | R-15 |
| 8.13 | Information backup | Partially implemented | AWS Backup reports; backup failures not fixed within SLA | BCDR Manager | R-02 |
| 8.14 | Redundancy of information processing facilities | Partially implemented | Multi-AZ design records; EHR hub is single-AZ | Cloud Platform Lead | R-13 |
| 8.15 | Logging | Partially implemented | SIEM source list; log retention settings | SOC Manager | R-03, R-07 |
| 8.16 | Monitoring activities | Partially implemented | MSSP monitoring scope; no user behaviour analytics | SOC Manager | R-07 |
| 8.20 | Networks security | Partially implemented | Firewall rules; any-to-any vendor tunnel under remediation | Cloud Platform Lead | R-23 |
| 8.21 | Security of network services | Partially implemented | Service hardening standard; weak ciphers on LDAP | IT Operations Manager | — |
| 8.23 | Web filtering | Partially implemented | Secure web gateway on managed devices; AI category not blocked | SOC Manager | — |
| 8.24 | Use of cryptography | Partially implemented | Crypto standard; KMS key policies. TLS 1.0 still on one endpoint | Cloud Platform Lead | — |
| 8.25 | Secure development life cycle | Partially implemented | SDLC standard; threat modelling not yet routine | AppSec Lead | — |
| 8.27 | Secure system architecture and engineering principles | Partially implemented | Architecture review board minutes; guardrail templates in progress | CTO | R-09 |
| 8.28 | Secure coding | Partially implemented | Secure coding guide; secret scanning not yet enabled on every repository | AppSec Lead | R-11, R-24 |
| 8.32 | Change management | Partially implemented | Change tickets; ITGC-05 exceptions | Engineering Director | R-20 |
| 8.33 | Test information | Partially implemented | Test data rule in SDLC standard; masking tool not yet deployed | Engineering Director | — |
