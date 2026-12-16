# Executive summary: IT General Controls Audit

[← Project README](README.md) · [Live dashboard](https://ebalogungrc.github.io/GRC---PORTFOLIO/projects/it-audit/) · [CSV](../../downloads/03-itgc-testing.csv)

**To:** NovaCare leadership · **From:** Emmanuel Balogun, GRC Analyst · **Status as of:** October 31, 2026

## Bottom line
**Needs major improvement.** Change management and training controls work. Two significant deficiencies, in privileged access review and restore testing, need correction before the next SOC 2 period.

## The numbers
- **14** controls tested
- **5** operating effectively
- **9** deficiencies, 2 of them significant
- **273** items inspected, 39 exceptions

## What needs attention
1. **Privileged access reviews skip AWS entirely** (ITGC-02). Reperforming the Q2 review found 4 engineers who had changed roles but kept AdministratorAccess in production. Management removed them on Sep 12.
2. **Tier 1 restore tests were not performed** (ITGC-09). No tests in Q1 or Q2. The Q3 EHR hub restore took 31 hours against a 4-hour RTO.
3. **Account lifecycle depends on manual steps** (ITGC-01, ITGC-12). 12% of sampled leavers stayed active for 6–14 days, and 27% of service accounts have no owner.
4. **Admins could bypass deployment controls** (ITGC-05). 2 of 25 deployments had no change ticket. The bypass was removed during fieldwork.

## What I am asking for
- Approve the owners and target dates in the register.
- Review progress monthly until every High-priority item is closed or formally accepted.
