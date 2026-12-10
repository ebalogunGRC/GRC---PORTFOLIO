"""Project 09 — System Security Plan for the NovaCare Patient Services Platform.
Structure follows NIST SP 800-18 Rev. 1; controls from NIST SP 800-53 Rev. 5 (Moderate baseline, selected controls).
Implementation status reflects findings from the other eight workstreams as of Oct 31, 2026."""

SYSTEM = {
    "name": "NovaCare Patient Services Platform",
    "abbr": "NPSP",
    "version": "1.0",
    "date": "October 31, 2026",
    "next_review": "October 2027, or after any significant change",
    "status": "Operational",
    "purpose": (
        "NPSP is the system NovaCare uses to deliver its services to partner clinics and patients. It runs the patient "
        "portal and telehealth app, the EHR integration hub that exchanges HL7 and FHIR messages with 45 partner clinics, "
        "and the claims-processing service. It stores, processes and transmits protected health information (PHI) for "
        "about 1.4 million patients."
    ),
    "boundary": (
        "In scope: the six production AWS accounts in us-west-2, the Entra ID tenant used for workforce and patient sign-in, "
        "the GitHub Actions deployment pipeline, the claims batch scheduler hosts in the corporate data room, and the "
        "fax-to-EHR gateway. Out of scope: corporate Microsoft 365 collaboration, which is covered by its own plan, and "
        "partner clinic systems, which connect under interconnection agreements."
    ),
}

ROLES = [
    ("System Owner", "CTO", "Accountable for NPSP operations, budget and remediation"),
    ("Authorizing Official", "Chief Operating Officer", "Accepts residual risk and approves operation"),
    ("Information System Security Officer", "Compliance Director", "Maintains this plan and tracks POA&M items"),
    ("Security Program Lead", "CISO", "Sets security policy and risk appetite"),
    ("Privacy Officer", "Privacy Officer", "HIPAA privacy, breach assessment and PHI use"),
    ("Technical Lead", "Cloud Platform Lead", "Implements and operates AWS controls"),
]

# FIPS 199 categorization per information type (C, I, A)
INFO_TYPES = [
    ("Patient health records (PHI)", "Moderate", "Moderate", "Moderate",
     "Unauthorized disclosure would cause serious harm to patients and trigger HIPAA breach notification."),
    ("Lab results and referrals (HL7/FHIR)", "Moderate", "Moderate", "Moderate",
     "Altered or delayed results could affect care decisions at partner clinics."),
    ("Claims and billing data", "Moderate", "Moderate", "Low",
     "Disclosure harms patients; delays are recoverable within the 72-hour tolerance set in the BIA."),
    ("Workforce identity and credentials", "Moderate", "Moderate", "Moderate",
     "Compromise would give access to every PHI system."),
    ("Security and audit logs", "Low", "Moderate", "Low",
     "Logs must be trustworthy for investigations; limited harm if disclosed."),
]

ENVIRONMENT = [
    ("Hosting", "AWS, 6 accounts in us-west-2 under AWS Organizations; multi-AZ for databases"),
    ("Front end", "Amazon CloudFront and Application Load Balancers with AWS WAF"),
    ("Compute", "Containerized services (patient portal, telehealth API, claims API)"),
    ("Data stores", "5 Amazon RDS for PostgreSQL databases and 11 S3 buckets holding PHI; Amazon MQ for HL7/FHIR messaging"),
    ("Identity", "Microsoft Entra ID for workforce SSO and MFA; Entra External ID for patient sign-in"),
    ("Encryption", "AWS KMS customer-managed keys for data at rest; TLS 1.2 or higher in transit"),
    ("Monitoring", "AWS CloudTrail organization trail, Amazon GuardDuty, SIEM operated by Brightwire MSSP"),
    ("Backup", "AWS Backup with daily snapshots (currently in the production account; see CP-9)"),
    ("Deployment", "GitHub Actions pipeline with required peer review on 14 production repositories"),
    ("On-premises", "7 Windows Server 2012 R2 claims scheduler hosts (isolated VLAN, migration planned) and a legacy fax-to-EHR gateway (replacement in progress)"),
    ("Endpoints", "About 1,050 Intune-managed laptops and workstations; BitLocker enforced"),
]

