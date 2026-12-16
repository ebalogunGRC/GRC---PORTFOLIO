# Statement of Applicability summary

**Organization:** CloudNative Analytics Ltd  
**ISO 27001:2022 scope:** The design, development and operation of the CloudNative Analytics API platform hosted in AWS eu-west-1, including the people, endpoints, suppliers and processes that support it. Fully remote; no physical premises.  
**SoA version:** 1.0  
**Last updated:** 15 December 2026  
**Approved by:** CEO, at the ISMS management review (pending)

## Control summary

| Theme | Total | Applicable | Excluded | Implemented | Partial | Planned |
|---|---|---|---|---|---|---|
| 5. Organizational | 37 | 37 | 0 | 20 | 15 | 2 |
| 6. People | 8 | 8 | 0 | 8 | 0 | 0 |
| 7. Physical | 14 | 5 | 9 | 5 | 0 | 0 |
| 8. Technological | 34 | 33 | 1 | 21 | 9 | 3 |
| **Total** | **93** | **83** | **10** | **54** | **24** | **5** |

## Key exclusions
1. **7.1–7.6, 7.8, 7.11, 7.12 (9 physical controls):** no offices, data centers or company equipment outside AWS. Hosting protection is inherited from AWS and verified through its SOC 2 report.
2. **8.30 Outsourced development:** all code is written by employees; no development suppliers.

## Risk coverage
All six risks are treated by several controls:
- **R-001 Unauthorized access to customer data:** 5.1, 5.2, 5.5, 5.7, 5.9, 5.12, 5.13, 5.14, 5.15, 5.16, 5.17, 5.18, 5.24, 5.25, 5.26, 5.28, 5.31, 5.33, 5.34, 5.35, 6.3, 6.8, 8.2, 8.3, 8.5, 8.8, 8.10, 8.11, 8.12, 8.15, 8.16, 8.20, 8.22, 8.24, 8.25, 8.26, 8.27, 8.28, 8.29, 8.31, 8.33
- **R-002 Employee laptop theft or loss:** 5.9, 5.10, 5.11, 6.3, 6.7, 6.8, 7.7, 7.9, 7.10, 7.13, 7.14, 8.1, 8.7, 8.23
- **R-003 Cloud misconfiguration:** 5.1, 5.2, 5.3, 5.6, 5.7, 5.8, 5.9, 5.21, 5.23, 5.24, 5.25, 5.26, 5.27, 5.35, 5.36, 5.37, 6.3, 8.2, 8.4, 8.8, 8.9, 8.15, 8.16, 8.19, 8.20, 8.21, 8.22, 8.25, 8.27, 8.28, 8.29, 8.31, 8.32
- **R-004 Insider threat:** 5.1, 5.2, 5.3, 5.4, 5.10, 5.11, 5.15, 5.16, 5.18, 5.28, 5.32, 6.1, 6.2, 6.3, 6.4, 6.5, 6.6, 6.7, 8.2, 8.3, 8.4, 8.7, 8.11, 8.12, 8.15, 8.16, 8.17, 8.18
- **R-005 Third-party breach (AWS):** 5.7, 5.19, 5.20, 5.21, 5.22, 5.23, 5.24, 5.30, 8.14, 8.21, 8.24, 8.34
- **R-006 Business continuity failure:** 5.29, 5.30, 5.37, 8.6, 8.13, 8.14
