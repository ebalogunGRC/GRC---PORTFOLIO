# 5-minute walkthrough script: why I wouldn't deploy (yet)

[← Project README](../README.md)

**1 · Intro (30 sec)** — *Show the README.*
"I'm Emmanuel Balogun. TalentMatch AI sells a system that scores and ranks job candidates for 150 companies across the EU. I assessed it under the EU AI Act as if a regulator were about to review it."

**2 · Classification (45 sec)** — *Show [classification.md](classification.md).*
"It's high-risk. The AI Act lists recruitment tools that filter applications and evaluate candidates in Annex III. And because it profiles people, the exception for 'narrow tasks' can't apply."

**3 · The claims (1 min)** — *Show the claims table in [requirements-gap-analysis.md](requirements-gap-analysis.md).*
"The company says humans make the final decision. Technically, yes. But recruiters spend 45 seconds per decision and rarely look past the AI's top 20. The company also says it's unbiased because it removed names and photos. But it was trained on who got hired before, and it uses company and university names, which can stand in for ethnicity and background."

**4 · Human oversight (1 min)** — *Show [human-oversight-evaluation.md](human-oversight-evaluation.md).*
"I rated oversight as symbolic. The human is confirming the machine, not overseeing it. To fix it: show reasons for each score, use score bands instead of a top-20 cut, and require a reason for rejecting strong candidates."

**5 · Decision (1 min)** — *Show section 6 of [deployment-recommendation.md](deployment-recommendation.md).*
"My decision: don't approve it in its current form. Not prohibit, because it's fixable and has real benefits. But I won't approve it until bias has been measured. Here are the 10 conditions for a limited pilot, including a stop rule if any group falls below 80% of the best group's selection rate."

**6 · Close (30 sec)**
"The high-risk rules apply from December 2027, but candidates are affected today. Removing names doesn't remove bias, because a model learns from the decisions it's trained on."