# name, organization, connection type, data, agreement, date, FIPS 199, status, related
INTERCONNECTIONS = [
    ("EHR integration exchange", "Clinilink Systems (fictional)", "Site-to-site IPsec VPN", "PHI: HL7 v2 and FHIR messages",
     "ISA + BAA", "2025-03-14", "Moderate", "Active, with conditions", "TPR-02"),
    ("Claims submission", "ClaimBridge clearinghouse (fictional)", "SFTP over SSH, outbound", "PHI: claims files (X12 837)",
     "ISA + BAA", "2024-11-02", "Moderate", "Active", "BIA-03"),
    ("Security monitoring", "Brightwire MSSP (fictional)", "HTTPS log forwarding, outbound", "Security logs (may contain PHI)",
     "Service agreement + BAA", "2025-06-30", "Moderate", "Active", "TPR-08"),
    ("Clinical note transcription", "Scribewell AI (fictional)", "HTTPS API, outbound", "PHI: visit audio and transcripts",
     "Contract + BAA (amendment pending)", "2026-08-15", "Moderate", "Active, with conditions", "TPR-07, AI-04"),
    ("Workforce identity", "Microsoft Entra ID", "SAML / OpenID Connect", "Identity attributes and sign-in events",
     "Microsoft Online Services Terms + BAA", "2024-01-10", "Moderate", "Active", "TPR-03"),
]

# service, port, protocol, direction, purpose / control
PORTS = [
    ("HTTPS", "443", "TCP", "Inbound from internet", "Patient portal, telehealth and clinic access through CloudFront and WAF"),
    ("HTTP", "80", "TCP", "Inbound from internet", "Redirect to HTTPS only; no content served"),
    ("PostgreSQL", "5432", "TCP", "Internal only", "Application tier to RDS; TLS required, security groups limit sources to app subnets"),
    ("AMQPS", "5671", "TCP", "Internal only", "Application tier to Amazon MQ for HL7/FHIR message queues"),
    ("IPsec (IKE / NAT-T)", "500, 4500", "UDP", "Site-to-site", "VPN tunnel to Clinilink; being restricted to two FHIR endpoints"),
    ("SFTP", "22", "TCP", "Outbound only", "Claims file transfer to the clearinghouse"),
    ("SSH", "22", "TCP", "Inbound to bastions", "Administrative access; bastions being retired in favour of AWS Systems Manager Session Manager"),
    ("RDP", "3389", "TCP", "Not permitted", "Blocked at all boundaries; administration uses Session Manager"),
]

