# RailSecure — Requirements Traceability Matrix (RTM)

**Challenge ID:** IC0000000293  
**Challenge:** Cost Effective Digital Seal Detection System for Protection of Booked Consignment over Indian Railways  
**Document Version:** 1.0  
**Project Status:** Initial Development

## 1. Purpose

This document maps the official technical and functional requirements of the Indian Railways problem statement to the corresponding RailSecure software modules, planned implementation and verification methods.

It will be used to track development progress and ensure that requirements are not overlooked.

## 2. Implementation Status Definitions

| Status | Meaning |
|---|---|
| Not Started | Development has not started. |
| In Progress | Development is currently underway. |
| Simulated | Functionality is demonstrated through software simulation instead of physical hardware. |
| Implemented | Functionality has been developed and verified in the software prototype. |
| Requires Hardware | Physical hardware or field testing is necessary for implementation or validation. |
| Out of Scope | Not included in the current prototype; may be considered for future development. |

## 3. Important Scope Note

RailSecure is an independent, software-first prototype.

Physical e-Seals, RFID communication, railway scanners, onboard devices and railway infrastructure will initially be represented through software simulations wherever feasible.

Successful software simulation does not establish physical hardware performance, railway operational compatibility, certification or deployment readiness.

All implementation claims must reflect the actual development and testing status.

## 4. Technical Requirements

| ID | Official Requirement (Summary) | RailSecure Module | Planned Implementation | Verification Method | Status |
|---|---|---|---|---|---|
| TR-01 | Unique tamper-proof identification code with read/write memory using RFID or equivalent technology. | Digital Seal Management | Generate unique seal IDs and simulate electronic seal memory and identity operations. | Register seals, retrieve their identities and test duplicate-ID rejection. | Not Started |
| TR-02 | Remote, non-contact authentication and real-time detection of tampering, unauthorized opening, replacement or breach attempts. | Seal Authentication & Tamper Detection | Simulate remote seal authentication and tamper-event detection through reader/checkpoint inputs. | Test intact seals, unauthorized opening, replacement and breach scenarios. | Not Started |
| TR-03 | Store tampering event timestamps and location stamps during internet unavailability and communicate them when connectivity returns. | Offline Event Management | Store events locally with timestamps and available simulated location data, then synchronize them after reconnection. | Disconnect the simulated network, generate events and verify synchronization after reconnection. | Not Started |
| TR-04 | Automatically capture, store and synchronize e-Seal data for trains, wagons, parcel vans and SLRs with a centralized platform. | Event & Data Synchronization | Build event ingestion, local storage and central synchronization workflows. | Generate events for different rolling-stock categories and verify central records. | Not Started |
| TR-05 | Integrate seal data with fixed station/yard scanners and handheld/mobile receivers or cameras. | Reader & Device Integration | Develop software interfaces that simulate fixed and mobile reader inputs. | Submit scan data from both simulated reader types and verify processing. | Not Started |
| TR-06 | Verify seal integrity at originating, en-route, interchange and destination points and generate alerts for mismatch, tampering, missing seals or unauthorized access. | Checkpoint Verification & Alerts | Implement checkpoint-based verification against registered seal and consignment records. | Test verification at all four checkpoint categories with normal and abnormal seal conditions. | Not Started |
| TR-07 | Communicate alerts to divisional security control rooms through dedicated tablets; provision of tablets is included in the official scope. | Alert Management & Control-Room Dashboard | Develop a responsive control-room dashboard that displays security alerts. Physical tablet procurement and deployment are not part of the software prototype. | Verify alert visibility and dashboard usability at tablet-sized screen dimensions. | Not Started |
| TR-08 | Standardized and ruggedized e-Seal design and hardware suitable for Indian Railways operating conditions. | Hardware Design (Future Scope) | Document proposed hardware requirements and design considerations. Physical standardization and ruggedization require hardware development and validation. | Review design documentation; physical validation requires hardware testing. | Requires Hardware |
| TR-09 | Withstand heat, rain, dust, humidity, vibration, electromagnetic interference and mechanical impact. | Hardware Reliability (Future Scope) | Document environmental and mechanical testing requirements for future physical e-Seal development. | Environmental, vibration, EMI and impact testing on physical prototypes. | Requires Hardware |
| TR-10 | High durability and reliable performance under continuous railway operating conditions. | Hardware Reliability (Future Scope) | Document durability, lifecycle and reliability considerations for future hardware development. | Repeated-use and long-duration operational testing. | Requires Hardware |
| TR-11 | Reusable e-Seals wherever feasible when tampering has not occurred; cost-effective and economically scalable deployment. | Seal Lifecycle & Cost Analysis | Model reusable and retired seal states; document assumptions for lifecycle and cost evaluation. | Test reuse eligibility and seal lifecycle transitions; cost scalability requires separate analysis. | Not Started |

## 5. Technical Requirement Notes

1. RFID and electronic seal memory operations in the initial prototype are simulations, not physical integrations.
2. Offline synchronization must preserve event records and prevent accidental loss or duplicate processing.
3. Fixed readers, mobile readers and control-room tablets will initially be represented through software interfaces.
4. Ruggedness, environmental resistance, physical durability and continuous railway operating reliability cannot be established through software-only testing.
5. Reusability and cost-effectiveness will be evaluated through documented design assumptions, not unsupported performance claims.

## 6. Functional Requirements

