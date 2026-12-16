# Trust relationship matrix

[← Project README](../README.md)

Every connection that crosses the claimed CDE boundary (10.3.0.0/24). "Scope effect" is what the connection does to PCI scope.

| # | Relationship | From → To | Typical ports | Carries card data? | Scope effect | Risk | Evidence needed |
|---|---|---|---|---|---|---|---|
| T1 | Customer card entry | Internet → LB → web servers (DMZ) | 443 | **Yes** | LB and 3 web servers are **CDE** | High | TLS config, page source showing where the card form posts |
| T2 | Web tier to payment API | Web servers → payment app | 443 / app port | **Yes** | Confirms web tier is CDE | High | Firewall rule allowing only web → app on one port |
| T3 | Authentication | CDE servers → AD DCs (corporate) | 88, 389/636, 445 | No | DCs are **security-impacting**; every domain admin can reach the CDE | High | Domain membership of CDE hosts; list of domain admins |
| T4 | DNS | CDE → corporate DCs | 53 | No | DCs security-impacting; DNS can redirect CDE traffic | Medium | DNS server settings on CDE hosts |
| T5 | Time | CDE → corporate DCs / NTP | 123 | No | Security-impacting; wrong time breaks log integrity (Req 10.6) | Low | NTP config; time source hierarchy |
| T6 | Patching | WSUS (mgmt) → CDE | 8530/8531 | No | WSUS is **security-impacting**: it can push code to every CDE server | High | WSUS approvals process; who can approve updates |
| T7 | Backup | Card DB → backup server (mgmt) | Vendor agent ports | **Yes** | Backup server is **CDE** | High | Backup encryption, key location, retention, access list |
| T8 | Logging | CDE log collector → SIEM (mgmt) | 9997 | **Possibly** | SIEM is CDE if any log has a PAN, otherwise connected-to | Medium | Sample of raw logs checked for PANs; masking config |
| T9 | Admin access | Jump host (corporate) → CDE | 3389, 22 | No | Jump host is **security-impacting** | High | MFA config (Req 8.4.2), session recording, jump host hardening |
| T10 | Admin access to the jump host | Admin workstations → jump host | 3389 | No | Workstations that can reach it are connected-to unless MFA and source restrictions stop them | Medium | Firewall rule source list; MFA on jump host login |
| T11 | Direct admin paths | Corporate → CDE, bypassing jump host | 3389, 22, 5985 | No | If any exist, the whole corporate zone could be in scope | **Unknown** | Full firewall rule export for the CDE interface |
| T12 | Outbound from CDE | CDE → internet | 443 | Possibly | Exfiltration path if not restricted (Req 1.3.2) | Medium | Egress rules; proxy logs |

## Summary
- **12 relationships** cross the claimed boundary. **4 carry or may carry card data** (T1, T2, T7, T8).
- **None of the 12 is shown as tested** in the company's documentation.
- The highest-risk relationship is **T3**: the CDE trusts corporate Active Directory. Anyone who controls the domain controls the CDE.
