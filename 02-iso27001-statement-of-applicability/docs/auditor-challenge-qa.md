# Auditor challenge preparation

Questions an ISO 27001 auditor is likely to ask, with prepared answers.

## Challenges to the overall SoA

**Q: "You exclude most of Theme 7 but keep five physical controls. Isn't that inconsistent?"**  
A: No. We exclude controls that protect premises, because we have none. We keep controls that protect physical assets, because we have 85 laptops in homes: 7.7, 7.9, 7.10, 7.13 and 7.14.

**Q: "How do I know 'Implemented' is true?"**  
A: Each Implemented control has an evidence reference in the [evidence index](evidence-index.md) that we can produce on the day. Where we could not, we marked it Partially implemented or Planned (24 and 5 controls).

**Q: "Your only Critical risk is cloud misconfiguration. Is it fully treated?"**  
A: Not yet. 8.9 Configuration management is partial because Terraform drift detection is not enabled. It is dated in the treatment plan and tracked in the [traceability matrix](risk-traceability-matrix.md).

**Q: "AWS does a lot for you. Where does their responsibility end?"**  
A: AWS secures the data centers and hardware. We own identity, network rules, encryption keys, configuration and data. That split is in 5.23 and verified through AWS's SOC 2 report under 5.19.

## Challenges to each exclusion

### 7.1 Physical security perimeters
**Q: "What about the AWS data centers? Aren't they your perimeter?"**  
A: They are AWS's perimeter, not ours. We cannot enter or change them. We rely on them through 5.19 and 5.23 and check AWS's SOC 2 Type II report every year (EV-11).

**Q: "Your staff work from home. Isn't the home office a perimeter?"**  
A: No. Homes are not company facilities and we cannot secure them. We protect the device instead: encrypted, managed laptops (8.1, 7.9) and no customer data stored locally.

### 7.2 Physical entry
**Q: "How do you control who gets into your systems if there's no front door?"**  
A: Every login goes through Okta with phishing-resistant MFA. That is our entry point, and it is covered by 5.15, 5.16 and 8.5.

**Q: "What about visitors to a co-working space?"**  
A: We do not use co-working spaces for company work. If we start, this exclusion is reassessed (see triggers).

### 7.3 Securing offices, rooms and facilities
**Q: "What about the meeting spaces you rent for company events?"**  
A: They hold no company equipment or data between sessions. Laptops stay with their users and data stays in AWS.

**Q: "How do you prove there are no offices?"**  
A: The company is registered at a registered-agent address, the HR policy is remote-first, and finance records show no rent or facilities costs (EV-30).

### 7.4 Physical security monitoring
**Q: "How would you know if someone tampered with hardware holding your data?"**  
A: We do not own that hardware. AWS monitors its data centers and reports on it in its SOC 2 Type II, which we review. Logically, we monitor our AWS accounts with GuardDuty (8.16).

### 7.5 Protecting against physical and environmental threats
**Q: "Environmental threats still exist. Why is this not applicable?"**  
A: The threats exist, but not to facilities we control. For hosting, AWS carries the control and we verify it (5.19). For our own exposure, losing a region, we use 5.30 and 8.14.

**Q: "What if an employee's home floods?"**  
A: The laptop is a replaceable device with no unique data on it. Everything lives in AWS and Google Workspace, so the impact is one person's downtime, not data loss.

### 7.6 Working in secure areas
**Q: "Where do engineers do sensitive production work?"**  
A: From their managed laptops through privileged roles that are approved, time-limited and logged. The control point is the role, not a room (8.2).

### 7.8 Equipment siting and protection
**Q: "Aren't laptops equipment?"**  
A: Yes, and they are covered, but by 7.9 and 8.1, which are written for portable devices. 7.8 is for fixed equipment, which we do not have.

### 7.11 Supporting utilities
**Q: "What happens if an engineer loses power during an incident?"**  
A: Incident response has a named backup for every role, and the on-call rotation covers two people (5.24). One home outage does not affect the service.

### 7.12 Cabling security
**Q: "Isn't the internet connection at home a form of cabling?"**  
A: It is a network we do not own. That is why we treat every network as untrusted and encrypt everything in transit (8.24).

**Q: "Would you need this control if you opened an office?"**  
A: Only if we installed cabling. It is listed as a re-evaluation trigger.

### 8.30 Outsourced development
**Q: "Do you use any freelancers or contractors for code?"**  
A: No. The supplier register (EV-11) and HR records (EV-16) show none. If that changes, this control comes back into scope before the work starts.

**Q: "Isn't open-source software a kind of outsourced development?"**  
A: No. ISO 27002 treats it as supply chain. We cover it under 5.21 with dependency scanning.