# control id, family, name, status, responsibility, implementation statement, related records
C = [
 ("AC-2","Access Control","Account Management","Partially implemented","NovaCare",
  "Entra ID is the authoritative identity source. New access requires an owner-approved ticket. Leaver accounts are disabled from an HR ticket, but 9 SaaS applications outside SSO are deprovisioned by hand, and 23 service accounts have no owner. SCIM provisioning from the HR system is planned for January 2027.",
  "ITGC-01, ITGC-12, CIA-06"),
 ("AC-2(12)","Access Control","Account Monitoring for Atypical Usage","Planned","NovaCare",
  "A weekly report of unusual patient-record access in the support console, reviewed by the Privacy Officer, is planned. Record views are logged today but not reviewed.",
  "R-08, CSF DE.CM-03"),
 ("AC-3","Access Control","Access Enforcement","Partially implemented","Shared",
  "IAM policies and security groups enforce access to AWS resources. Six roles still grant rds:* and s3:* on PHI resources and are being replaced with resource-scoped policies.",
  "CIA-08, R-03"),
 ("AC-6","Access Control","Least Privilege","Partially implemented","NovaCare",
  "Administrative accounts are separate from daily accounts. All 38 privileged Entra roles are permanently assigned; moving them to Privileged Identity Management with approval and 2-hour activation is in progress.",
  "CIA-02, ITGC-02, R-01"),
 ("AC-11","Access Control","Device Lock","Implemented","NovaCare",
  "Intune policy locks workstations after 10 minutes of inactivity. Patient portal and clinic sessions expire after 15 minutes idle and require re-authentication.",
  ""),
 ("AC-17","Access Control","Remote Access","Partially implemented","NovaCare",
  "Remote workforce access goes through Entra ID Conditional Access with MFA. Legacy authentication is still allowed for 3 shared mailboxes; the exclusion is being removed.",
  "CIA-04, ITGC-04"),
 ("AT-2","Awareness and Training","Literacy Training and Awareness","Implemented","NovaCare",
  "All workforce members complete annual security and HIPAA training (97% completion). Monthly phishing simulations reduced the click rate from 14% to 6%. Access is suspended for anyone overdue by 30 days.",
  "ITGC-14"),
 ("AU-2","Audit and Accountability","Event Logging","Implemented","Shared",
  "The CloudTrail organization trail covers all accounts and regions with log file validation. Entra sign-in and audit logs, RDS logs and application access logs are captured for PHI systems.",
  "CIA-09"),
 ("AU-6","Audit and Accountability","Audit Record Review, Analysis, and Reporting","Partially implemented","Shared",
  "Brightwire MSSP reviews EDR alerts 24/7. The SIEM receives 23 of the 37 required log sources; cloud data events and identity risk signals are being onboarded.",
  "R-07, CSF DE.AE-03"),
 ("AU-11","Audit and Accountability","Audit Record Retention","Implemented","NovaCare",
  "Security logs are retained for 400 days in the SIEM. HIPAA's six-year retention requirement applies to policies, risk analyses and other required documentation, which are kept for six years in the compliance repository.",
  "ITGC-11"),
 ("CA-7","Assessment, Authorization, and Monitoring","Continuous Monitoring","Partially implemented","NovaCare",
  "AWS Config, GuardDuty and weekly vulnerability scans feed monthly risk reporting. Config rules run in report-only mode, and GuardDuty findings route to an engineering channel rather than the SOC.",
  "CIA-12, CSF GV.OV-01"),
 ("CM-2","Configuration Management","Baseline Configuration","Partially implemented","NovaCare",
  "CIS baselines are applied to Windows servers. CIS AWS Foundations v3.0.0 is being adopted as the account baseline with AWS Config conformance packs.",
  "CSF PR.PS-01, CIA-10"),
 ("CM-3","Configuration Management","Configuration Change Control","Implemented","NovaCare",
  "Every production deployment requires an approved change ticket and a peer review. The administrator bypass on branch protection was removed on October 20, 2026; emergency changes need retrospective approval within 2 business days.",
  "ITGC-05, ITGC-06"),
 ("CP-2","Contingency Planning","Contingency Plan","Partially implemented","NovaCare",
  "Recovery targets are agreed for 10 services in the business impact analysis. The restore sequence and degraded-mode procedures are still being written.",
  "BIA program, CSF RC.RP-02"),
 ("CP-9","Contingency Planning","System Backup","Partially implemented","Shared",
  "AWS Backup takes daily encrypted snapshots of PHI databases. Backups are stored in the production account without immutability; moving them to an isolated vault account with Vault Lock is planned for March 2027.",
  "R-02, ITGC-08, CSF RC.RP-03"),
 ("CP-10","Contingency Planning","System Recovery and Reconstitution","Partially implemented","NovaCare",
  "The patient portal and identity services met their recovery targets in 2026 tests. The EHR integration hub took 31 hours against a 4-hour RTO, and claims processing has never been restore-tested.",
  "BIA-02, BIA-03, ITGC-09"),
 ("IA-2","Identification and Authentication","Identification and Authentication (Organizational Users)","Partially implemented","NovaCare",
  "MFA is enforced for every workforce user through Entra ID. 14 of 38 privileged users rely on push notifications; phishing-resistant MFA (FIDO2) for all privileged roles is due January 2027.",
  "CIA-01, R-01"),
 ("IA-5","Identification and Authentication","Authenticator Management","Partially implemented","NovaCare",
  "Workforce passwords follow the authentication standard. A secrets scan found 11 credentials in code; all are being rotated into AWS Secrets Manager, and CI runners are moving from static keys to short-lived OIDC credentials.",
  "R-11, VM-06, CIA-14"),
 ("IR-4","Incident Response","Incident Handling","Partially implemented","Shared",
  "The incident response plan and severity matrix are approved, and EDR isolation is used routinely. Playbooks for compromised cloud identities and a closure verification step are being added.",
  "CSF RS.MI-01, CSF RS.AN-03"),
 ("PE-3","Physical and Environmental Protection","Physical Access Control","Inherited","AWS",
  "Production runs in AWS data centers. Physical access controls are inherited from AWS and verified through its SOC 2 Type II report. The corporate data room hosting the claims scheduler uses badge access.",
  "TPR-01"),
 ("PE-6","Physical and Environmental Protection","Monitoring Physical Access","Inherited","AWS",
  "Monitoring of physical access to AWS facilities is inherited from AWS and covered by its SOC 2 Type II report.",
  "TPR-01"),
 ("PL-2","Planning","System Security and Privacy Plans","Implemented","NovaCare",
  "This plan is reviewed annually and after any significant change, maintained by the ISSO and approved by the Authorizing Official.",
  ""),
 ("PS-4","Personnel Security","Personnel Termination","Partially implemented","NovaCare",
  "HR notifies IT of terminations through a ticket. In a sample of 25 leavers, 3 accounts stayed active 6 to 14 business days because late HR entries did not create a ticket.",
  "ITGC-01, R-14"),
 ("RA-3","Risk Assessment","Risk Assessment","Implemented","NovaCare",
  "An enterprise risk assessment using NIST SP 800-30 was completed in FY2026 and serves as the HIPAA risk analysis of record. It is refreshed annually and after major system changes.",
  "R-25, R program"),
 ("RA-5","Risk Assessment","Vulnerability Monitoring and Scanning","Partially implemented","NovaCare",
  "Authenticated scans run weekly on servers and cloud assets. Remediation SLAs are Critical 15 days, High 30, Moderate 90, Low 180. Eight POA&M items are past SLA, including three Criticals with compensating controls.",
  "VM program, R-04"),
 ("SA-9","System and Services Acquisition","External System Services","Partially implemented","NovaCare",
  "Vendors are tiered and reviewed against SOC 2 or equivalent evidence. One support tool holding PHI has no business associate agreement; renewal is blocked until one is signed.",
  "TPR program, TPR-06"),
 ("SC-7","System and Communications Protection","Boundary Protection","Partially implemented","Shared",
  "Public traffic enters only through CloudFront and WAF; data tiers sit in private subnets. The Clinilink VPN currently allows any-to-any traffic into the hub subnet and is being restricted, and S3 Block Public Access is not yet enforced in 2 of 6 accounts.",
  "TPR-02, CIA-10"),
 ("SC-8","System and Communications Protection","Transmission Confidentiality and Integrity","Implemented","Shared",
  "All external connections use TLS 1.2 or higher, IPsec or SSH. TLS 1.0 and 1.1 were disabled on the clinic file-transfer endpoint in August 2026.",
  "VM-04"),
 ("SC-13","System and Communications Protection","Cryptographic Protection","Implemented","Shared",
  "Encryption uses FIPS 140-validated modules, including AWS KMS hardware security modules. Key rotation is enabled for all customer-managed keys.",
  "CIA-13"),
 ("SC-28","System and Communications Protection","Protection of Information at Rest","Implemented","Shared",
  "All 5 PHI databases and 11 PHI buckets are encrypted with customer-managed KMS keys. Laptops use BitLocker; non-compliant devices are being blocked through Conditional Access.",
  "CIA-13, R-10"),
 ("SI-2","System and Information Integrity","Flaw Remediation","Partially implemented","NovaCare",
  "Patches follow the vulnerability management standard. In two sampled months, 14 to 19% of critical findings exceeded the 15-day SLA, and 7 hosts run an unsupported operating system under a time-bound exception.",
  "ITGC-10, VM-05"),
 ("SI-4","System and Information Integrity","System Monitoring","Partially implemented","Shared",
  "EDR covers 93% of endpoints and GuardDuty is enabled in every account. EDR is being extended to 74 kiosk devices, and VPC Flow Logs are being sent to the SIEM.",
  "CIA-12, VM-09, CSF DE.CM-01"),
 ("PM-9","Program Management","Risk Management Strategy","Partially implemented","NovaCare",
  "Risk is scored and tracked in the enterprise register with named owners. The risk appetite statement (residual 9 or below) is drafted and awaiting audit committee approval.",
  "CSF GV.RM-01"),
]

CONTROLS = []
for c in C:
    (cid, fam, name, status, resp, impl, links) = c
    CONTROLS.append(dict(id=cid, family=fam, name=name, status=status, resp=resp, impl=impl, links=links,
                         fcode=cid.split("-")[0]))
