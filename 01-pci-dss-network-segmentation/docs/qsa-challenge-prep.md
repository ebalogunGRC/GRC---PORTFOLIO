# QSA challenge preparation

[← Project README](../README.md)

The questions a Qualified Security Assessor is most likely to ask, the honest answer today, and the evidence to have ready.

| # | QSA question | Honest answer today | Evidence to prepare |
|---|---|---|---|
| 1 | "Walk me through where a card number goes, from browser to storage." | Browser → load balancer → web servers → payment app → HSM, tokenization and card DB; copies in logs and backups. | [Data flow diagram](data-flow.md), app config, code showing where the form posts |
| 2 | "Why are your web servers outside the CDE?" | They shouldn't be. They transmit PANs, so they are in scope until card entry moves to hosted payment fields. | Updated scope document; hosted-fields project plan |
| 3 | "Do CDE servers use corporate AD?" | Yes. The DCs are in scope until a separate CDE identity domain is built. | Domain membership list; privileged group membership |
| 4 | "Show me the rule that stops RDP/SSH into the CDE from anywhere but the jump host." | We need to export and review the rule base to confirm. | Firewall rule export with review sign-off (Req 1.2.7) |
| 5 | "Is MFA required for every access into the CDE?" | Not evidenced yet. | MFA configuration and login logs (Req 8.4.2) |
| 6 | "Where do backups of the card database go?" | To the management-zone backup server, which is therefore CDE. | Backup config, encryption and key location |
| 7 | "Do your logs contain PANs?" | Unknown until we scan the SIEM. | PAN discovery scan results; masking config |
| 8 | "Who reviews CDE logs, and how often?" | No documented daily review. | Review procedure, records, alert rules (Req 10.4.1) |
| 9 | "Show me your last two segmentation penetration tests." | None performed. | Test reports every 6 months (Req 11.4.6, service provider) |
| 10 | "When did you last confirm PCI scope?" | Not documented. | Annual scope confirmation; every 6 months as a service provider (Req 12.5.2, 12.5.2.1) |

## Approach in the room
- **Don't defend what can't be proven.** If the evidence isn't there, say so and show the remediation plan. A QSA trusts a company that knows its gaps more than one that claims everything is fine.
- **Bring the scope decision, not just the diagram.** Every system on the list has a reason for being in or out.
- **Have the owner present.** The network engineer who manages the firewall should answer rule questions directly.
