# Reflection questions — my answers

[← Project README](../README.md)

**1. What was the biggest gap between "compliance" and "security" in the manual process?**  
The review could be "completed" for compliance while a terminated employee still had production admin access. A finished spreadsheet satisfied the checkbox, but security depends on how long a leaver keeps access, and the answer was up to 90 days.

**2. Which automation would have the highest impact with the lowest effort?**  
R1: matching HR terminations against privileged accounts every day. It needs only two data sources (HR and AWS), it's simple logic, and it closes the exact gap that failed two audits. In my proof of concept, it found two leavers who still had admin access.

**3. Where did you have to accept residual risk? Why?**  
Manager rubber-stamping and identity matching. The system can show that a manager approved everything, or that an account doesn't match anyone, but it can't make a manager think or decide who owns a mystery account. Those need people, so I documented them as Medium residual risk with a 6-month review.

**4. How would you explain this automation to a non-technical auditor?**  
"Every morning, the system compares the list of people who work here with the list of people who have admin access. If someone has left, or nobody approved their access, it opens a ticket and tells the owner. If nobody fixes it in time, it removes the access. Every run is saved and can't be changed, so you can pick any day and see exactly what it checked and what happened."

**5. What would you monitor to know the automation is working?**  
- That it ran every day (heartbeat alert, R8).
- That account counts per system look normal (a sudden drop means a broken connector).
- Time to close findings by severity.
- The number of auto-revocations (rising numbers mean managers are ignoring requests).
- Whether audit testing finds anything the automation missed.
