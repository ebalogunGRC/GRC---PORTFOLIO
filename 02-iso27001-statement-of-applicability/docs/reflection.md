# Reflection questions — my answers

**1. Which exclusion did you find hardest to justify?**  
7.5, Protecting against physical and environmental threats. Fire and flood risks don't go away just because we have no office: they still exist at AWS and in every employee's home. To exclude it, I had to show two things. First, the hosting risk belongs to AWS, and we check their controls every year through their SOC 2 report (5.19). Second, a flooded home only costs us one replaceable laptop, because no customer data is stored on laptops. Our real environmental exposure is losing the whole AWS region, and that sits under continuity controls (5.30, 8.13, 8.14), not under 7.5.

**2. What control inclusion surprised you?**  
Five physical controls stayed in: 7.7 Clear desk, 7.9 Off-premises assets, 7.10 Storage media, 7.13 Equipment maintenance and 7.14 Secure disposal. My first instinct was "no office, so exclude all of Theme 7." But the company has 85 laptops in 85 homes, and those are physical assets that can be lost, wiped badly or left unlocked. The second surprise was 8.24 Cryptography. AWS KMS generates the keys, but key policies, rotation and who can decrypt are still our decisions, so the control applies.

**3. How would your SoA change if the company opened one physical office?**  
Most of Theme 7 would come back in scope. 7.1 to 7.4 (perimeter, entry, securing the office, monitoring) would apply straight away. 7.5, 7.6, 7.8, 7.11 and 7.12 would depend on what goes in the office: a few desks with Wi-Fi brings back 7.5 and 7.12, while a network cabinet or local server brings back 7.6, 7.8 and 7.11 as well. I would also add a new risk, unauthorized physical access to the office, update the scope statement, and re-check 5.9 to add the office's network equipment. Each exclusion file already lists "an office opens" as a re-evaluation trigger.

**4. Where did the risk assessment drive a different decision than your instinct?**  
8.14, Redundancy of information processing facilities. My instinct was that AWS handles redundancy, so the control would be easy to mark Implemented. But R-005 (AWS breach, Critical impact) and R-006 (continuity failure) show we run in one region only. A regional outage would take the product down for every customer. So 8.14 is in, and it is honestly marked **Partially implemented**: we have multi-AZ but no second region.

**5. What's the cost of over-including controls (audit debt)?**  
Every control you include needs an owner, a process, evidence and audit sampling, every year, forever. Including controls that don't apply means:
- staff time spent producing evidence for things that protect nothing
- nonconformities when the auditor asks for evidence of a control nobody actually runs
- weaker credibility, because the SoA no longer shows real judgment about the business
- less focus on the controls that matter, like 8.9 configuration management for our one Critical risk

Over-including looks safe on paper. In practice it creates debt the company pays at every audit.
