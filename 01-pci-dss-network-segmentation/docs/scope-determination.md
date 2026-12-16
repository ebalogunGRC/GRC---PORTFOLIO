# PCI DSS scope determination — MidTech Retail Solutions

[← Project README](../README.md)

**Standard:** PCI DSS v4.0.1 · **Entity type:** Service provider (e-commerce platform) · **Prepared by:** Emmanuel Balogun · **Status:** Draft for management and QSA review

## 1. Executive summary

**Scope statement.** MidTech's PCI DSS scope is larger than its documentation states. The cardholder data environment includes the DMZ web tier and load balancer, the 5 systems in 10.3.0.0/24, and the management-zone backup server. Corporate Active Directory, the jump host, WSUS and the SIEM are in scope as connected-to or security-impacting systems.

**Key findings.** The CDE trusts corporate identity services, admin access through the jump host is unproven, backups and possibly logs hold card data outside the claimed boundary, and segmentation has never been tested. See the [gap analysis](segmentation-gap-analysis.md).

**Risk rating: High.** As designed today, a compromise of any domain admin account or of a corporate workstation that can reach the jump host could lead to the card database.

## 2. CDE: systems that store, process or transmit card data

| System | Address | Role | Why in scope |
|---|---|---|---|
| Load balancer | 10.1.0.5 | Transmits | Terminates TLS for the card form (assumption A1) |
| Web servers (3) | 10.1.0.10-12 | Transmit | Receive the PAN from the browser and pass it to the payment app |
| Payment app server | 10.3.0.10 | Processes | Handles authorization |
| Card database | 10.3.0.20 | Stores | Holds encrypted PANs |
| HSM | 10.3.0.30 | Processes | Encrypts and decrypts PANs; holds keys |
| Tokenization service | 10.3.0.40 | Processes | Replaces PANs with tokens |
| Log collector | 10.3.0.50 | Stores (possibly) | Receives app and web logs that may contain PANs |
| Backup server | 10.4.0.20 | Stores | Holds backups of the card database |

## 3. Connected-to systems

| System | Address | Connection | Decision |
|---|---|---|---|
| SIEM (Splunk) | 10.4.0.10 | Receives CDE logs | **In scope.** Becomes CDE if a PAN scan finds card data |
| Admin workstations | 10.2.2.0/24 (admins only) | RDP to the jump host | **In scope** for the named admin workstations, until the jump host enforces MFA and source restrictions |

## 4. Security-impacting systems

| System | Address | Impact on CDE | Decision |
|---|---|---|---|
| AD domain controllers (2) | 10.2.1.10-11 | Authentication, DNS, time for CDE hosts | **In scope** until a separate CDE identity domain exists |
| Jump host | 10.2.1.50 | Admin access path into the CDE | **In scope** |
| WSUS | 10.4.0.30 | Pushes software to CDE servers | **In scope** |
| Perimeter firewall | PA-850 | Enforces all segmentation | **In scope** (Req 1) |

## 5. Out of scope, with justification

| System | Why out of scope | Condition to keep it out |
|---|---|---|
| Corporate file servers (10.2.1.20-22) | No card data and no connection to the CDE | Firewall review confirms no path to the CDE; segmentation test passes |
| General user workstations (10.2.2.0/24, non-admin) | No card data; cannot reach the CDE or the jump host | Jump host allows only named admin sources; segmentation test passes |

> An out-of-scope decision is only valid while segmentation is proven. If the segmentation test fails, the corporate zone comes into scope.

## 6. Segmentation assessment

| Control | In place? | Gap |
|---|---|---|
| Firewall between zones | Yes (one PA-850) | Rule base not reviewed; direct admin paths not ruled out |
| Separate identity for CDE | No | CDE uses corporate AD |
| MFA into the CDE | Not evidenced | Req 8.4.2 |
| Segmentation penetration test | No | Req 11.4.6: every 6 months for service providers |
| PAN masking in logs | Not evidenced | Possible card data in SIEM |
| Backup inside the CDE | No | Backups held in management zone |

**Residual risk after all recommendations:** Medium-Low. The CDE will still depend on one firewall (a single point of failure), on the processor and its hosted fields, and on the discipline of a small admin team with privileged access.

## 7. Recommendations

**Immediate (0–30 days)**
1. Export and review the CDE firewall rules; remove any direct admin paths (F4).
2. Enforce MFA for all access into the CDE, starting with the jump host (F4).
3. Run a PAN discovery scan on the SIEM and log collector; mask PANs at the source (F5).
4. Restrict restore rights on the backup server to named CDE admins (F3).

**Short term (1–6 months)**
5. Commission the first segmentation penetration test from every zone (F7).
6. Move CDE backups to an encrypted target inside the CDE, keys in the HSM (F3).
7. Build a separate CDE identity domain, with CDE-only DNS and NTP (F2).
8. Dedicate an update server to the CDE or harden WSUS to CDE standard (F6).

**Long term (6–12 months)**
9. Move card entry to the processor's hosted payment fields so PANs never reach MidTech's web servers. **This is the single biggest scope reduction** (F1).
10. Confirm scope every 6 months and after any significant change (Req 12.5.2.1).

## Assumptions
| # | Assumption | How to confirm |
|---|---|---|
| A1 | The load balancer terminates TLS | Load balancer configuration |
| A2 | Card data is entered on MidTech's own page, not a processor iframe | Page source of the checkout |
| A3 | CDE servers are joined to the corporate domain | `systeminfo` / domain membership on each host |
| A4 | Backups of the card DB are not encrypted with a CDE-held key | Backup job configuration |
| A5 | No segmentation test has been done | Ask for the last two reports |
