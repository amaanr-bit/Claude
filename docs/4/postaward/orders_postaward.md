# Post-award check: court orders naming phone-extraction tools (Indian Kanoon, searched 11 Dec 2026)

Data: `orders_postaward.csv` (4 new orders). Saved pages: `search_<term>_p<N>.html` and `doc_<id>.html` in this folder.
Each quote in the CSV was checked by script against the saved page text (whitespace normalised).

## New orders (not in docs/4/orders.csv or docs/4/extra/orders_extra.csv)

| Doc id | Order date | Court | Lab / agency (as the order says) | Tool and version as written | When the extraction was done (per order) |
|---|---|---|---|---|---|
| [117748545](https://indiankanoon.org/doc/117748545/) | 2025-02-24 | Delhi District Court (Karkardooma) | FSL Rohini | Universal Forensic Extraction Device; Oxygen Forensic Detective Tool (no versions) | exhibits received 06.05.2022 |
| [125324623](https://indiankanoon.org/doc/125324623/) | 2025-09-09 | Delhi District Court (Karkardooma) | FSL Rohini (Cyber Forensic Division report dated 23.12.2021) | Oxygen Forensic Detective software (no version) | report 23.12.2021 |
| [49912367](https://indiankanoon.org/doc/49912367/) (also 87248603) | 2025-09-23 | Himachal Pradesh High Court | SFSL Junga (PW77) | XRY version 6.14 | report Ext. PW77/E dated 19.8.2016 |
| [156337854](https://indiankanoon.org/doc/156337854/) | 2026-08-14 | Karnataka High Court | "the Forensic Science Laboratory" (not named further) | MSAB XRY ver.10.6.0; MSAB XAMN 7.6.0; Forevid ver.1.2.1 | not stated |

Quotes:
- 117748545: "PW15 analyzed mobile 65-B of I.E. phones with different softwares namely Act); Universal Forensic Extraction Device Ex.PW15/ & Oxygen Forensic Detective Tool." (two-column layout; margin labels are interleaved in the sentence as printed). The lab is identified in the same passage: "On 06.05.2022 she was working as Ex.PW15/A Neelam Junior Forensic/Assistant Chemical & Examiner in FSL Rohini."
- 125324623: "PW9 Gaurav Sharma deposed that the Samsung mobile phone (Ex. MP1) was forensically analyzed using Oxygen Forensic Detective software." The order says the phone was "sent to FSL Rohini for extraction of the data contained therein".
- 49912367: "The data was extracted with XRY version 6.14." and "it was not possible to extract data from the mobile phones marked Ext. IA and Ext. -3 with XRY version 6.14."
- 156337854: "The Vivo mobile phone marked as D1 was subjected to Forensic acquisition using MSAB XRY ver.10.6.0 and the digital data were analyzed using forensic software MSAB XAMN 7.6.0, and Forevid ver.1.2.1."

## Matches to tendered buyers

**None qualify.** No new order shows a listed buyer using a listed tool with an order date after that buyer's bid date.

- FSL Rohini (XRY Pro and Oxygen bids, Sep 2026): both FSL Rohini orders (117748545, 24 Feb 2025; 125324623, 9 Sep 2025) are dated before the Sep 2026 bids. The extractions they describe took place in 2021-2022. My note: they show FSL Rohini was already using Oxygen Forensic Detective by 2021-2022. That fits a renewal bid, but it is not evidence of an award.
- Himachal Pradesh (Inseyets bid, 2026): 49912367 is dated Sep 2025, before the bid. It names XRY 6.14 (2016), not Inseyets. Junga is the state FSL, not RFSL Dharamshala or Mandi.
- Karnataka (156337854): Karnataka is not on the buyer list.
- No new order names NFSU with a phone-extraction tool. NIA, CBI, SFIO, Chhattisgarh, Gujarat DFS, Maharashtra, Kerala, West Bengal, Tamil Nadu, Bihar, Odisha, Navy and Army produced no new hits either.

Related but outside the criteria: Jharkhand HC, Lakhan Kumar Verma v. Union of India through CBI, 14 Jul 2026, Cr. Appeal (DB) 1578 of 2022 ([58912746](https://indiankanoon.org/doc/58912746/); also docs 47977133, 7949223, 163043797). NFSU Gandhinagar (PW42) analysed CCTV and video exhibits, not a phone: "The Exhibits were thoroughly examined and enhanced by using the forensic tool "AMPED FIVE Professional version 10039" and enhanced frames were analyzed. "FTK imager version ADI4.5.0.3" was used to create the working copy of Exhibits received". The parcel was received in NFSU on 03-09-2021, and the report is dated 24-09-2021. Neither tool is on the phone-extraction list.

My note, on already-held orders only. These are taken from the agency and tool columns of the existing CSVs and were not re-read in this pass; compare their dates with the bid dates:
- FSL Rohini: 80383032 (24 Sep 2026, UFED).
- NIA "Cellebrite report": 184995818 (29 Jun 2026), 42899761 (28 Jul 2026), 169300947 (5 Aug 2026).
- Cyber Forensic Lab, Raipur, Chhattisgarh (UFED 7.66 / 7.72): 108612536 (14 Jul 2026), 167999338 (3 Nov 2026).

## Counts per search (listed / already held, skipped / read in full)

| Search (formInput) | Listed | Held, skipped | Read | New orders |
|---|---|---|---|---|
| Inseyets fromdate:1-1-2025 | 0 | 0 | 0 | 0 |
| "Cellebrite Premium" fromdate:1-1-2025 | 1 | 1 | 0 | 0 |
| "Physical Analyzer" fromdate:1-1-2025 | 3 | 2 | 1 | 0 (5727784: "physically analyzing" samples, BARC) |
| "Digital Collector" fromdate:1-1-2025 | 0 | 0 | 0 | 0 |
| XRY fromdate:1-1-2025 | 10 | 2 | 8 | 2 (49912367, with 87248603 as a copy of the same judgment; 156337854) |
| XAMN fromdate:1-1-2025 | 1 | 0 | 1 | 1 (156337854) |
| MSAB fromdate:1-1-2025 | 1 | 0 | 1 | same order as XAMN (156337854) |
| Axiom Magnet fromdate:1-1-2025 | 0 | 0 | 0 | 0 |
| Axiom forensic fromdate:1-1-2025 | 13 | 0 | 13 | 0 (all "axiom" as a word, or "M/s Axiom Landbase") |
| "Oxygen Forensic" fromdate:1-1-2025 | 3 | 1 | 2 | 2 (117748545, 125324623) |
| UFED fromdate:1-1-2025 | 129 | 18 | 111 | 0 |
| Belkasoft / MOBILedit / Elcomsoft / Passware fromdate:1-1-2025 | 0 each | 0 | 0 | 0 |
| "National Forensic Sciences University" UFED / Cellebrite / XRY (no date) | 0 each | 0 | 0 | 0 |
| "National Forensic Sciences University" Oxygen (no date) | 4 | 0 | 4 | 0 (Jharkhand CBI case; "oxygen" is medical) |
| Extra: Cellebrite fromdate:1-1-2025 | 12 | 10 | 2 | 0 (duplicates of held 42573768) |
| Extra: Celebrite fromdate:1-1-2025 | 1 | 1 | 0 | 0 |
| Extra: "National Forensic Science University" + UFED/Cellebrite/XRY/Oxygen; NFSU + same | 0 / 0 / 0 / 4 | 0 | same 4 Jharkhand docs | 0 |

Unique documents across all searches: 164. Of these, 23 were already held and 141 were read.

Excluded after reading:
- UFED: 109 of the 111 are stemming or OCR false hits. Indian Kanoon matched "UFE"/"ufe": a sentence for "' UFE '", "Chassis No. UFE", "HDFC Ufe Insurance", and OCR noise in scanned AP HC, consumer forum and ITAT pages. These include about 40 copies each of "Andhra Pradesh Public Service ... vs D Nltln" (26 Nov 2025) and "Om Manjula Ravi vs Income Tax Officer" (21 Jul 2026). None of these pages contains the string "ufed".
- UFED: the other 2 (172460680, 66791957) are identical copies of the held CIC orders 75101249 and 125397042 (Amarpal Singh RTI on FSL Delhi purchase files).
- XRY: 136218870 (garbled PDF text), 162715158 ("XRY" in an X-ray bill number), 140977946, 7090240 and 192986640 (OCR noise).
- Cellebrite: 51287776 and 179410258 are identical copies of the held 42573768 (Vineeta Burman, Calcutta HC).

Already held (in orders.csv / orders_extra.csv), skipped: 107186266, 108612536, 109135571, 115944887, 119833544, 125397042, 126782228, 129403926, 132681838, 149367715, 161758866, 167219511, 167999338, 169300947, 184995818, 42573768, 42775239, 42899761, 60778611, 7122555, 7487033, 75101249, 80383032.

## Not obtained / limits

- No captcha, block or HTTP error was met. No search reached the 400-result cap (largest: UFED, 129).
- 113 of the 141 doc pages were copied from earlier downloads in docs/4/ and docs/4/extra/ rather than refetched, to save requests. 28 were fetched fresh, one request every 3.5-5 s.
- Indian Kanoon stems search terms ("UFED" matches "UFE"), so most UFED results are noise. Scanned (OCR) judgments in which a tool name is garbled cannot be found by these searches.
- The "Axiom" searches used plain AND (Axiom Magnet; Axiom forensic). "Axiom Magnet" returned 0.
- Indian Kanoon covers only a fraction of trial-court orders, so absence here is not evidence of absence.
- Possession is not award: an order showing a tool at a lab corroborates that the lab held that tool at the time of extraction. It does not show that any specific bid was awarded.
