# Leads: proving the bids were accepted, and what happened after

Written 11 Dec 2026. Priorities: ★★★ settles the question, ★★ strong support, ★ background. "Indian connection" means the site refuses or breaks for requests from this machine. A URL marked (check) is from memory and not opened from here.

## 0. Bids to prove (from findings.md)

| Bid | Buyer | Item | Award status held |
|---|---|---|---|
| GEM/2026/B/7172473 (+ RA GEM/2026/R/647936) | NIA | Cellebrite Premium | Award known (IFF + your screenshots): ₹4,97,99,515 |
| GEM/2026/B/8069531 | FSL Rohini | MSAB XRY Pro ×2 | Contract known (IFF): GEMC-511687760885839, ₹4,58,72,000 |
| GEM/2026/B/8066220, 8065866 | FSL Rohini | Oxygen ×2; Oxygen renewal ×4 | none |
| GEM/2024/B/5558001 | NFSU | Document examination system (HM waiver 15.10.2024) | none |
| GEM/2024/B/5077489 | NFSU | Mobile/cloud extraction (with MII preference) | none |
| GEM/2026/B/7339828 | NFSU Bhopal | Academic mobile forensic lab (waiver 07.01.2026) | none |
| GEM/2026/B/7640681, 7797629, 8047243, 8053471, 8149114 | NFSU (Women Safety Division) | Mobile forensic tools | none |
| GEM/2026/B/7657702, 7953310 | Indian Navy | Cellebrite Inseyets | none |
| GEM/2026/B/7971176 | HP Directorate of Forensic Services | Cellebrite Inseyets | none |
| GEM/2026/B/8208078; 8240455 | Chhattisgarh SFSL | Inseyets "40 unlocks"; XRY Pro | none |
| GEM/2026/B/7890943 (+ RA GEM/2026/R/732366); 7645190 | Indian Army | Digital Collector renewal; Oxygen | none |
| GEM/2025/B/6658848 | Kerala Home Dept | UFED 4PC / Touch renewal | none |
| GEM/2026/B/8130148, 8130474 | Gujarat DFS | Unbranded extraction, 17 + 8 licences, ₹9.18 cr + ₹1.84 cr est. | none |
| NIT-413 (wbtenders) | Kolkata Police | XRY, Axiom, Oxygen under "Nirbhaya Project" | none |
| SFIO contract GEMC-511687772082761 | SFIO | Cellebrite Digital Collector | Contract known (IFF) |

## A. GeM itself: award, contract, delivery (no RTI needed) ★★★

1. **Bid result page.** At https://bidplus.gem.gov.in/all-bids, search each bid number and open "Bid/RA status" or "View Bid Results" (Indian connection). After the financial evaluation it lists every bidder, the technical result, the price and L1. The technical result usually shows the **offered make/model**, which names the brand for the unbranded bids (Gujarat, Tamil Nadu, Bihar, NFSU).
2. **Reverse-auction result.** Where an RA number exists (NIA R/647936, Army R/732366), the RA result gives the final price and seller.
3. **Contract PDF.** Search by bid number or seller name at https://gem.gov.in/view_contracts (check; captcha). A GeM contract (GEMC-…) is the proof of award: buyer office, consignee, seller, brand, model, country of origin, unit price, quantity and delivery date. IFF got two contracts this way (Rohini XRY, SFIO). Save each as PDF.
4. **"View Document" approvals on each bid.** Link pattern `bidplus.gem.gov.in/bidding/bid/downloadMseMiiDoc/<id>/<n>.pdf` (lead L4). Gives the exemption approval actually uploaded: NIA 7172473, 5558001, 7339828, 8053471.
5. **Corrigenda and bid-extension notices.** These show re-tenders (Maharashtra 7955327 vs 8189387; Tamil Nadu 8054165 vs 8054579), cancellations and spec changes. They are on the same bid page.
6. **Seller pages.** On GeM, a seller's past orders and ratings can show further contracts for the same buyers. Seller names known so far: Themis Forensics, Lab Systems, Bhavi Commtech, Nextechno Gen, TNS Networking, Alibi Global, 3rd Eye Techno, Pelorus.
7. **Paid aggregators that carry GeM results** (BidAssist, Tender247, TendersOnTime and similar). These are an alternative if GeM won't open; the other session found one that "carries award results" but blocks automated reading. Use one result from them only as a pointer, then confirm on GeM.
8. **Internet Archive.** Try `web.archive.org/web/*/bidplus.gem.gov.in/showbidDocument/<id>*` and `…/bidding/bid/getBidResultView/*` (check) for archived bid and result pages.

## B. Non-GeM portals ★★★

