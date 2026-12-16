# Alternative measures mapping

Excluding a control does not remove the risk behind it. This table shows, for every physical control, whether it is excluded and which controls carry the risk instead. 8.30 is covered at the end.

| Physical control | Decision | Where the risk is handled |
|---|---|---|
| 7.1 Physical security perimeters | **Excluded** | 8.1 Endpoint devices · 5.15 Access control · AWS SOC 2 (5.19, 5.23) |
| 7.2 Physical entry | **Excluded** | 5.15 Access control · 5.18 Access rights · 8.5 Secure authentication |
| 7.3 Securing offices, rooms and facilities | **Excluded** | 8.1 Endpoint devices · 7.9 Off-premises assets · 5.10 Acceptable use |
| 7.4 Physical security monitoring | **Excluded** | 8.16 Monitoring activities · AWS SOC 2 (5.19) |
| 7.5 Protecting against physical and environmental threats | **Excluded** | 5.30 ICT readiness · 8.13 Backup · 8.14 Redundancy · AWS SOC 2 |
| 7.6 Working in secure areas | **Excluded** | 8.2 Privileged access · 8.18 Privileged utilities |
| 7.7 Clear desk and clear screen | Included | Applies directly: Still applies at home: screens lock after 5 minutes via MDM and printing customer data is not allowed. |
| 7.8 Equipment siting and protection | **Excluded** | 7.9 Off-premises assets · 8.1 Endpoint devices |
| 7.9 Security of assets off-premises | Included | Applies directly: Every company laptop is off-premises, so this is the main physical control that applies. |
| 7.10 Storage media | Included | Applies directly: USB storage is blocked by MDM and laptop disks are encrypted. |
| 7.11 Supporting utilities | **Excluded** | 8.14 Redundancy · AWS SOC 2 (5.19) · 6.7 Remote working |
| 7.12 Cabling security | **Excluded** | 8.24 Cryptography · 5.14 Information transfer |
| 7.13 Equipment maintenance | Included | Applies directly: Laptops need vendor warranty and a refresh cycle to stay supported. |
| 7.14 Secure disposal or re-use of equipment | Included | Applies directly: Returned laptops are wiped with a certificate before re-use or recycling. |

**8.30 Outsourced development (excluded):** insecure or malicious code is handled by 8.25 Secure development life cycle, 8.28 Secure coding, 8.29 Security testing and 5.21 ICT supply chain.

## Why five physical controls stay in
A cloud-only company still has physical assets: 5 controls apply because 85 laptops live in people's homes.
- **7.7 Clear desk and clear screen:** Still applies at home: screens lock after 5 minutes via MDM and printing customer data is not allowed.
- **7.9 Security of assets off-premises:** Every company laptop is off-premises, so this is the main physical control that applies.
- **7.10 Storage media:** USB storage is blocked by MDM and laptop disks are encrypted.
- **7.13 Equipment maintenance:** Laptops need vendor warranty and a refresh cycle to stay supported.
- **7.14 Secure disposal or re-use of equipment:** Returned laptops are wiped with a certificate before re-use or recycling.
