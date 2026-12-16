# PCI DSS Network Segmentation Review — MidTech Retail Solutions

A review of whether MidTech's network segmentation really reduces PCI DSS scope, or just looks like it does on a diagram. The segmentation claim is treated as a risk claim that has to survive a QSA's questions.

**Author:** Emmanuel Balogun · GRC Analyst · [LinkedIn](https://www.linkedin.com/in/emmanuel-balogun-616a0137a) · [← All projects](../README.md#case-studies)


---

## Results at a glance

| | Documentation says | What the review found |
|---|---|---|
| **CDE size** | 5 systems in 10.3.0.0/24 | **10 CDE systems** plus 6 connected or security-impacting systems and the admin workstations, across all 4 zones |
| **Segmentation** | "Fully segmented from corporate" | CDE trusts corporate Active Directory, DNS and the corporate jump host |
| **Admin access** | "Only through the jump host" | Not proven: no MFA evidence, and no firewall rule review showing direct paths are blocked |
| **Logging** | "All CDE traffic logged and monitored" | Logs flow to a SIEM outside the CDE and may contain PANs; no evidence of daily review |

**Overall: the segmentation claim does not hold as documented.** 7 findings, 3 rated High. The single change that would cut scope the most is moving card entry to the payment processor's hosted fields, so PANs never touch MidTech's web servers.

---

## The scenario

| | |
|---|---|
| **Company** | MidTech Retail Solutions (fictional) |
| **Business** | E-commerce platform provider, about 2.4 million card transactions a year |
| **Goal** | PCI DSS v4.0.1 compliance |
| **Network** | DMZ (10.1.0.0/24), Corporate (10.2.0.0/16), claimed CDE (10.3.0.0/24), Management (10.4.0.0/24), one Palo Alto PA-850 perimeter firewall |

**What the company's documentation claims:**
1. "The CDE is fully segmented from the corporate network."
2. "Only authorized systems can communicate with the CDE."
3. "Administrative access requires going through the jump host."
4. "All CDE traffic is logged and monitored."

---

## How I approached it

1. **Followed the card data, not the diagram.** I traced where a card number (PAN) actually goes, from the customer's browser to storage, logs and backups.
2. **Classified every system** with PCI's scoping categories: CDE (stores, processes or transmits card data), connected-to, security-impacting, or out of scope.
3. **Mapped every trust relationship** that crosses the claimed boundary: authentication, DNS, time, patching, backup, logging and admin access.
4. **Tested each documentation claim** against those relationships and wrote a finding wherever it failed.
5. **Wrote each finding the way a QSA would challenge it**, with the evidence needed to prove or disprove it.
6. **Wrote a scope determination** that states what is in, what is out and why.

> Where the brief gave no detail (for example, whether the load balancer terminates TLS), I wrote down my assumption and the evidence that would confirm it. See [Assumptions](docs/scope-determination.md#assumptions).

---

## Deliverables

| Deliverable | File |
|---|---|
| ✅ Data flow diagram (card data movement) | [docs/data-flow.md](docs/data-flow.md) |
| ✅ Trust relationship matrix | [docs/trust-relationship-matrix.md](docs/trust-relationship-matrix.md) |
| ✅ Segmentation gap analysis (7 findings) | [docs/segmentation-gap-analysis.md](docs/segmentation-gap-analysis.md) |
| ✅ QSA challenge preparation | [docs/qsa-challenge-prep.md](docs/qsa-challenge-prep.md) |
| ✅ Scope determination document | [docs/scope-determination.md](docs/scope-determination.md) |
| ✅ Reflection questions answered | [docs/reflection.md](docs/reflection.md) |
| 🎥 5-minute walkthrough | [Script](docs/video-walkthrough-script.md) · video link: *add when recorded* |

---

## Self-check against the success criteria

| Criterion | How this review meets it |
|---|---|
| Defended exclusions | Corporate file servers and general workstations are out of scope, with the firewall evidence needed to keep them out |
| Identified hidden scope | Web servers, load balancer, SIEM, backup server, WSUS, AD and the jump host all pulled into scope |
| Challenged assumptions | All 4 documentation claims tested; none holds as written |
| Anticipated auditor questions | Every finding has the QSA's likely question and the evidence needed |
| Actionable recommendations | Specific changes (hosted payment fields, separate CDE identity, MFA, rule changes), not "fix segmentation" |
| Residual risk documented | What stays in scope and what risk remains after every recommendation is done |

---

*Segmentation is not a box on a diagram. It is a claim that has to be proven with firewall rules, test results and evidence.*

<sub>Scenario adapted from an open practice exercise ([source](https://github.com/taimurijlal/GRCProjects/tree/main/01-pci-dss-network-segmentation)). Companies are fictional.</sub>
