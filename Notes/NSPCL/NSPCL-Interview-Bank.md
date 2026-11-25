# NSPCL — Sr. Asst. Engineer (IT/ERP) · Interview Bank

**Interview:** last week of Dec 2026 / first week of Jan 2027 (tentative; exact date by email) · **Weight:** 15% of final, with a minimum qualifying mark · **Seats:** UR 1 + OBC-NCL 1 · Shortlisted: 10 (you are #10)
**Method:** read each answer *aloud* in 30–60 s. A question is "done" only if you can answer without notes. Mark ✅/🟡/❌ and redo ❌ the next day.
**Confidence tags:** answers below are standard textbook points (Confirmed as general knowledge). What NSPCL actually asks and which ERP it runs is **Inferred**; confirm from your exam memory (§A) and nspcl.co.in.

---

## §A · ERP questions you remember from the 25 Oct paper (Step 0, fill this first)
> Write every ERP / enterprise-systems question you remember, with options if possible. This decides how deep section D goes.

| # | Question (as remembered) | Options / your answer | Correct? |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |

---

## §B · The 5 stories (90 s each, STAR: situation · task · action · result)
Source of truth: `Resume-Berkadia.tex`. Fill in numbers before 6 Dec.
1. **Berkadia:** a Java/service problem you solved (what broke, what you did, result).
2. **UCO Realty:** maker–checker workflow (draft → approve, roles, audit trail).
3. **Production/UAT issue** under pressure (the AGM-style demand for a live system and the UAT.Dev → DCAC → CR → Signoff → PT.VA → SRC.Code → Go-Live pipeline).
4. **Learning something new fast** (Java at UCO, using AI tools, and how you verify).
5. **A disagreement or mistake** and what you changed.

**The AI-assistance answer (rehearse until calm):** "I use AI tools as a pair programmer. I read and trace every change, run it, and test the edge cases; I can explain each line of what I ship. When I didn't know something I learned it from the code and docs, not only the tool." Then back it with one concrete example you really did.

---

## §C · HR round (6 answers)
| Question | Direction |
|---|---|
| Why PSU / why NSPCL? | Technical depth in a core-sector company, stability, ERP-led operations at a power utility (NTPC–SAIL JV). **Not** "I hate the bank." |
| Why leave a bank 2 months after joining? | Role fit and technical growth: you want to work on enterprise systems and ERP in an operations-heavy company. Be honest, calm, no complaints about people. |
| The bond (₹5L, 4 years) | "I read it and I'm comfortable." Do not argue about it. |
| Relocation / plant postings | "Yes, I'm willing." (Confirm sites on nspcl.co.in: Inferred Durgapur, Rourkela, Bhilai.) |
| NOC | "I have applied through the proper channel," once true. Keep the email trail. |
| Strengths / weaknesses / 5 years | Strength: debugging and tracing real systems. Weakness: real SAP exposure, and your plan to fix it (this prep). 5 yrs: owning an enterprise application area at NSPCL. |

---

## §D · ERP and enterprise systems (the centre of gravity)

### D1 · Basics
1. What is ERP? → Integrated suite of modules over one shared database that runs core business processes in real time; one source of truth.
2. Benefits and drawbacks? → Integration, visibility, standard processes, lower duplication / High cost, long implementation, customisation difficulty, change resistance.
3. ERP vs legacy standalone systems? → Silos and duplicate data vs integrated real-time data.
4. What is an enterprise system? Examples? → ERP, CRM, SCM, HRMS, BI / data warehouse, EAM.
5. On-premise vs cloud ERP? → Capex and control vs opex, faster updates, less customisation.
6. Name major ERP products. → SAP (ECC, S/4HANA), Oracle (EBS, Fusion), Microsoft Dynamics, Infor, Workday.

### D2 · Architecture (SAP-style, Inferred)
7. Three-tier architecture? → Presentation (SAP GUI / Fiori / browser), application servers (business logic), database (HANA / Oracle).
8. SAP R/3 → ECC → S/4HANA? → Client-server ERP → enhanced suite → in-memory HANA-based, simplified data model, Fiori UI.
9. What is SAP NetWeaver / Basis? → Technology platform and administration layer: users, jobs, transports, monitoring.
10. System landscape DEV → QAS → PRD, and why? → Develop, test, run live; changes move by transport so production is never edited directly.
11. What is a client in SAP? → A self-contained unit within a system, with its own master data and users.
12. What is a transport request? → Package of changes (config/code) moved between systems in the landscape.
13. What is SAP HANA? → In-memory column-store database, much faster analytics and transactions.
14. RFC, BAPI, IDoc, OData? → Remote call / standard business API / asynchronous document exchange / REST-style data service.
15. Why do ERP systems use role-based access? → Segregation of duties, least privilege, audit.

### D3 · Modules, each with a power-plant example
16. FI / CO → general ledger, AP/AR, costing; billing and cost control of a plant.
17. MM → procurement, inventory; coal, oil and spares purchase, store issue.
18. SD → sales and billing; billing of power to beneficiaries (PPA-based).
19. PP → production planning; limited in a plant, but used for planning.
20. **PM** → maintenance orders, equipment master, notifications; outages and preventive maintenance of turbines and boilers.
21. HCM/HR → payroll, attendance, leave; employee lifecycle.
22. PS → project systems; capex projects and capacity additions.
23. QM / WM → quality inspection / warehouse.
24. How do FI and MM integrate? → A goods receipt creates a financial posting automatically.

### D4 · Data and flows
25. Master vs transaction data? → Rarely changing (vendor, material, equipment) vs created in business events (PO, invoice).
26. Organisational structure? → Client → company code → plant → storage location; purchasing org/group.
27. **Procure-to-Pay:** PR → PO → GR → IR (invoice receipt) → payment. Say it aloud with a spare-part example.
28. **Order-to-Cash:** sales order → delivery → billing → payment.
29. Three-way match? → PO vs goods receipt vs invoice.
30. What is a document flow / audit trail? → Linked documents for traceability.

### D5 · Implementation
31. ERP implementation lifecycle? → Preparation, business blueprint, realisation, final preparation, go-live and support (ASAP / SAP Activate phases).
32. Business Process Re-engineering (BPR)? → Redesigning processes to fit best practice before/during implementation.
33. Configuration vs customisation? → Settings within standard vs custom code; prefer configuration.
34. Data migration approach? → Cleanse, map, load (LSMW / migration cockpit), reconcile.
35. UAT and cutover? → Business testing before go-live; plan for freezing the old system and starting the new.
36. Big-bang vs phased vs parallel? → Pros and risks of each.
37. Why do ERP projects fail? → Poor requirements, weak sponsorship, resistance, too much customisation, bad data, weak training.
38. Change management? → Training, communication, champions, support after go-live.
39. Roles of an ERP/IT officer in a plant company? → Support users, manage master data and access, coordinate with vendors, keep interfaces and security healthy.

### D6 · Scenarios (practise aloud, 2 min each)
40. Design procure-to-pay for a spare part in a power plant.
41. A user can't post a goods receipt. Walk through your diagnosis.
42. Month-end close is slow. What do you check?
43. A new plant must be added to the ERP. What changes?
44. Two systems must exchange data nightly. How do you design the interface and handle failures?
45. Bridge: explain UCO Realty's maker–checker and how it resembles ERP approval workflows.

---

## §E · Cyber security
46. CIA triad? → Confidentiality, integrity, availability.
47. Symmetric vs asymmetric encryption? → One shared key (AES) vs public/private pair (RSA, ECC); asymmetric to exchange keys, symmetric for bulk data.
48. Hashing vs encryption? → One-way, fixed length vs reversible with a key; hashing for passwords (salted).
49. Digital signature? → Hash signed with the private key; verifies integrity and origin.
50. TLS handshake in brief. → Hello, certificate check, key exchange, session keys, encrypted traffic.
51. What is a certificate / CA? → Binds a public key to an identity, signed by a trusted authority.
52. Authentication vs authorisation? Give MFA. → Who you are vs what you may do; two or more factors.
53. SQL injection and prevention. → Untrusted input in a query; use parameterised queries, validation, least privilege.
54. XSS and CSRF; differences and prevention. → Script injection in pages (escape output, CSP) vs forged requests with the user's session (CSRF tokens, SameSite).
55. OWASP Top 10 examples. → Broken access control, cryptographic failures, injection, insecure design, misconfiguration, vulnerable components, auth failures.
56. Firewall, IDS, IPS, VPN, DMZ. → Packet/application filtering; detect; detect and block; encrypted tunnel; exposed network segment.
57. Common attacks: phishing, ransomware, DDoS, MITM. → Know a definition and one control each.
58. Patch management and backups. → Regular updates; offline/immutable backups, tested restore.
59. Least privilege, defence in depth, zero trust. → One sentence each.
60. **Plant context (Inferred):** OT/ICS (SCADA, DCS) security — separate IT from OT networks, restrict remote access, monitor, patch carefully. Say you understand the idea, not that you've done it.

---

## §F · Databases / SQL
61. Normal forms 1NF–BCNF with an example.
62. ACID; isolation levels; dirty/non-repeatable/phantom reads.
63. Primary key vs candidate vs foreign key; integrity constraints.
64. Inner vs left vs right vs full join. Write them from memory.
65. GROUP BY vs HAVING; subquery vs join; correlated subquery.
66. Second-highest salary (3 ways: LIMIT/OFFSET, subquery, DENSE_RANK).
67. Index: B+ tree, clustered vs non-clustered; when an index hurts.
68. Transaction, commit, rollback, deadlock in DB, 2PL, serialisability.
69. Delete vs truncate vs drop. View vs materialised view. Stored procedure vs function.
70. ER model: entity, weak entity, cardinality, mapping to tables.

## §G · OS
71. Process vs thread; context switch; PCB.
72. Scheduling: FCFS, SJF, RR, priority; starvation and aging.
73. Deadlock: four conditions; prevention, avoidance (Banker's), detection.
74. Semaphore vs mutex; producer–consumer; race condition; critical section.
75. Paging vs segmentation; page fault; TLB; thrashing.
76. Page replacement: FIFO, LRU, Optimal; Belady's anomaly.
77. Virtual memory; demand paging. File systems: inode, FAT, directory structure.
78. IPC: pipes, message queues, shared memory, sockets. System call vs library call.

## §H · Networks
79. OSI vs TCP/IP layers and one protocol per layer.
80. TCP vs UDP; 3-way handshake; flow vs congestion control.
81. IP addressing, subnetting (do two examples), CIDR, NAT, DHCP, ARP.
82. Routing: distance vector vs link state; RIP, OSPF, BGP.
83. Fragmentation (MTU, offset). DNS resolution steps. Switch vs router vs hub.
84. HTTP vs HTTPS; what happens when you type a URL and press Enter.

## §I · Data structures and algorithms
85. Array vs linked list; stack and queue applications; circular queue.
86. BST operations and complexity; AVL/rotations idea; heap (insert, delete, heapify); hash table, collisions.
87. Graphs: BFS/DFS, Dijkstra, Kruskal/Prim, cycle detection, topological sort.
88. Sorting complexities and when to use which; stability; in-place; quicksort worst case.
89. Asymptotic notation; recurrence solving (master theorem); dynamic programming vs greedy vs divide and conquer, one example each.

## §J · Programming (C, Python, OOP) and web
90. C: pointers, pointer arithmetic, `sizeof` vs `strlen`, storage classes, memory leak, dangling pointer, `malloc` vs `calloc`.
91. Python: mutable vs immutable, `is` vs `==`, list vs tuple, decorators, generators, GIL, default mutable argument trap.
92. OOP: four pillars, overloading vs overriding, abstract class vs interface, constructors, `static`, SOLID in one line each.
93. HTML5 semantic tags, CSS box model, specificity.
94. HTTP methods and idempotency (GET/PUT/DELETE idempotent, POST not); status codes (200, 201, 301, 400, 401, 403, 404, 500).
95. MVC: model, view, controller; map to Spring (controller → service → repository → JSP). Trace one real request from UCO Realty aloud.
96. REST vs SOAP; session vs cookie vs token; stateless.

---

## §K · Questions to ask the panel (pick 2)
- "What does the IT/ERP team's first year look like for a new Sr. Assistant Engineer?"
- "Which ERP modules and which version does NSPCL run, and where is the team based?"

## Prep log
| Date | Section done | ✅ | 🟡 | ❌ | Notes |
|---|---|---|---|---|---|
| | | | | | |
