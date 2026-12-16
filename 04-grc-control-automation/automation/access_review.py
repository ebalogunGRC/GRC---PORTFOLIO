"""Continuous privileged access review — proof-of-concept.

Reads three exports (HR roster, privileged access inventory, access approvals),
runs the detection rules from docs/detection-rules.md, and writes:
  output/findings.csv        one row per finding, with severity and SLA due date
  output/evidence.json       an audit evidence record: population counts, rule
                             results and a SHA-256 hash of every input file

Standard library only. Run:  python3 access_review.py --as-of 2026-12-15
"""
import argparse, csv, hashlib, json, os
from datetime import date, datetime, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "sample-data")
OUT = os.path.join(HERE, "output")

SLA_HOURS = {"critical": 24, "high": 72, "medium": 48, "low": 30 * 24}
# Role pairs one person must not hold together (segregation of duties)
SOD_CONFLICTS = [({"org-owner"}, {"DeployApprover"})]

def load(name):
    with open(os.path.join(DATA, name), newline="") as f:
        return list(csv.DictReader(f))

def sha256(name):
    with open(os.path.join(DATA, name), "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

def d(s):
    return datetime.strptime(s, "%Y-%m-%d").date() if s else None

def run(as_of: date):
    hr = {r["email"]: r for r in load("hr_roster.csv")}
    access = load("privileged_access.csv")
    approved = {(a["account"], a["system"], a["role"]) for a in load("approvals.csv")}
    admins = [a for a in access if a["privilege_level"] == "admin"]
    findings = []

    def add(rule, sev, a, detail, action):
        due = datetime.combine(as_of, datetime.min.time()) + timedelta(hours=SLA_HOURS[sev])
        findings.append({"rule": rule, "severity": sev, "account": a["account"], "system": a["system"],
                         "role": a["role"], "detail": detail, "action": action, "sla_due": due.strftime("%Y-%m-%d %H:%M")})

    for a in admins:
        person = hr.get(a["linked_email"])
        # R1 Terminated user still holds privileged access
        if person and person["status"] == "terminated" and d(person["termination_date"]) < as_of:
            days = (as_of - d(person["termination_date"])).days
            add("R1 terminated_user_with_access", "critical", a,
                f"Terminated {person['termination_date']} ({days} days ago); last used {a['last_used']}",
                "Disable now; auto-disable after 24h if unresolved; check activity since termination")
        # R2 Privileged account not linked to any active employee
        if not person:
            add("R2 orphaned_privileged_account", "high", a,
                "No HR match; no named owner", "Assign an owner or disable; record justification")
        # R3 Privileged access with no approval record
        if (a["account"], a["system"], a["role"]) not in approved:
            self_granted = a["granted_by"] == a["linked_email"]
            add("R3 unapproved_privileged_access", "medium", a,
                f"Granted {a['granted_on']} by {a['granted_by']}" + (" (self-granted)" if self_granted else "") + "; no approval ticket",
                "Manager must approve within 48h or access is revoked")
        # R4 Privileged access unused for 90+ days
        lu = d(a["last_used"])
        if lu and (as_of - lu).days >= 90:
            add("R4 dormant_privileged_access", "low", a,
                f"Last used {a['last_used']} ({(as_of - lu).days} days)", "Recommend removal; manager confirms within 30 days")

    # R5 Segregation of duties conflict
    by_person = {}
    for a in admins:
        by_person.setdefault(a["linked_email"] or a["account"], []).append(a)
    for person, rows in by_person.items():
        roles = {r["role"] for r in rows}
        for left, right in SOD_CONFLICTS:
            if roles & left and roles & right:
                add("R5 segregation_of_duties_conflict", "high", rows[0],
                    f"Holds {sorted(roles & left)} and {sorted(roles & right)}: can change and approve their own deployments",
                    "Remove one role or record an approved exception with compensating review")

    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "findings.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(findings[0].keys()) if findings else ["rule"])
        w.writeheader(); w.writerows(findings)

    evidence = {
        "control": "Privileged access review (SOC 2 CC6.1-CC6.3; PCI DSS 7.2.4, 8.2.5, 8.2.6)",
        "run_at": datetime.now().isoformat(timespec="seconds"),
        "as_of": as_of.isoformat(),
        "population": {"hr_records": len(hr), "privileged_accounts": len(admins), "all_accounts": len(access)},
        "inputs_sha256": {n: sha256(n) for n in ["hr_roster.csv", "privileged_access.csv", "approvals.csv"]},
        "results_by_rule": {},
        "accounts_with_no_findings": sorted({a["account"] + "@" + a["system"] for a in admins} -
                                            {f["account"] + "@" + f["system"] for f in findings}),
    }
    for f_ in findings:
        evidence["results_by_rule"].setdefault(f_["rule"], 0)
        evidence["results_by_rule"][f_["rule"]] += 1
    with open(os.path.join(OUT, "evidence.json"), "w") as f:
        json.dump(evidence, f, indent=2)
    return findings, evidence

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--as-of", default=date.today().isoformat(), help="review date, YYYY-MM-DD")
    args = p.parse_args()
    findings, ev = run(d(args.as_of))
    print(f"Privileged accounts reviewed: {ev['population']['privileged_accounts']}")
    print(f"Findings: {len(findings)}")
    for f in sorted(findings, key=lambda x: list(SLA_HOURS).index(x["severity"])):
        print(f"  [{f['severity'].upper():8}] {f['rule']:36} {f['account']}@{f['system']} — {f['detail']}")
    print("Written: output/findings.csv, output/evidence.json")
