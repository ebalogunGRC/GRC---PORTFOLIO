# Segmentation gap analysis

[← Project README](../README.md)

7 findings where the segmentation design does not hold up. PCI DSS references are to v4.0.1.

| # | Finding | Rating | Claim it breaks |
|---|---|---|---|
| F1 | Web tier and load balancer handle PANs but sit outside the "CDE" | **High** | 1 |
| F2 | CDE trusts corporate Active Directory | **High** | 1, 2 |
| F3 | Backups of card data are stored in the management zone | **High** | 1 |
| F4 | Jump host control is unproven | Medium | 3 |
| F5 | Logs may carry PANs to a SIEM outside the CDE | Medium | 1, 4 |
| F6 | WSUS can push code to every CDE server | Medium | 2 |
| F7 | Segmentation has never been penetration tested | Medium | 1 |

---

## F1 · Web tier and load balancer handle PANs but sit outside the "CDE"
**Current state:** Customers type card numbers into a page served by 3 DMZ web servers behind a load balancer. The web servers pass the PAN to the payment app.  
**Segmentation claim:** The CDE is 10.3.0.0/24 only.  
**Reality:** Anything that transmits card data is CDE. The load balancer (if it terminates TLS) and all 3 web servers are in scope, and so is the DMZ segment they share.  
**QSA challenge:** "Your web servers receive the card number in the POST request. Why aren't they in your CDE?"  
**Evidence required:** Card form source code and its POST target; load balancer TLS settings; DMZ firewall rules.  
**Recommendation:** Short term, bring the web tier and load balancer into scope and harden them to CDE standard. Long term (best option), move card entry to the processor's hosted payment fields or iframe so PANs never touch MidTech's servers. This removes the web tier from the CDE.

## F2 · CDE trusts corporate Active Directory
**Current state:** CDE servers authenticate against the corporate domain controllers (10.2.1.10-11) and use them for DNS.  
**Segmentation claim:** The CDE is fully segmented from corporate.  
**Reality:** A shared identity system is a trust path straight through the boundary. Every domain admin, and anyone who compromises one, can log into CDE servers. The DCs are security-impacting and in scope (Req 7, 8), and so is everything that can administer them.  
**QSA challenge:** "Who are your domain admins, and how many of them work in the CDE?"  
**Evidence required:** Domain membership of CDE hosts; list of Domain Admins and other privileged groups; GPOs applied to CDE servers.  
**Recommendation:** Build a separate CDE identity domain (or local accounts managed by a PAM tool), with no trust back to corporate. Point CDE DNS and NTP at CDE-only servers.

## F3 · Backups of card data are stored in the management zone
**Current state:** The card database is backed up to 10.4.0.20 in the management zone.  
**Segmentation claim:** The CDE is 10.3.0.0/24.  
**Reality:** A backup of card data is card data. The backup server stores PANs, so it is a CDE system, and so is any storage or offsite copy it sends to.  
**QSA challenge:** "Show me where the card database backups go, who can restore them, and where the encryption keys live."  
**Evidence required:** Backup job configuration; encryption settings (Req 3.5); key management; restore access list; retention schedule (Req 3.2).  
**Recommendation:** Move backup of CDE systems to a dedicated backup target inside the CDE, encrypt with keys held in the HSM, and restrict restore rights to named CDE administrators.

## F4 · Jump host control is unproven
**Current state:** Admins reach the CDE through a jump host (10.2.1.50) that sits in the corporate zone.  
**Segmentation claim:** "Administrative access requires going through the jump host."  
**Reality:** No evidence that (a) MFA is required to reach the jump host, (b) direct RDP/SSH from corporate to the CDE is blocked, or (c) sessions are logged. A jump host in the corporate zone is itself reachable by malware on any workstation.  
**QSA challenge:** "Show me the firewall rule that blocks RDP and SSH to the CDE from everywhere except the jump host, and show me MFA on the jump host."  
**Evidence required:** Full firewall rule export for the CDE interface; MFA configuration for all CDE access (Req 8.4.2); jump host session logs.  
**Recommendation:** Move the jump host into its own management segment, enforce MFA on every login, allow only named admin workstations as sources, record sessions, and remove any direct admin rules.

## F5 · Logs may carry PANs to a SIEM outside the CDE
**Current state:** CDE logs go through a Splunk forwarder to the SIEM in the management zone.  
**Segmentation claim:** "All CDE traffic is logged and monitored."  
**Reality:** Two problems. First, application and web logs often capture full request bodies, so the SIEM may store PANs and be in scope as CDE. Second, "logged" is not "monitored": there is no evidence of daily log review (Req 10.4.1) or alerting on failures of critical controls (Req 10.7.2).  
**QSA challenge:** "Search the SIEM for 16-digit numbers that pass the Luhn check. What do you find?"  
**Evidence required:** A PAN discovery scan of the SIEM and log collector; log masking configuration; daily review records; alert rules.  
**Recommendation:** Mask PANs at the source before forwarding; run a PAN discovery scan on the SIEM; document daily review and alerting. If PANs are found, treat the SIEM as CDE until purged.

## F6 · WSUS can push code to every CDE server
**Current state:** WSUS in the management zone patches CDE systems.  
**Segmentation claim:** "Only authorized systems can communicate with the CDE."  
**Reality:** WSUS is authorized, but it can install software on every CDE server. That makes it security-impacting, and its administrators effectively have admin rights on the CDE.  
**QSA challenge:** "Who can approve and push updates to CDE servers through WSUS?"  
**Evidence required:** WSUS admin list; update approval records; firewall rule limiting WSUS to CDE update ports.  
**Recommendation:** Keep WSUS in scope and harden it to CDE standard, or deploy a dedicated update server for the CDE. Limit approval rights to named CDE admins.

## F7 · Segmentation has never been penetration tested
**Current state:** No segmentation test results are documented.  
**Segmentation claim:** All four claims rely on segmentation working.  
**Reality:** PCI DSS requires penetration testing of segmentation controls to prove that out-of-scope systems cannot reach the CDE. As a service provider (MidTech provides an e-commerce platform to others), the test is required **every 6 months** (Req 11.4.6), not just annually (Req 11.4.5). Without it, the segmentation claim is only an opinion.  
**QSA challenge:** "Show me your last two segmentation penetration test reports."  
**Evidence required:** Test reports covering every segmentation control and method, from each out-of-scope zone.  
**Recommendation:** Commission a segmentation test from every zone (corporate, DMZ, management, guest Wi-Fi if any) toward the CDE. Repeat every 6 months and after any significant change.
