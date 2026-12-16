# 5-minute walkthrough script: my most controversial exclusion (7.5)

Use this to record the video deliverable (Loom or Zoom screen share). Show the files named in each section.

**0:00 – 0:30 · Who and what** *(show README)*  
"I'm Emmanuel Balogun. This is a Statement of Applicability for CloudNative Analytics, an 85-person, fully remote SaaS company that runs 100% on AWS. I'll walk through my most controversial exclusion: control 7.5, protecting against physical and environmental threats."

**0:30 – 1:15 · Why it's controversial** *(show the SoA, Theme 7)*  
"Fire, flood and power cuts are real threats. An auditor's first reaction will be: how can you exclude protection against them? My answer: those threats are real, but they don't hit any facility we control."

**1:15 – 2:30 · The justification** *(show exclusions/7-5 file)*  
"We have no offices or data centers. Customer data sits in AWS eu-west-1. AWS protects its data centers, and we verify that every year through their SOC 2 report, under controls 5.19 and 5.23. If a home floods, we lose one laptop. No customer data is stored on it, so the impact is one person's downtime."

**2:30 – 3:30 · Where the risk really goes** *(show docs/alternative-measures.md)*  
"Our real environmental risk is losing the AWS region. That isn't 7.5, it's continuity. It's covered by 5.30, 8.13 backups and 8.14 redundancy. And I marked 8.14 as only **partially** implemented, because we don't have a second region yet. That's an honest gap, not a hidden one."

**3:30 – 4:30 · Auditor questions** *(show docs/auditor-challenge-qa.md)*  
"Two questions I'd expect. 'Environmental threats still exist, so why not applicable?' Because we don't own the facilities; AWS carries the control and we verify it. 'What if an employee's home floods?' The laptop is replaceable and holds no unique data."

**4:30 – 5:00 · When I'd change my mind** *(show re-evaluation triggers)*  
"This exclusion is reviewed at every management review, and immediately if we put any processing or storage outside AWS. ISO 27001 isn't about including everything. It's about proportionate controls you can defend."
