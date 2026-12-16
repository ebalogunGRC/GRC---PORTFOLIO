# Reflection questions — my answers

[← Project README](../README.md)

**1. What assumption in the original documentation was most dangerous?**  
"The CDE is fully segmented from the corporate network." It sounds like a technical fact, but it's really a hope. The CDE logs in through corporate Active Directory, gets its DNS from corporate servers and is managed from a corporate jump host. If an attacker takes over one domain admin account, they can walk into the card database. Calling that "fully segmented" gives leadership false comfort.

**2. If you were the QSA, what would be your first question?**  
"Where exactly does the card number go after the customer types it in?" That one question exposes the web servers, the logs and the backups, all outside the box labelled CDE.

**3. What's the single change that would most reduce scope?**  
Moving card entry to the payment processor's hosted fields or iframe. Then card numbers never touch MidTech's web servers, load balancer or logs, and most of the DMZ drops out of scope. It also removes the most exposed part of the attack surface.

**4. Where did you have to make a judgment call without clear guidance?**  
The SIEM. If the logs it receives contain card numbers, it's part of the CDE; if they don't, it's only connected-to. The brief doesn't say which, so I put it in scope either way and made a PAN discovery scan the deciding evidence. I'd rather start wide and shrink scope with proof than start narrow and be wrong.

**5. What residual risk remains even with perfect implementation?**  
- One firewall still enforces every boundary, so a misconfigured rule or a firewall vulnerability could undo the segmentation.
- MidTech depends on the payment processor and its hosted fields; a compromise there is outside MidTech's control.
- A small group of CDE admins still has powerful access. MFA and logging reduce the risk of insider misuse but don't remove it.