9. **Kolkata NIT-413:** at https://wbtenders.gov.in/nicgep/app use "Results of Tenders" and "Tender Status" (captcha; Indian connection). The AOC (award of contract) gives vendor and value per item, because "Item-wise selection will be done". Also search Kolkata Police tenders for "Nirbhaya" and "Safe City" to see how earlier tenders described their funding.
10. **CPPP:** https://eprocure.gov.in/cppp/ for "Results of Tenders"/AOC from central buyers (NCB, ED, BSF, CFSLs) that don't use GeM.
11. **State portals** for State labs that tender outside GeM: Karnataka (kppp), Himachal (hptenders), Kerala (etenders), Telangana and Maharashtra, each with a "Results of Tenders"/AOC page.

## C. After the award: proof of delivery and use ★★

12. **GeM delivery and payment records:** the CRAC (Consignee Receipt and Acceptance Certificate), the installation report and the bill or payment status. These sit in the buyer's GeM account and are not public; ask for them by RTI (section F). A CRAC is the strongest proof the tool was delivered and accepted.
13. **Court orders after the award date** that name the tool and lab. Extend the Indian Kanoon searches (https://indiankanoon.org) with date filters after each award date. Search terms: "Inseyets", "XRY Pro", "Axiom Cyber", "Oxygen Forensic", "Digital Collector", "Physical Analyzer", with the lab name (FSL Rohini, RFSL Dharamshala, SFSL Raipur, DFS Gandhinagar, NFSU). Also the eCourts case status pages (https://services.ecourts.gov.in) for chargesheets that cite FSL reports.
14. **FSL reports and lab annual reports.** State forensic directorates (Gujarat DFS, Maharashtra DFSL, Delhi FSL) and CFSL publish annual reports or citizen charters listing instruments and cases examined per division.
15. **NFSU annual report and audited accounts.** NFSU is an Institution of National Importance under MHA. Its annual report and audited accounts are laid in Parliament. The fixed-asset or intangible-asset schedule shows software additions by year. Look in the Parliament Library or the "Papers laid on the Table" lists on https://sansad.in. CAG's Separate Audit Report on NFSU, if one exists: https://cag.gov.in.
16. **Training and course notices** showing a tool in use. Examples: NFSU or police-academy course outlines ("hands-on with Cellebrite/XRY"), Cellebrite or MSAB certification training held in India, and vendor or trainer LinkedIn posts naming the lab or university.
17. **Vendor and reseller announcements:** "successfully deployed at…" posts, partner pages and case studies from Themis Forensics, Lab Systems, Bhavi Commtech and others.

## D. Money trail ★★

18. **Union budget, MHA demand for grants.** On https://www.indiabudget.gov.in, see the Expenditure Budget and Notes on Demands for Grants. Lines to look for: "Safety of Women" umbrella, "National Forensic Infrastructure Enhancement Scheme", "Modernisation of Forensic Capacities", NFSU grants. Gives yearly outlays and actuals.
19. **Parliamentary Standing Committee on Home Affairs, Demands for Grants reports** (Rajya Sabha committee pages). These often discuss Safe City and forensic-scheme spending, with MHA's written replies.
20. **CAG.** Search https://cag.gov.in for audits of the Nirbhaya Fund, Safe City, police modernisation (West Bengal, Delhi, Kerala) and NFSU accounts. Lead L12 stays open for the Nirbhaya Fund audit.
21. **State budgets and assembly papers.** West Bengal Home (Police) demand, for the Kolkata Safe City State share and budget head; Delhi Home Department outcome budget, for FSL Rohini.
22. **Utilisation certificates.** These sit in the MHA–State Safe City and SFSL-scheme files; RTI only (section F).

## E. Vendor and supply-chain side ★★

23. **Import records.** Indian customs data aggregators (Volza, Seair, Eximpedia; paid, with free previews) searched for "Cellebrite", "MSAB", "XRY", "Oxygen Forensic" and "Magnet". They show the Indian importer (distributor), date, quantity and declared value, and sometimes the end user. Shipment dates matched to award dates are good corroboration.
24. **Company filings (lead L13, your login)** on https://www.mca.gov.in for the GeM sellers: annual returns and financial statements (revenue jumps in the award year), directors, related parties, and charges (bank guarantees for PBG/EMD).
25. **Cellebrite SEC filings** (20-F and 6-K) on EDGAR (https://www.sec.gov). Look for India or APAC revenue, mentions of government customers, the export-control policy and the list of countries it has stopped selling to. You already have the 20-F (L15); look at the 6-Ks after the award dates.
26. **MSAB annual reports** (Nasdaq Stockholm; MSAB investor-relations page) for India and APAC sales and distributor mentions.
27. **Israeli side.** Cellebrite sales need Israeli export approval for some items. Israeli human-rights lawyer Eitay Mack has petitioned over Cellebrite sales to several countries; ask whether India has come up.

## F. RTIs (all after award) ★★★

RTI Act 2005: fee ₹10 (waived for BPL applicants). Central bodies via https://rtionline.gov.in; State bodies by post unless the State has an online portal. First appeal after 30 days, then CIC or SIC. Under Section 24 and the Second Schedule, **CBI, BSF and some other security bodies are exempt** except for corruption or human-rights allegations; check whether a body is listed before filing. Defence bodies are not exempt but will cite s.8(1)(a).

Standard request for each buyer (adapt the bid number):
> For GeM bid [number]: (a) copy of the GeM contract(s) issued; (b) the technical and financial evaluation reports and the bid result; (c) the Consignee Receipt and Acceptance Certificate(s), installation or inspection report(s), and bill/payment details, including amounts and dates paid; (d) the approval or note-sheet for exemption from the Public Procurement (Preference to Make in India) Order, if any; (e) the budget head or scheme from which payment was made.

28. **NFSU** (PIO, NFSU Gandhinagar): every procurement made under MHA approvals No. 23011/14/2024-WS-III dated 15.10.2024 and 07.01.2026, giving item, contract number, vendor, amount, date and campus; plus the standard request for 5558001, 7339828, 8053471, 8149114, 7640681 and 7797629. Also: the funding source for these purchases (whether any is under Nirbhaya Fund or "Safety of Women" heads).
29. **MHA, Women Safety Division:** file notings for the 15.10.2024 and 07.01.2026 approvals and the list of items approved in 2026. Did the division forward these exemptions to DPIIT or the Public Procurement Division? The component list, release orders and UCs for Safe City Kolkata (FY 2024-25: 25.00; 2025-26: 1.97, LS Q299). Is mobile forensic software an approved component under Safe City or the SFSL scheme?
30. **MHA, Police Modernisation Division (Procurement Wing):** the file for the NIA exemption (UO dated 20.08.2025, approval 20.01.2026), and the "two cases" of Delhi Police exemptions in RS Q3117 (items, vendors, dates).
31. **DPIIT (Public Procurement Division):** exemptions under para 14 of the PPP-MII Order reported by MHA and its bodies since 2020, and any complaints about MII exemptions for forensic tools.
32. **Kolkata Police** (PIO, Lalbazar): the sanction, budget head, award and supply orders for NIT-413 items 15–17, and whether spending is booked to Safe City under the Nirbhaya Fund.
33. **Delhi Police / GNCTD Home (FSL Rohini):** the standard request for 8069531, 8066220 and 8065866, and for earlier UFED purchases. The CIC orders already show an RTI applicant got as far as an appeal on FSL Delhi's UFED purchase files; read those orders for which questions worked.
34. **State forensic directorates:** Gujarat (8130148, 8130474), Maharashtra (7954956, 7955045, 7955327, 8189387), HP (7971176), Chhattisgarh (8208078, 8240455, 8064952, 8203397), Tamil Nadu Police (8054165/8054579), Bihar (8146436), Odisha (8029522, 8156391), Kerala (6658848, 8038491, 8168122, 8303926).
35. **NIA:** check its Second Schedule status first. If it is exempt, use MHA (item 30) instead.
36. **Ministry of WCD** (Nirbhaya Fund nodal): Empowered Committee minutes approving or revising Safe City Kolkata and the SFSL scheme, with the component lists.

## G. Parliament and State legislatures ★★

37. **Follow-up question through an MP.** RS Q3117 was asked by Saket Gokhale. A follow-up could ask about exemptions to NFSU and NIA since 2020, with items and vendors, and whether any Nirbhaya Fund or "Safety of Women" money paid for mobile forensic software. Answers are on https://sansad.in.
38. **Assembly questions:** West Bengal (Kolkata Safe City spending), Kerala (Police UFED renewals), Delhi (FSL Rohini purchases). Search existing answers first.
39. **Existing answers already mined** (sections 1c–1e, R1, R2) for the money tables.

## H. People and use ★

40. **Defence lawyers** in cases where the 53 court orders name the tool, especially the Bombay HC demand for ".ufd or .ufdr files" and the HP order where three tools failed.
41. **Digital-rights and forensic experts:** IFF (credit and compare), SFLC.in, Amnesty Security Lab (ask whether they have documented Indian Cellebrite cases), and independent forensic examiners.
42. **Women's-rights groups that track the Nirbhaya Fund**, for their view on fund use for surveillance tools.
43. **Former FSL or NFSU staff** on how the tools are used, which cases, and whether waivers are routine.

## I. Right of reply (before publishing) ★★★

44. Written questions with a deadline to: MHA (Women Safety Division and PM Division), NFSU, NIA, Kolkata Police, Delhi Police/FSL Rohini, and each vendor named in a contract (Themis Forensics, Lab Systems), plus Cellebrite, MSAB, Magnet and Oxygen. A non-reply is reportable.

## Fastest order of work
1. GeM bid results and contracts for the bids in section 0 (A1–A3), from an Indian connection. This is one session's work and settles most "was it awarded" questions.
2. wbtenders AOC for NIT-413 (B9).
3. File RTIs 28, 29 and 32 the same week. NFSU, the MHA Women Safety Division and Kolkata Police carry the Nirbhaya question.
4. Court-order sweep after the award dates (C13), which can run from here.
