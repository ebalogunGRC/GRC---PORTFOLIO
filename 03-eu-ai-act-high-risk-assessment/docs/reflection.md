# Reflection questions — my answers

[← Project README](../README.md)

**1. What was the hardest part of challenging the "human decides" claim?**  
It's technically true. A recruiter does click the button. The hard part was showing that the *system* shapes the decision before the human sees it. The evidence that made it clear: 45 seconds per decision, the top 20 highlighted, and no reasons shown for anyone else. A human who can only choose from what the machine shows them isn't really deciding.

**2. How did you weigh discrimination risk against efficiency benefits?**  
The efficiency is real: recruiters can't read thousands of CVs. But the cost of a biased ranking falls on candidates who never find out why they were rejected, and it's repeated across 150 employers. Speed for recruiters doesn't justify unmeasured harm to tens of thousands of people. So efficiency can win only once the bias has been measured and kept within limits.

**3. If you approved deployment, what keeps you up at night?**  
Drift. The model could pass bias testing in the pilot and slowly become unfair as job markets and CVs change. That's why I made monthly bias reports and a stop rule part of the approval, not a nice-to-have.

**4. What would change your mind?**  
Bias test results showing that no group falls below 80% of the best group's selection rate, proxy features removed, an interface that shows reasons and forces recruiters to look beyond a short list, and a working way for candidates to ask for an explanation and a human review. With those in place, I'd approve the 5-client pilot.

**5. How would you explain your decision to affected candidates?**  
"We use a computer system to help sort applications. We found it might unfairly rank some people lower because of things that have nothing to do with the job, like where you studied or gaps in your career. Until we've tested and fixed that, we won't rely on it. If a system like this is ever used on your application, you can ask us why you were ranked where you were, and a person will review it."
