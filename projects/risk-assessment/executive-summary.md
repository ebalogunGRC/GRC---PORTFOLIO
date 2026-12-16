# Executive summary: Enterprise Cybersecurity Risk Assessment

[← Project README](README.md) · [Live dashboard](https://ebalogungrc.github.io/GRC---PORTFOLIO/projects/risk-assessment/) · [CSV](../../downloads/01-risk-register.csv)

**To:** NovaCare leadership · **From:** Emmanuel Balogun, GRC Analyst · **Status as of:** October 31, 2026

## Bottom line
**Needs major improvement.** Exposure is concentrated in identity, backups and internet-facing systems. Every risk has an owner and a treatment decision: 3 are complete, 17 in progress and 3 not yet started.

## The numbers
- **25** risks assessed across 10 domains
- **4** rated Critical before treatment
- **52%** reduction in aggregate risk points once treatments are complete
- **2** High residual risks formally accepted by executives

## What needs attention
1. **Privileged identities are the single largest exposure** (R-01). All 38 administrator roles are permanent and 14 rely on push MFA. One phished admin could reach every PHI system. Phishing-resistant MFA and just-in-time elevation reduce the score from 20 to 8.
2. **NovaCare cannot yet prove it can recover from ransomware** (R-02, R-13). Backups sit in the production AWS account without immutability, and the last EHR hub restore took 31 hours against a 4-hour objective.
3. **Known, exploitable weaknesses are reachable today** (R-04, R-11). A Log4j-vulnerable gateway is internet-facing and 11 live credentials were found in code. Both have containment in place and fixes due by year end.
4. **Two High residual risks were accepted, on the record** (R-05, R-16). The EHR partner's qualified SOC 2 and the single-region AWS design remain above appetite. The COO and CTO signed time-bound acceptances with review dates.

## What I am asking for
- Approve the owners and target dates in the register.
- Review progress monthly until every High-priority item is closed or formally accepted.