| ID | Official Requirement (Summary) | RailSecure Module | Planned Implementation | Verification Method | Status |
|---|---|---|---|---|---|
| FR-01 | Reusable e-Seals wherever feasible, cost-effective and economically scalable. | Seal Lifecycle Management | Implement seal lifecycle states and reuse eligibility rules. Document cost and scalability assumptions. | Test reuse eligibility, lifecycle transitions and cost-model assumptions. | Not Started |
| FR-02 | Long operational life, low maintenance and reliable repeated usage without performance degradation. | Seal Lifecycle & Hardware Reliability | Document expected lifecycle and maintenance requirements for future hardware. | Repeated-use and durability testing requires physical hardware. | Requires Hardware |
| FR-03 | Compatibility with freight wagons, parcel vans, brake vans, SLRs, containers and specialized rolling stock. | Consignment Management | Support configurable rolling-stock categories and their association with consignments and seals. | Create and verify records for every supported category. | Not Started |
| FR-04 | Easy installation, removal and interoperability across wagon and coach configurations without major structural modifications. | Seal Configuration & Hardware Design | Document installation/removal workflows and configurable seal-to-rolling-stock mapping. Physical compatibility remains future hardware work. | Software workflow tests; physical installation trials require hardware. | Not Started |
| FR-05 | Secure storage and transmission of seal ID, wagon/coach number, train number, origin, destination, date/time, application details, authorized user credentials, route and seal history. | Seal & Consignment Data Management | Design data models for seal identity, consignment assignment, route, application records, users and status history. | Verify mandatory fields, associations, data validation and record retrieval. | Not Started |
| FR-06 | Encrypted data storage and secure communication protocols. | Security & Communication | Implement secure authentication, access controls, encryption and HTTPS-ready API configuration. | Test authorization, encryption configuration and protected communication. | Not Started |
| FR-07 | Automatic status detection through fixed readers, portals and handheld/mobile readers or cameras, including Intact, Tampered, Unauthorized Access and Seal Missing. | Seal Verification & Status Engine | Implement a configurable verification engine using simulated reader inputs and seal states. | Test each status, mismatch conditions and configurable alarm scenarios. | Not Started |
| FR-08 | Automatically log tampering, unauthorized opening, forced removal, mismatch and breach events with immutable history, timestamp and location. | Event Logging & Audit Management | Create append-only event records with event type, timestamp, location and associated seal/consignment. | Test event creation, history retrieval and restrictions on record modification/deletion. | Not Started |
| FR-09 | Secure web-based and mobile-based applications integrated with centralized monitoring infrastructure. | Web & Mobile Interface | Develop a responsive web dashboard and API architecture suitable for mobile access. | Test application access, responsive layouts and backend integration. | Not Started |
| FR-10 | Real-time dashboards, GIS monitoring, alerts, role-based access, escalation, onboard alerts, analytics, audit trails, seal health and customizable MIS reports. | Central Monitoring & Security Operations | Develop dashboard, map, notifications, role permissions, configurable escalation, analytics and report modules. Simulate onboard alerts and seal health where necessary. | Test dashboards, map data, permissions, alert escalation, reports and simulated notifications. | Not Started |
| FR-11 | Interoperability and API-based integration with existing Railway IT and security systems wherever required. | API & Integration Layer | Design documented REST APIs and integration-ready interfaces. Actual Railway system integration requires authorized access and testing. | API endpoint tests and interface documentation; external integration requires Railway access. | Not Started |

## 7. Functional Requirement Notes

1. Rolling-stock categories will be represented as configurable software records; this does not establish physical compatibility.
2. Seal lifecycle states will distinguish between active, reusable, tampered, retired and other necessary conditions.
3. Event history will use append-only application logic and restricted access. Absolute immutability cannot be guaranteed by the initial SQLite prototype alone.
4. Encryption and secure communication must be implemented and tested rather than assumed from the presence of an API.
5. Real-time monitoring and alert delivery in the prototype will be limited to the capabilities actually implemented and tested.
6. Integration with existing Indian Railways IT systems cannot be claimed without authorized access and successful integration testing.

## 8. Requirement Coverage Summary

| Category | Total Requirements | Mapped |
|---|---:|---:|
| Technical Requirements | 11 | 11 |
| Functional Requirements | 11 | 11 |
| **Total** | **22** | **22** |

**Note:** Mapping a requirement does not mean that it has been implemented or verified. Implementation status will be updated only after development and testing.

## 9. Project Constraints and Assumptions

### 9.1 Development Constraints

- Development will initially use free and open-source technologies.
- No paid API, service or dataset will be required for the initial prototype.
- The project will be developed and maintained using Git and GitHub.
- The initial prototype will focus on software functionality rather than physical hardware manufacturing.
- The development environment will use Python, FastAPI, SQLite and React.

### 9.2 Simulation Boundaries

- RFID communication and electronic seal memory will initially be simulated.
- Fixed scanners, handheld readers and mobile receivers will initially be represented through software interfaces.
- Train, wagon and checkpoint locations may use simulated data.
- Offline operation and synchronization will be tested through simulated connectivity conditions.
- Physical tamper detection, hardware durability and railway operational performance remain unverified.

### 9.3 Data and Security Considerations

- Initial development will use synthetic test data.
- No real passenger, employee or confidential railway data will be used without authorization.
- Authentication, access control, data validation and secure communication will be developed and tested.
- Event history will be designed to resist unauthorized modification.
- Location and timestamp data will identify simulated values wherever applicable.

## 10. Document Maintenance

This document will be updated throughout development.

| Version | Date | Change |
|---|---|---|
| 1.0 | 02 January 2027 | Initial requirements mapping based on the official problem statement. |

**Document Owner:** RailSecure Development Team