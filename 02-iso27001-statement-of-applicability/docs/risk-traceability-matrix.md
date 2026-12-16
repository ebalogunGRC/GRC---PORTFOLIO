# Risk-to-control traceability matrix

Every included control links to at least one risk from the risk assessment, and every risk is treated by several controls. No control is included only because "ISO requires it".

## Risk register
| ID | Risk | Likelihood | Impact | Level |
|---|---|---|---|---|
| R-001 | Unauthorized access to customer data | Medium | High | **High** |
| R-002 | Employee laptop theft or loss | Medium | Medium | **Medium** |
| R-003 | Cloud misconfiguration | High | High | **Critical** |
| R-004 | Insider threat | Low | High | **Medium** |
| R-005 | Third-party breach (AWS) | Low | Critical | **High** |
| R-006 | Business continuity failure | Low | High | **Medium** |

## Controls treating each risk
| Risk | Description | Level | Controls | Control IDs |
|---|---|---|---|---|
| R-001 | Unauthorized access to customer data | High | 41 | 5.1, 5.2, 5.5, 5.7, 5.9, 5.12, 5.13, 5.14, 5.15, 5.16, 5.17, 5.18, 5.24, 5.25, 5.26, 5.28, 5.31, 5.33, 5.34, 5.35, 6.3, 6.8, 8.2, 8.3, 8.5, 8.8, 8.10, 8.11, 8.12, 8.15, 8.16, 8.20, 8.22, 8.24, 8.25, 8.26, 8.27, 8.28, 8.29, 8.31, 8.33 |
| R-002 | Employee laptop theft or loss | Medium | 14 | 5.9, 5.10, 5.11, 6.3, 6.7, 6.8, 7.7, 7.9, 7.10, 7.13, 7.14, 8.1, 8.7, 8.23 |
| R-003 | Cloud misconfiguration | Critical | 33 | 5.1, 5.2, 5.3, 5.6, 5.7, 5.8, 5.9, 5.21, 5.23, 5.24, 5.25, 5.26, 5.27, 5.35, 5.36, 5.37, 6.3, 8.2, 8.4, 8.8, 8.9, 8.15, 8.16, 8.19, 8.20, 8.21, 8.22, 8.25, 8.27, 8.28, 8.29, 8.31, 8.32 |
| R-004 | Insider threat | Medium | 28 | 5.1, 5.2, 5.3, 5.4, 5.10, 5.11, 5.15, 5.16, 5.18, 5.28, 5.32, 6.1, 6.2, 6.3, 6.4, 6.5, 6.6, 6.7, 8.2, 8.3, 8.4, 8.7, 8.11, 8.12, 8.15, 8.16, 8.17, 8.18 |
| R-005 | Third-party breach (AWS) | High | 12 | 5.7, 5.19, 5.20, 5.21, 5.22, 5.23, 5.24, 5.30, 8.14, 8.21, 8.24, 8.34 |
| R-006 | Business continuity failure | Medium | 6 | 5.29, 5.30, 5.37, 8.6, 8.13, 8.14 |

## Open gaps by risk
Controls that treat the risk but are not yet fully in place. These drive the treatment plan before the Stage 2 audit.

| Risk | Controls not yet fully implemented |
|---|---|
| R-001 | 5.7 (partial), 5.9 (partial), 5.13 (partial), 5.18 (partial), 5.28 (partial), 5.34 (partial), 5.35 (planned), 8.2 (partial), 8.8 (partial), 8.10 (partial), 8.11 (planned), 8.12 (planned), 8.16 (partial), 8.25 (partial), 8.27 (partial), 8.33 (partial) |
| R-002 | 5.9 (partial), 8.23 (planned) |
| R-003 | 5.3 (partial), 5.6 (partial), 5.7 (partial), 5.8 (planned), 5.9 (partial), 5.21 (partial), 5.27 (partial), 5.35 (planned), 5.36 (partial), 5.37 (partial), 8.2 (partial), 8.8 (partial), 8.9 (partial), 8.16 (partial), 8.25 (partial), 8.27 (partial) |
| R-004 | 5.3 (partial), 5.18 (partial), 5.28 (partial), 8.2 (partial), 8.11 (planned), 8.12 (planned), 8.16 (partial) |
| R-005 | 5.7 (partial), 5.21 (partial), 5.22 (partial), 5.30 (partial), 8.14 (partial) |
| R-006 | 5.29 (partial), 5.30 (partial), 5.37 (partial), 8.14 (partial) |

Included controls with no linked risk: **0**.
