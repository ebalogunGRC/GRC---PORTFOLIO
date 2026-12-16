# Card data flow

[← Project README](../README.md)

Where a card number (PAN) actually travels, based on the architecture in the brief. Solid arrows carry card data; dotted arrows are connections that don't carry card data but can affect CDE security.

```mermaid
flowchart TD
    B[Customer browser] -->|"HTTPS: PAN entered"| LB[Load balancer 10.1.0.5<br/>DMZ]
    LB -->|"PAN in transit"| WEB[Web servers x3<br/>10.1.0.10-12 · DMZ]
    WEB -->|"API call: PAN in transit"| APP[Payment app 10.3.0.10]
    APP -->|"encrypt / decrypt"| HSM[HSM 10.3.0.30]
    APP -->|"tokenize"| TOK[Tokenization 10.3.0.40]
    APP -->|"store encrypted PAN"| DB[(Card database 10.3.0.20)]
    APP -->|"app logs: may contain PAN"| LOG[Log collector 10.3.0.50]
    WEB -.->|"web logs: may contain PAN"| LOG
    LOG -->|"forwarded logs"| SIEM[SIEM Splunk 10.4.0.10<br/>Management zone]
    DB -->|"nightly backup: contains PAN"| BK[(Backup server 10.4.0.20<br/>Management zone)]
    WSUS[WSUS 10.4.0.30] -.->|"pushes patches and code"| APP
    WSUS -.-> DB
    DC[AD domain controllers 10.2.1.10-11<br/>Corporate] -.->|"authentication, DNS, time"| APP
    DC -.-> DB
    JH[Jump host 10.2.1.50<br/>Corporate] -.->|"RDP / SSH admin"| APP
    JH -.-> DB
    WS[Admin workstations 10.2.2.0/24] -.->|"RDP to jump host"| JH

    classDef cde fill:#fde2e1,stroke:#b42318,color:#000;
    classDef si fill:#fff4d6,stroke:#b54708,color:#000;
    class LB,WEB,APP,HSM,TOK,DB,LOG,BK cde;
    class SIEM,WSUS,DC,JH,WS si;
```

**Red = CDE** (stores, processes or transmits card data). **Amber = connected-to or security-impacting** (in scope, because a compromise there can reach the CDE).

## What the flow shows

| # | Observation | Why it matters |
|---|---|---|
| 1 | The PAN is typed into a page served by the **DMZ web servers** and passes through the **load balancer**. | They *transmit* card data, so they are CDE systems even though they sit outside 10.3.0.0/24. |
| 2 | The **log collector** receives application and web logs. | Unless PAN masking in logs is proven, logs may hold full card numbers. The collector is CDE either way. |
| 3 | The **SIEM** in the management zone receives those logs. | If any log carries a PAN, the SIEM stores card data and becomes CDE. At minimum it is connected-to. |
| 4 | The **backup server** stores copies of the card database. | Encrypted or not, backups of card data are CDE. The management zone is not "outside" the CDE. |
| 5 | **WSUS, AD and the jump host** don't hold card data but can change, log into or control CDE systems. | They are security-impacting systems and must meet PCI DSS requirements too. |

## Assumptions behind this diagram
- The load balancer terminates TLS (common for this design). If it passes TLS through, it only transmits encrypted data, but it is still connected-to.
- Card data is entered on MidTech's own page, not in a processor-hosted iframe. The brief says payments are processed "through their web application".
- CDE servers are joined to the corporate AD domain. The brief doesn't say otherwise, and this is the usual default.
