# Executive summary: Third-Party Risk Management Review

[← Project README](README.md) · [Live dashboard](https://ebalogungrc.github.io/GRC---PORTFOLIO/projects/third-party-risk/) · [CSV](../../downloads/05-vendor-reviews.csv)

**To:** NovaCare leadership · **From:** Emmanuel Balogun, GRC Analyst · **Status as of:** October 31, 2026

## Bottom line
**Needs improvement.** Half the vendors reviewed are well controlled. Six need conditions or remediation, and one handles PHI without a business associate agreement.

## The numbers
- **12** vendors reviewed
- **5** Tier 1 critical vendors
- **4** with High residual risk
- **1** PHI vendor without a BAA

## What needs attention
1. **The EHR partner's SOC 2 opinion is qualified** (TPR-02). Shared admin accounts at Clinilink, plus an any-to-any VPN tunnel into NovaCare's hub. Approved only with a corrective action plan and network restriction.
2. **PHI is in a support tool with no BAA** (TPR-06). Agents attach patient documents in Helpdesko. Renewal is blocked until a BAA is signed and retention is limited.
3. **The AI transcription contract allowed model training** (TPR-07). An amendment to prohibit training and require US-only processing is a condition of approval.
4. **Contractor technicians share accounts** (TPR-11). Two generic remote-support accounts with no session recording. Access suspended until named accounts with MFA are issued.

## What I am asking for
- Approve the owners and target dates in the register.
- Review progress monthly until every High-priority item is closed or formally accepted.
