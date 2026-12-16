# Automated solution architecture

[← Project README](../README.md)

```mermaid
flowchart LR
    subgraph Sources
      HR[HR system<br/>Workday API]
      IDC[AWS IAM Identity Center<br/>+ IAM, all accounts]
      K8S[Kubernetes RBAC]
      GH[GitHub org roles]
      DB[Database roles]
      TIX[Ticketing: approvals]
    end
    subgraph Collect
      SCH[Daily scheduled job<br/>EventBridge + Lambda]
      EVT[Real-time events<br/>CloudTrail: new admin grant]
    end
    subgraph Analyze
      ID[(Identity table<br/>person ↔ accounts)]
      RULES[Rules engine<br/>R1–R8]
    end
    subgraph Act
      JIRA[Ticket with SLA]
      SLACK[Slack alert to<br/>#security-ops and manager]
      REV[Auto-revoke<br/>after SLA expires]
    end
    subgraph Evidence
      S3[(Evidence store<br/>S3 with Object Lock)]
      DASH[Dashboard for<br/>GRC and auditors]
    end
    HR --> SCH
    IDC --> SCH
    K8S --> SCH
    GH --> SCH
    DB --> SCH
    TIX --> SCH
    IDC --> EVT
    SCH --> ID
    EVT --> RULES
    ID --> RULES
    RULES --> JIRA
    RULES --> SLACK
    JIRA --> REV
    RULES --> S3
    JIRA --> S3
    S3 --> DASH
```

## How it works

| Stage | What happens | Why |
|---|---|---|
| **Collect** | A daily job pulls every privileged role from each system through its API. CloudTrail events trigger an immediate check when admin access is granted. | Removes manual exports and stale data |
| **Match** | Each account is matched to a person in HR by email or employee ID. Unmatched accounts are flagged. | Lets the rules see a person's access across all systems |
| **Detect** | Rules R1–R8 run against the identity table. | Finds problems within a day, not a quarter |
| **Act** | Each finding opens a ticket with an SLA, alerts the owner, and auto-revokes when the SLA passes for R1 and R3. | Non-response no longer counts as approval |
| **Prove** | Inputs, results and ticket history are written to write-once storage. | Auditors can sample any day of the year |
| **Watch itself** | A heartbeat alert fires if a run fails or a source returns zero accounts (R8). | Automation can't fail silently |

## Technology choices
- **AWS-native** (EventBridge, Lambda, S3 Object Lock) because DataStream already runs on AWS; no new vendor needed.
- **Rules as code** in a version-controlled repo, so every rule change is reviewed like any other code change.
- A commercial identity governance tool could replace the custom build later. The rules and evidence design carry over either way.
