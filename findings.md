# Findings

Working file. Updated as each item is finished. Every figure below is quoted from a downloaded file in `./docs/`.
Sections marked IN PROGRESS are not finished.

## Download log (first pass, 7 Dec 2026)

| Item | URL | Result |
|---|---|---|
| RS Q1520 (12 Mar 2025) | rsdebate.nic.in/bitstream/123456789/757376/1/PQ_267_12032025_U1520_p330_p334.pdf | NOT OBTAINED. The link redirects (HTTP 302) to `https://sansad.in/rs/debates/officials`, a page that carries a CAPTCHA. Stopped. |
| RS Q399 (3 Dec 2025) | mha.gov.in/MHA1/Par2017/pdfs/par2025-pdfs/RS03122025/399.pdf | NOT OBTAINED. HTTP 403 "Access Denied" from the site's edge server. Stopped. |
| Standing Committee on Defence, 9th report | eparlib.sansad.in/bitstream/123456789/2989702/1/18_Defence_9.pdf | NOT OBTAINED. Connection reset by the server, twice. Stopped. |
| Amnesty "Made in India" | amnesty.org | Downloaded: `docs/2/Amnesty_ASA2013272026.pdf` (42 pages) |
| HAL annual report 2024-25 | stockdiscovery.s3.amazonaws.com | NOT OBTAINED from this link. HTTP 403 "AccessDenied" (the file is not public on that storage bucket). |
| BEL annual report 2024-25 | bel-india.in | NOT OBTAINED. The site's security certificate could not be verified from here; I did not bypass the check. |
| Hyderabad Safe City tender | medianama.com | Downloaded: `docs/2/Hyderabad-police-tender.pdf` (89 pages) |
| Kolkata Police NIT-413 | kolkatapolice.gov.in | NOT OBTAINED. Connection reset by the server, twice. Stopped. |
| NFSU GeM bid, mobile forensic tool | beta.nfsu.ac.in | Downloaded: `docs/3/NFSU_GeM-Bid-Mobile-Forensic-Tool.pdf` (10 pages) |
| NFSU 66.pdf | beta.nfsu.ac.in | Downloaded: `docs/3/NFSU_66.pdf` (2 pages) |
| NFSU 67.pdf | beta.nfsu.ac.in | Downloaded: `docs/3/NFSU_67.pdf` (2 pages) |

## Task 1. Parliament answers — IN PROGRESS

## Task 2. Documents read in full — IN PROGRESS

## Task 3. NFSU bid files — DONE (three files read in full)

All three files have a text layer (not scans), so no figure here depends on text recognition.

### 3a. `docs/3/NFSU_GeM-Bid-Mobile-Forensic-Tool.pdf` (10 pages)
Link: https://beta.nfsu.ac.in/data/pdfs/tender/GeM-Bid-%20Mobile%20Forensic%20Tool.pdf

