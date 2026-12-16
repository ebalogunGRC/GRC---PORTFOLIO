# Reflection questions — my answers

[← Project README](../README.md)

**1. What was hardest about writing in plain language?**  
Not hiding behind terms like "privileged shared service account". The CFO needs to know what it means for money and customers, so I used the master-key picture: one key, 15 copies, no camera. The hard part was staying accurate while simplifying, for example being clear that rotating the password helps but doesn't fix the "who did it" problem.

**2. How did you decide on the dollar impact estimates?**  
Bottom-up, from six costs that follow a card data breach: investigation, card brand assessments, notification and legal, lost customers, higher compliance costs and a rushed replacement. I wrote down every assumption (like 500,000 cards in the database and 10–15% customer loss) so the CFO's team can change them. Lost customers turned out to be the biggest number, which is typical for a B2B business that sells trust.

**3. What would you do if the CFO refused all options and demanded acceptance as is?**  
I'd make sure the decision was informed and on record. The CFO can accept business risk, but I'd point out two things: the PCI DSS requirements are still not met and will be reported to the assessor, and the CISO and Head of Compliance must sign too. If they refuse to sign, it goes to the CEO or the audit committee. I wouldn't water down the document to make it easier to sign.

**4. How would you feel presenting this if the breach happened next month?**  
I'd be able to stand behind it. It said plainly what could happen, how likely it was, what it would cost, and that we couldn't detect misuse. If the 2-week steps had been done, the damage would be smaller; if they hadn't, the document shows the acceptance was void. That's the point of writing it honestly.

**5. What's the difference between this and a "cover your ass" exercise?**  
A cover-your-ass document protects the author. This one is built to help the CFO decide: real options with costs, an honest rating of controls, clear residual risk, and conditions that end the acceptance if the work doesn't happen. It has an expiry date. A CYA document usually has none, because its job is to sit in a drawer.
