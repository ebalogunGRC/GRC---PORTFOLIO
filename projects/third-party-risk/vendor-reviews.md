# Vendor reviews

[← Project README](README.md) · [Live dashboard](https://ebalogungrc.github.io/GRC---PORTFOLIO/projects/third-party-risk/) · [CSV](../../downloads/05-vendor-reviews.csv)
## TPR-01 · Amazon Web Services
| | |
|---|---|
| **Service** | Production cloud hosting |
| **Data and access** | PHI · Hosts all production |
| **Tier** | Tier 1 · Critical |
| **Assurance reviewed** | SOC 2 Type II (Oct 2025–Sep 2026), unqualified; 41 complementary user entity controls (CUECs) mapped |
| **BAA** | Yes |
| **Key findings** | No exceptions relevant to NovaCare. 6 CUECs relate to customer-side IAM and logging and are tracked in the CSF gap assessment (Project 02). |
| **Residual risk · decision** | Low · **Approve** |
| **Conditions** | Keep CUEC mapping current with each new report. |
| **Owner · next review** | Cloud Platform Lead · Oct 31, 2027 |

## TPR-02 · Clinilink Systems
| | |
|---|---|
| **Service** | EHR integration partner (HL7/FHIR) |
| **Data and access** | PHI · Persistent site-to-site VPN |
| **Tier** | Tier 1 · Critical |
| **Assurance reviewed** | SOC 2 Type II (Jan–Dec 2025), qualified opinion on CC6.1 logical access; no bridge letter |
| **BAA** | Yes |
| **Key findings** | Auditor found shared administrator accounts in production. VPN tunnel allowed any-to-any traffic into the hub subnet. No bridge letter for 2026. |
| **Residual risk · decision** | High · **Approve with conditions** |
| **Conditions** | Corrective action plan by 2026-12-15; tunnel restricted to two FHIR endpoints; bridge letter required; quarterly status calls. |
| **Owner · next review** | Vendor Risk Manager · Mar 31, 2027 |

## TPR-03 · Microsoft
| | |
|---|---|
| **Service** | Microsoft 365 and Entra ID |
| **Data and access** | PHI · Tenant-wide (email, files) |
| **Tier** | Tier 1 · Critical |
| **Assurance reviewed** | SOC 2 Type II (M365), ISO 27001 certificate; CUECs mapped |
| **BAA** | Yes |
| **Key findings** | No exceptions relevant to NovaCare. CUECs on MFA and conditional access depend on NovaCare configuration. |
| **Residual risk · decision** | Low · **Approve** |
| **Conditions** | Track CUECs through the quarterly access review. |
| **Owner · next review** | IT Operations Manager · Oct 31, 2027 |

## TPR-04 · Vaultline Backup
| | |
|---|---|
| **Service** | Off-site backup of on-prem file servers |
| **Data and access** | PHI · Agent on 2 servers, outbound only |
| **Tier** | Tier 2 · High |
| **Assurance reviewed** | ISO 27001 certificate (scope excludes the US data center); SIG Core questionnaire |
| **BAA** | Yes |
| **Key findings** | Certificate scope does not cover the facility that stores NovaCare data. Encryption keys are held by the vendor. |
| **Residual risk · decision** | Moderate · **Approve with conditions** |
| **Conditions** | Obtain a scope-inclusive attestation or move to customer-managed keys by renewal. |
| **Owner · next review** | BCDR Manager · Apr 30, 2027 |

## TPR-05 · Paylane Payroll
| | |
|---|---|
| **Service** | Payroll processing |
| **Data and access** | PII (employees) · SFTP file upload |
| **Tier** | Tier 2 · High |
| **Assurance reviewed** | SOC 1 and SOC 2 Type II, unqualified |
| **BAA** | N/A |
| **Key findings** | No exceptions. Report covers the full period. |
| **Residual risk · decision** | Low · **Approve** |
| **Conditions** | None. |
| **Owner · next review** | HR Director · Sep 30, 2027 |

## TPR-06 · Helpdesko
| | |
|---|---|
| **Service** | Customer support ticketing (SaaS) |
| **Data and access** | PHI · SSO; agents attach patient documents |
| **Tier** | Tier 2 · High |
| **Assurance reviewed** | SOC 2 Type II, unqualified; pen-test summary |
| **BAA** | No |
| **Key findings** | Support agents upload PHI attachments, but no BAA is in place. Data retention is unlimited by default. |
| **Residual risk · decision** | High · **Remediate before renewal** |
| **Conditions** | Execute a BAA, set 18-month attachment retention, restrict attachment types. Renewal blocked until signed. |
| **Owner · next review** | Privacy Officer · Dec 31, 2026 |

## TPR-07 · Scribewell AI
| | |
|---|---|
| **Service** | Ambient clinical note transcription |
| **Data and access** | PHI · API from telehealth app |
| **Tier** | Tier 1 · Critical |
| **Assurance reviewed** | SIG Lite only; no third-party attestation; model training terms reviewed |
| **BAA** | Yes |
| **Key findings** | Contract permits use of de-identified data for model training. No independent audit report. Data stored outside the US for 30 days. |
| **Residual risk · decision** | High · **Approve with conditions** |
| **Conditions** | Contract amendment prohibiting training use; US-only processing; SOC 2 Type I within 9 months. |
| **Owner · next review** | Vendor Risk Manager · Apr 30, 2027 |

## TPR-08 · Brightwire MSSP
| | |
|---|---|
| **Service** | Outsourced 24/7 SOC |
| **Data and access** | Security logs (may contain PHI) · Read access to SIEM and EDR; isolation rights |
| **Tier** | Tier 1 · Critical |
| **Assurance reviewed** | SOC 2 Type II, unqualified; IR runbook review |
| **BAA** | Yes |
| **Key findings** | No report exceptions. SLA for critical alerts (30 min) met in 11 of 12 months. |
| **Residual risk · decision** | Low · **Approve** |
| **Conditions** | Include in the joint IR tabletop. |
| **Owner · next review** | SOC Manager · Jun 30, 2027 |

## TPR-09 · Calendra
| | |
|---|---|
| **Service** | Appointment scheduling widget |
| **Data and access** | PII (names, contact) · Embedded JavaScript on portal |
| **Tier** | Tier 3 · Moderate |
| **Assurance reviewed** | Security questionnaire; no attestation |
| **BAA** | No |
| **Key findings** | Script loads from a vendor CDN without subresource integrity. Collects names and phone numbers only. |
| **Residual risk · decision** | Moderate · **Approve with conditions** |
| **Conditions** | Add the script to the portal CSP allowlist with SRI or self-host it. |
| **Owner · next review** | AppSec Lead · Jun 30, 2027 |

## TPR-10 · SignRight
| | |
|---|---|
| **Service** | E-signature for clinic contracts |
| **Data and access** | Confidential business · SSO |
| **Tier** | Tier 3 · Moderate |
| **Assurance reviewed** | SOC 2 Type II, unqualified |
| **BAA** | N/A |
| **Key findings** | No exceptions. |
| **Residual risk · decision** | Low · **Approve** |
| **Conditions** | None. |
| **Owner · next review** | Compliance Director · Sep 30, 2027 |

## TPR-11 · TechAssist Partners
| | |
|---|---|
| **Service** | Remote IT support contractor |
| **Data and access** | PHI (incidental) · Remote desktop to workstations |
| **Tier** | Tier 2 · High |
| **Assurance reviewed** | SIG Core; no attestation |
| **BAA** | Yes |
| **Key findings** | Technicians share 2 generic accounts; sessions are not recorded; no background-check evidence provided. |
| **Residual risk · decision** | High · **Remediate before renewal** |
| **Conditions** | Named accounts with MFA, session recording, background-check attestation. Access suspended for generic accounts. |
| **Owner · next review** | IT Operations Manager · Dec 15, 2026 |

## TPR-12 · Insightly Analytics
| | |
|---|---|
| **Service** | Website marketing analytics |
| **Data and access** | None (pseudonymous) · Tag on public website only |
| **Tier** | Tier 4 · Low |
| **Assurance reviewed** | Privacy policy and DPA review |
| **BAA** | N/A |
| **Key findings** | Tag excluded from authenticated portal pages after review. |
| **Residual risk · decision** | Low · **Approve** |
| **Conditions** | Confirm tag stays off authenticated pages at each release. |
| **Owner · next review** | Compliance Director · Oct 31, 2027 |