| Fact | Exact quote | Page |
|---|---|---|
| Bid number | "Bid Number : GEM/2026/B/7339828" | 1 |
| Date | "Dated: 10-03-2026" | 1 |
| Bid end / opening | "Bid End Date/Time 20-03-2026 15:00:00"; "Bid Opening Date/Time 20-03-2026 15:30:00" | 1 |
| Ministry named as buyer | "Ministry/State Name Ministry Of Home Affairs" | 1 |
| Department named as buyer | "Department Name Women Safety Division" | 1 |
| Organisation | "Organisation Name National Forensic Sciences University" | 1 |
| Office | "Office Name 382007" | 1 |
| Item | "Item Category DIGITAL FORENSIC PLATFORM SOFTWARE (Q3)" | 1 |
| Quantity | "Total Quantity 1" | 1 |
| Value | No estimated bid value is printed in the Bid Details. The only money figure is "EMD Amount 150000" (page 2). Page 4 says only: "Estimated Bid Value indicated above is being declared solely for the purpose of guidance on EMD amount..." but no value is shown above it. | 2, 4 |
| Bidder turnover | "Minimum Average Annual Turnover of the bidder (For 3 Years) 15 Lakh (s)"; "OEM Average Turnover (Last 3 Years) 60 Lakh (s)" | 1 |
| Make in India preference | "MII Purchase Preference No" | 3 |
| MII exemption: authority | "Name of Competent Authority Shri Vikas Prasad"; "Designation of Competent Authority Under Secretary to the Government of India"; "Office / Department / Division of Competent Authority Women Safety Division" | 3 |
| MII exemption: approval number | "CA Approval Number 23011/14/2024-WS-III" | 3 |
| MII exemption: date | "Competent Authority Approval Date 07-01-2026" | 4 |
| MII exemption: wording | "This tool is exempted from Public Procurement (Preference to Make in India) clause" | 4 |
| MSE preference | "MSE Purchase Preference No", with the same authority, approval number 23011/14/2024-WS-III, date 07-01-2026 and wording "This Tool is exempted from Public Procurement (Preference to Make in India) clause" | 3 |
| Consignee | "Jitendra Patel ... National Forensic Sciences University (An Institute of National Importance- Ministry of Home Affairs- GoI) Bhopal Campus, C/O Central Forensic Science Laboratory, Barkheda Bonder, Bhopal, Madhya Pradesh, 462030"; quantity 1; delivery 30 days. Page 3 also carries the line "(Nfsu Bhopal)". | 6, 3 |
| Brand | None named. The words Cellebrite, UFED, XRY, Oxygen and Magnet do not appear. The word "mobile" does not appear in the bid text either (only in the file name on NFSU's site). | whole file |
| Scheme or fund | None named. "Nirbhaya" and "fund" do not appear. | whole file |
| Technical specification | Not in this file. The bid says the binding specification is in a separate buyer upload: "Technical Specification mentioned in the Annexure X - Compliance with Technical specification will be considered as final ... and these specifications supersede GeM Specifications" | 6 |

Note: the "Women Safety Division" appears twice in this bid: as the buyer department (page 1) and as the office of the officer who approved the Make in India exemption (page 3).

### 3b. `docs/3/NFSU_66.pdf` (11 pages)
Link: https://beta.nfsu.ac.in/data/pdfs/tender/66.pdf

| Fact | Exact quote | Page |
|---|---|---|
| Type of document | NFSU's own tender enquiry, not a GeM bid. "TENDER ENQUIRY No: NFSU/PUR/ET-01(66)/UPSIFS/2024-25" | 1 |
| Date | No date is printed in the document. (The PDF file's internal creation stamp is 7 Aug 2024; that is file metadata, not a statement in the tender.) | — |
| Buyer | "NATIONAL FORENSIC SCIENCES UNIVERSITY Sector-9, Gandhinagar-382007". No ministry or department is named. "Women Safety Division" does not appear. | 1 |
| Item and quantity | "03 66 Mobile Forensic Extractor and Analysis with Cloud support 02 UPSIFS, Lucknow 2,40,000/-" (columns: Sr. No., item code, item name, qty., place of delivery and installation, E.M.D. (Rs.)) | 1 |
| Value | No estimate printed. E.M.D. Rs 2,40,000; "TENDER FEE : Rs. 1500/-" | 1 |
| Brand | None named; bidder fills in "Manufacture___ Brand___ Model___" | 2 |
| Device coverage required | "It should support more than 32,000 device profiles, 12,700 different mobile application versions and 400+ total unique applications." | 2 |
| Unlocking required | "It should support advanced unlocking capability to perform Full File-System extraction from locked Samsung Exynos FBE and FDE devices" | 3 |
| Lock bypass required | "The software should have support to bypass pattern, password and pin locks and overcome encryption challenges for a wide range of" [devices]; "It should have physical extraction method from more than 400 locked Android based devices bypassing any type of lock" | 4 |
| Delivery | "Delivery : The Director Uttar Pradesh State Institute of Forensic Science, Piparsand, Sarojini Nagar, Kanpur Road, Lucknow- 226008" | 11 |
| Who pays | "Payment: By NFSU Gandhinagar Campus" | 11 |
| Scheme or fund; Make in India | None named. No Make in India fields in this file. | whole file |

### 3c. `docs/3/NFSU_67.pdf` (6 pages)
Link: https://beta.nfsu.ac.in/data/pdfs/tender/67.pdf

| Fact | Exact quote | Page |
|---|---|---|
| Type of document | "TENDER ENQUIRY No: NFSU/PUR/ET-01(67)/UPSIFS/2024-25" | 1 |
| Date | No date printed. (File creation stamp 7 Aug 2024, metadata only.) | — |
| Buyer | National Forensic Sciences University, Gandhinagar. No ministry or department named. | 1 |
| Item and quantity | "04 67 Mobile Forensic Acquisition and Analysis Tool 02 UPSIFS, Lucknow 1,80,000/-" | 1 |
| Value | No estimate printed. E.M.D. Rs 1,80,000; tender fee Rs 1500 | 1 |
| Brand | None named; blank "Manufacture / Brand / Model" line. The specification asks for a "USB hardware dongle(CodeMeter) license". | 2 |
| Device coverage required | "The mobile forensic solution should have at least 47,000+ mobile forensic profiles." | 2 |
| Lock bypass required | "The mobile forensic solution should support bypass and recovery of lock codes for mobile devices." | 3 |
| Delivery / who pays | Same as 66: delivery to the Director, Uttar Pradesh State Institute of Forensic Science, Lucknow; "Payment: By NFSU Gandhinagar Campus" | 6 |
| Scheme or fund; Make in India | None named. | whole file |

### Task 3: Not obtained
- The buyer's technical specification for the GeM bid ("Annexure X"), and the two "View Document" exemption approvals. They are linked from the bid to gem.gov.in addresses. GeM reset my connection on the first try (see Task 5), so I did not request them.
- Your expectation of "Women Safety Division" holds for the GeM bid only. Files 66 and 67 name no ministry, department, scheme or fund.

## Task 4. Court orders — NOT STARTED

## Task 5. Tender files — NOT STARTED (waiting for go-ahead)

## Task 6. Forbes India — NOT STARTED

## Task 7. Company registry — NOT STARTED (only on your instruction, after login)

## Contradictions with figures already held — pending
