# 5-minute walkthrough script

[← Project README](../README.md)

**1 · Intro (30 sec)** — *Show the README.*
"I'm Emmanuel Balogun. MidTech Retail says its card data environment is fully segmented from the corporate network. I tested whether that's true."

**2 · Follow the card number (1 min)** — *Show [data-flow.md](data-flow.md).*
"I followed the card number instead of the diagram. The customer types it into a page on the DMZ web servers. So the web servers and load balancer handle card data, and they're in scope even though they sit outside the CDE box. The card number also ends up in logs and in backups in the management zone."

**3 · Trust relationships (1 min)** — *Show [trust-relationship-matrix.md](trust-relationship-matrix.md), row T3.*
"I mapped 12 connections that cross the boundary. The most dangerous is this one: the CDE logs in through corporate Active Directory. Anyone who controls the domain controls the CDE."

**4 · Findings (1 min)** — *Show [segmentation-gap-analysis.md](segmentation-gap-analysis.md).*
"I wrote 7 findings, 3 rated High. Each one says what the documentation claims, what's really happening, and what a QSA would ask. For example: segmentation has never been penetration tested, and as a service provider MidTech must test every 6 months."

**5 · Scope decision (1 min)** — *Show [scope-determination.md](scope-determination.md), sections 2–5.*
"Here's the final scope: what's in, what's out, and why. The corporate file servers stay out, but only if a segmentation test proves they can't reach the CDE."

**6 · Close (30 sec)** — *Show recommendation 9.*
"The biggest single fix is moving card entry to the processor's hosted payment fields. Then card numbers never touch MidTech's servers, and most of the DMZ leaves scope. Segmentation isn't a box on a diagram; it's a claim you have to prove."
