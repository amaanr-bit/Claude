# Task 3 draft: Ministry of Defence (India) Annual Reports, 2004-05 to 2025-26, and their Israel mentions

Prepared 2026-12-08. Everything below is quoted from the documents. Nothing is estimated.

## How to read this

- **PDF page** means the page number in the PDF file, counted from 1 (the same number pdftotext and pdftoppm use). The page number printed on the page is usually lower. Where it was useful, the printed number is also given ("printed p. N").
- **Source quality flags:**
  - **[TEXT]**: a born-digital text layer, quoted as extracted.
  - **[RENDERED]**: the page was rendered to PNG and the figure was checked by eye.
  - **[OCR]**: the PDF is image-only. I OCR'd it with tesseract 5.3.4 at 200 dpi, and the quote is the OCR output. Quotes marked [OCR+RENDERED] were also checked against the page image.
  - **[DECODED]**: the 2022-23 PDF's text layer uses a font with a shifted encoding: every glyph is offset by 29 code points, so it reads as gibberish (e.g. `0LQLVWU\` = "Ministry"). I decoded it mechanically, and the quoted pages were checked against rendered images.
  - **[THIRD-PARTY TEXT]**: I could not get the official PDF. The quote comes from a plain-text conversion of the report hosted at militarydoctrines.com (jandresgannon.github.io/militarydoctrines). The "page" number is a page-break segment count in that file. It is approximate and has **not** been checked against an official PDF. Confirm these before publication.
- "₹" appears as "`" in several text layers. Every rupee figure in this table was checked on a rendered page or appears as "Rs." in the text itself.

## Where the files came from

- mod.gov.in now runs as a JavaScript (Next.js) front end. Its annual-report pages (`/en/annual-report`, `/en/annual-report-archive`, `/dod/annual-reports`) return an empty HTML shell, and the report list is loaded from a backend API that needs an API key header. I did not use that API. (The tool's permission system blocked the request, and I treated it as off-limits.) Old Drupal file URLs (`mod.gov.in/sites/default/files/AR1516.pdf`, `MOD-English2007_0.pdf`, `MoDAR2018.pdf`, `AR-eng-2009.pdf`) now return 404.
- **Main source:** the Department of Defence Production site, which carries the same MoD Annual Reports as plain HTML lists:
  - https://www.ddpmod.gov.in/en/documents/annual-report (2015-16 to 2024-25)
  - https://www.ddpmod.gov.in/en/documents/annual-report/archive (2011-12 to 2014-15)
  - Copies of both list pages are saved in `listing_pages/`.
- **2025-26:** https://www.dodmod.gov.in/static/uploads/2026/09/a7246d934eda1e2d031293822d4a323f.pdf (Department of Defence site).
- **2004-05 and 2008-09:** official MoD PDFs mirrored by ETH Zurich's ISN repository (files.ethz.ch). These are third-party mirrors of the PDF, not mod.gov.in.

Full download links:

| Year | Link |
|---|---|
| 2004-05 | https://www.files.ethz.ch/isn/14991/MOD-English2005India.pdf (mirror) |
| 2008-09 | https://www.files.ethz.ch/isn/155958/AR-eng-2009.pdf (mirror) |
| 2011-12 | https://www.ddpmod.gov.in/sites/default/files/2023-12/AnnualReport11-12.pdf |
| 2012-13 | https://www.ddpmod.gov.in/sites/default/files/41d6d4b4b02cdd2eec888baaf79c921f5ee92be74366ce93c8bd6263d7a2a1df/959f5748ef4e10fa243b8a0cebbffd6ccd37d4d6afbd303e55b5d9420196cce5.pdf (contents page only) |
| 2013-14 | https://www.ddpmod.gov.in/sites/default/files/1886cba23b4262d93613dd94ea26d9e762c4837116583cf40e898317c9d2b94d/516856fec368ca18e3ee34372a802bce870849f6d826f59ca94a570982b82119.pdf |
| 2014-15 | https://www.ddpmod.gov.in/sites/default/files/2023-12/Annual%20report%202014-2015_0.pdf |
| 2016-17 | https://www.ddpmod.gov.in/sites/default/files/2023-12/Annual%20Report%202016-17.pdf |
| 2017-18 | https://www.ddpmod.gov.in/sites/default/files/2023-12/Annual-Report-2017-2018_0.pdf |
| 2018-19 | https://www.ddpmod.gov.in/sites/default/files/abf98d9209727686c8c5c9afb69832773a738edd01f98151007bc51e9cae4789/f0906d0b9e18076369a4f4254d66c49d60eeff47fe6a3be250d8e8e29600f138.pdf |
| 2019-20 | https://www.ddpmod.gov.in/sites/default/files/Annual-Report-2019-20.pdf |
| 2020-21 | https://www.ddpmod.gov.in/sites/default/files/2020-2021_Annual%20Report.pdf |
| 2021-22 | https://www.ddpmod.gov.in/sites/default/files/AR_0.pdf |
| 2022-23 | https://www.ddpmod.gov.in/sites/default/files/2024-05/annual-report-2022-2023.pdf |
| 2023-24 | https://www.ddpmod.gov.in/sites/default/files/57cfea92938b03f670763d972acabf946f5cf7bd47c6252b78aede2f466d0214/aa2dde469a046132ce341e7e686e18eba17f1a007e9519a8658715109a3a729a.pdf |
| 2024-25 | https://www.ddpmod.gov.in/sites/default/files/f8e94bda5b77b0d965c38149f88e92d60cd38ff431611165edca1c59b99653ff/4fd1090a4871149c4845f914894dca251728a192696dcf1d284a02fb51618c3d.pdf |
| 2025-26 | https://www.dodmod.gov.in/static/uploads/2026/09/a7246d934eda1e2d031293822d4a323f.pdf |
| Third-party text (2006-07, 2007-08, 2009-10, 2010-11, 2015-16) | http://militarydoctrines.com/content/data_copy/txt_files/india_YYYY_AnnualReport.txt (YYYY = 2006, 2007, 2009, 2010, 2015) |

---

## 1. Table of mentions

Short links used in the table: **L04** = 2004-05 ETH mirror, **L08** = 2008-09 ETH mirror, **DDP** = the ddpmod.gov.in PDF for that year (full URL above), **DOD26** = the dodmod.gov.in 2025-26 PDF, **MD** = the militarydoctrines.com text file for that year.

### 1a. Mentions that give a value, quantity or date (quoted in full)

| Report year | Fact | Exact quote | File | PDF page | Link |
|---|---|---|---|---|---|
| 2004-05 (UPA) | OFB artillery ammunition made under MoU with IMI; demo June 2004 | "Demonstration firing of artillery ammunition was conducted successfully at Pokhran in June 2004. The ammunition has been manufactured under MoU with IMI, Israel, at Ordnance Factory Chandrapur (OFCH), Ordnance Factory Ambajhari (OFAJ), and Ordnance Factory Kanpur (OFC). The ammunition developed through co-production route will be cheaper." [TEXT] | MoD_AR_2004-05.pdf | 76 | L04 |
| 2004-05 | 3rd India-Israel JWG, Dec 2004 | "...and the 3rd meeting of the India-Israel Joint Working Group on Defence headed by the Director General of the Israeli Ministry of Defence, at Tel Aviv (December 2004)." [TEXT] | MoD_AR_2004-05.pdf | 200 | L04 |
| 2004-05 | Chief of Air Staff visit to Israel, Sep 2004 | "The Chief of Air Staff visited France in April 2004, the UK in ... June-July 2004, Japan in July 2004, Israel in September 2004 and Myanmar in November 2004." [TEXT; the sentence runs across a column break] | MoD_AR_2004-05.pdf | 200-201 | L04 |
| 2004-05 | Searcher UAV (photo caption only) | "Unmanned Aerial Vehicle Searcher MK-II on Display" [TEXT] | MoD_AR_2004-05.pdf | 211 | L04 |
| 2006-07 (UPA) | LRSAM joint project | "A joint development project between the DRDO, Israel and the Indian Navy to develop a highly sophisticated Long Range Surface to Air Missile system is in progress." [THIRD-PARTY TEXT] | militarydoctrines_india_2006 | ~30 | MD |
| 2006-07 | Barak firing, May 2006 | "The Prime Minister sailed with the Indian Naval Fleet off the western coast in May 2006 ... This included a demonstration of the Barak Surface to Air Missile fired by INS Ganga, accurately shooting down a low flying surface to surface missile." [THIRD-PARTY TEXT] | militarydoctrines_india_2006 | ~31 | MD |
| 2006-07 | AWACS (IL-76), "Phalcon" in caption | "Airborne Warning and Control System (AWACS) aircraft are being procured to meet the long felt needs of the IAF. The IL-76 based AWACS will significantly enhance the surveillance and monitoring of Aerial Vehicles/ Aircraft." Caption: "A5 AWACS with Phalcon Radar" [THIRD-PARTY TEXT] | militarydoctrines_india_2006 | ~39 | MD |
| 2006-07 | LRSAM range | "Long Range Surface-to-Air Missile (LRSAM): It is joint development programme of DRDO, Indian Navy and IAI, Israel. It has a range of 70 km using dual pulse rocket motor..." [THIRD-PARTY TEXT] | militarydoctrines_india_2006 | ~75 | MD |
| 2007-08 (UPA) | AWACS procured from Israel | "5.9 AWACS : The airborne warning and control system (AWACS) are being procured from Israel to meet the long felt need of the IAF." [THIRD-PARTY TEXT] | militarydoctrines_india_2007 | ~44 | MD |
| 2007-08 | 6th JWG, 30 Dec 2007 to 1 Jan 2008; SIBAT visit July 2007 | "An Israeli delegation led by B.G. Pinchas Buchris, Director General Ministry of Defence, Israel visited India from December 30, 2007 to January 1, 2008 for participating in the 6th Meeting of the India-Israel Joint Working Group (JWG)." Also: "...Director SIBAT during July 23-25, 2007..." [THIRD-PARTY TEXT; columns scrambled] | militarydoctrines_india_2007 | ~185 | MD |
| 2008-09 (UPA) | 130mm cargo ammunition with IMI | "3.8 Development of Indigenous 130 mm Cargo Ammunition: Ordnance Factory Board (OFB) successfully demonstrated the indigenous 130mm Cargo ammunition produced by them in technical collaboration with IMI, Israel." [TEXT] | MoD_AR_2008-09.pdf | 29 | L08 |
| 2008-09 | Derby firing, March 2008 | "4.3 Derby Firing: Firing of Derby Missile was successfully conducted by IN at the Dabolim Air to Air Range from IN Sea Harrier in March 2008." [TEXT] | MoD_AR_2008-09.pdf | 37 | L08 |
| 2008-09 | **Export value** to Israel (BDL to ELOP) | "7.60 Exports: BDL has exported the Infrared Radiation Interference Indicators (IRII) worth $ 1,56,966.50 to ELOP, Israel during the year 2007-08." [TEXT+RENDERED; the "$" is printed] | MoD_AR_2008-09.pdf | 75 (printed 70) | L08 |
| 2008-09 | LR-SAM range | "Long Range Surface-to-Air Missile (LR-SAM): It is joint development programme of DRDO, Indian Navy and IAI, Israel. It has a range of 70 km using dual pulse rocket motor and active radar seeker in terminal phase..." [TEXT] | MoD_AR_2008-09.pdf | 89 | L08 |
| 2008-09 | Pinaka TCS with IMI, trials July 2008 | "...a Joint Development Programme entitled 'Development of Trajectory Correction System (TCS) for Pinaka (Phase I)' between DRDO & IMI, Israel was undertaken. The demo trials of Pinaka TCS Rocket were successfully completed in July 2008." [TEXT] | MoD_AR_2008-09.pdf | 97 | L08 |
| 2008-09 | Israeli visits and JWG dates, 2008 | "14.16 India and Israel continue to share cordial defence relations. Mr Amir Kain, Head of DSDE (MALMAB) led a delegation to India during July 21-23, 2008. Mr Yosi Ben Hanan, Director SIBAT paid a visit to India during 22-23 July, 2008. Maj Gen (Res) Ehud Shani, Head of Defence Export and Cooperation Department (SIBAT), Israel visited India and held meetings with senior officers on December 8, 2008. Secretary (Defence Production) led a delegation to Israel in September, 2008. Both the countries have agreed to set up a Sub Group on Defence Procurement, Production and Development ... 3rd meeting was held in Tel Aviv during September 21-23, 2008. Defence Secretary led a delegation to Israel to attend the 7th Meeting of the India-Israel Joint Working Group on November 12, 2008." [TEXT] | MoD_AR_2008-09.pdf | 176 | L08 |
| 2009-10 (UPA) | 5-year joint UAV maintenance contract with IAI | "Joint Five Year Unmanned Aeriel Vehicle (UAV) Annual Maintenance Contract (AMC). To achieve maximum serviceability and ensure operational readiness, the Army and Navy signed a joint maintenance contract for five years with M/s IAI, Israel. This will ensure minimum 90% serviceability of UAV assets..." [THIRD-PARTY TEXT] | militarydoctrines_india_2009 | ~28 | MD |
| 2009-10 | Heron maintenance ToT | "(b) Maintenance Transfer of Technology (MToT) for Heron UAVs. To overcome dependence on Hindustan Aeronautics Limited (HAL)... a case for undertaking MToT and to establish UAV 'D' level facilities..." [THIRD-PARTY TEXT] | militarydoctrines_india_2009 | ~29 | MD |
| 2009-10 | Israeli visits; 4th SWG-DPPD and 8th JWG, Dec 2009 | "The Chief of Army Staff (COAS) visited Israel from November 8-10, 2009. The 4th India-Israel Sub Working Group on Defence Procurement, production and Development (SWG DPPD) was held in New Delhi on December 21, 2009 ... This was followed by the 8th meeting of the India-Israel Joint Working Group (JWG) on defence cooperation on 22 December, 2009." [THIRD-PARTY TEXT] | militarydoctrines_india_2009 | ~174 | MD |
| 2010-11 (UPA) | Heron UAV procurement "at an advanced stage" | "...the procurement of Battlefield Surveillance System, Mobile Telescopic Mast for Lorros and Heron UAV is at an advanced stage." [THIRD-PARTY TEXT] | militarydoctrines_india_2010 | ~25 | MD |
| 2010-11 | **Quantity:** 300 TISAS-300 sights from Elbit | "3.46 TISAS-300 Upgraded: Contract for 300 nos. TISAS-300 sights with enhanced specifications, has been signed with the vendor M/s Elbit Systems." [THIRD-PARTY TEXT] | militarydoctrines_india_2010 | ~30 | MD |
| 2010-11 | **Quantity:** 15 LLLWR radars from Israel, 9 inducted | "5.12 Low Level Light Weight Radars (LLLWR): The Indian Air Force has strengthened its Air Defence capability by contracting 15 LLLWR from Israel. Nine of these radars are already inducted and operational..." [THIRD-PARTY TEXT] | militarydoctrines_india_2010 | ~47 | MD |
| 2010-11 | UAV repair (IAI Malat) | "...'D' Level Repair of Unmanned Aerial Vehicles (UAVs) procured from M/s IAI Malat." [THIRD-PARTY TEXT] | militarydoctrines_india_2010 | ~32 | MD |
| 2010-11 | **Value (CAG summary):** IAI Elta recce pods | "The Ministry of Defence procured an aerial reconnaissance system costing Rs. 640.70 Cr. from M/s IAI Elta, Israel without fully evaluating the system as per Defence Procurement Procedure. Despite spending Rs. 611 Cr. and delay of over one year, the system is yet to be proven. (Paragraph 3.1)" [THIRD-PARTY TEXT] | militarydoctrines_india_2010 | ~219-220 | MD |
| 2010-11 | Israel visits, 2010 | "Vice Adm Eliezer Marom, Commander-in-Chief of the Israeli Navy visited India from January 18-21, 2010 ... Shri S.K Sharma Director General (Acq) visited Israel to co-chair the 5th India-Israel Sub Working Group on Defence Procurement, Production and Development (SWGDPPD) on May 2, 2010. The 5th IAF-Israel Air Force Air Staff Talks (AST) were conducted at Tel Aviv, Israel from November 1-3, 2010." [THIRD-PARTY TEXT] | militarydoctrines_india_2010 | ~174 | MD |
| 2011-12 (UPA) | Heron UAV procurement | "To enhance the surveillance capabilities, in addition to procurement of the Battlefield Surveillance System and Mobile Telescopic Mast for LORROS in the last year, procurement of Heron UAV and WLR for..." [TEXT; the sentence is cut off on the page] | MoD_AR_2011-12.pdf | 28 | DDP |
| 2011-12 | **Quantity/date:** AWACS, 3 IL-76 platforms, contract 2004 (Israel not named) | "5.14 Induction of AWACS: The AWACS contract was signed in the year 2004 for three IL 76 based platforms along with associated ground equipment. The first two AWACS were inducted in the years 2009 and 2010 while the third AWACS along with the associated ground equipment was inducted into IAF in March, 2011." [TEXT] | MoD_AR_2011-12.pdf | 53 | DDP |
| 2011-12 | Spyder, MRSAM future induction | "Medium Range/ Short Range Surface to Air Missile (MRSAM/ SRSAM), Spyder and Akash would be inducted in near future." [TEXT] | MoD_AR_2011-12.pdf | 53 | DDP |
| 2011-12 | BDL integrator for LRSAM and MRSAM | "(iii) BDL has been nominated as the Missile Integrator for LRSAM missile for the Indian Navy which is being developed jointly by DRDO and M/s IAI, Israel. (iv) BDL has been nominated as the Lead Integrator for the Army Order and development of the missile is in progress for MRSAM missile." [TEXT] | MoD_AR_2011-12.pdf | 89 | DDP |
| 2011-12 | LR-SAM 70 km; MR-SAM 70 km / 20 km | "Long Range Surface to Air Missile (LR-SAM): It is a joint development programme of DRDO, Indian Navy and IAI, Israel. It has a range of 70 km ... First ship weapon control system delivery has been completed." / "Medium Range Surface to Air Missile (MR-SAM): ... It is a Joint development programme between DRDO and IAI, Israel. MR-SAM weapon system is capable of neutralising variety of targets ... within a range of 70 km and up to an altitude of 20 km." [TEXT] | MoD_AR_2011-12.pdf | 103 | DDP |
| 2011-12 | 6th SWG-DPPD, 7th Navy Staff Talks, 9th JWG dates | "14.20 The 6th India-Israel Sub-Working Group on Defence Procurement, Production and Development [SWG-DPPD] was held in New Delhi on January 11, 2011 ... The 7th Navy Staff Talks with Israel were held during January 31 - February 2, 2011 in Israel. The 9th meeting of the India-Israel Joint Working Group on Defence Cooperation was held in Tel Aviv on May 15, 2011 ... The Chief of Israeli Air Force visited India from November 21-24, 2011." [TEXT] | MoD_AR_2011-12.pdf | 200 | DDP |
| 2011-12 | EW suite with Elisra (related firm, not on keyword list) | "...joint development programme between DRDO and M/s Elisra. The Suite consists of signal processor, transmitters and other LRU's. The system is being installed in LCA Tejas PV-I..." [TEXT] | MoD_AR_2011-12.pdf | 107 | DDP |
| 2013-14 (UPA) | SPYDER contract with Rafael (no value or date given) | "5.15 SPYDER LLQRM System: IAF is procuring SPYDER Low Level Quick Reaction Missile System for the protection of High Value Assets (HVAs). The Contract for purchase was signed with M/s Rafael, Israel." [TEXT; the sentence continues across columns] | MoD_AR_2013-14.pdf | 49-50 | DDP |
| 2013-14 | MRSAM (IAF) delivery expected 2014 | "5.16 Medium Range Surface to Air Missile System: IAF is procuring Medium Range Surface to Air Missile System ... Delivery of the system is likely to commence in 2014." [TEXT] | MoD_AR_2013-14.pdf | 50 | DDP |
| 2013-14 | DRDO CCS programmes incl. LRSAM/MRSAM (aggregate, not Israel-specific) | "8.14 There are currently 12 major programmes approved by the Government amounting to ₹ 32,019 crore. Out of these, four projects are related to design and development of Missiles: Long Range Surface-to-Air Missiles (LRSAM), Medium Range Surface-to-Air Missiles (MRSAM), ... 'Astra' and PJ-10 (BrahMos)." [TEXT; "`" = ₹] | MoD_AR_2013-14.pdf | 90 | DDP |
| 2013-14 | LRSAM 70 km (IAI); MRSAM joint with IAI | "LRSAM is a joint development programme of DRDO, Indian Navy and Israel Aerospace Industries (IAI), Israel. It has a range of 70 km..." / "Medium Range Surface-to-Air Missile (MRSAM) is one of the major mission mode programmes taken up by DRDO as a joint development programme with IAI, Israel." [TEXT] | MoD_AR_2013-14.pdf | 93-94 | DDP |
| 2013-14 | Visits and talks, 2013 to March 2014 | "Chief of Air Staff visited Israel from January 20-23, 2013." / "The 8th India-Israel Sub-Working Group on Defence Procurement, Production and Development (SWG-DPPD) was held in New Delhi on May 20, 2013 ... Maj Gen Guy Zur, Chief of Ground Forces, Israeli Defence Forces visited India from November 11-14, 2013. The Army to Army, Navy to Navy and Air Force to Air Force Staff talks with Israel were held on March 11, 2014 in Israel. The Chief of Army Staff visited Israel from March 18 - 21, 2014. Major General Dan Harel, Director General, Israeli Ministry of Defence visited India in February 2014 for attending DEFEXPO-2014." [TEXT] | MoD_AR_2013-14.pdf | 194-195 | DDP |
| 2014-15 (NDA: first Modi-era report) | SPYDER from Rafael | "5.17 SPYDER Missile System: IAF is procuring SPYDER Missile System from M/s Rafael, Israel to provide quick response against aerial threats at low altitude, for the protection of High Value Assets (HVAs)." [TEXT] | MoD_AR_2014-15.pdf | 48 | DDP |
| 2014-15 | DRDO CCS programmes (aggregate) | "8.13 There are currently 10 major programmes approved by the Government amounting to ₹36,539.64 crore (DRDO's share: ₹20581.87 crore). About 43.7% of the total cost of CCS programme is funded by the User. Out of these, two projects are related to design and development of missiles: Long Range Surface-to-Air Missiles (LRSAM) and Medium Range Surface-to-Air Missiles (MRSAM)." [TEXT] | MoD_AR_2014-15.pdf | 81 | DDP |
| 2014-15 | LRSAM test in Israel, 10 Nov 2014; three destroyers | "LRSAM having a range of 70 km is a joint development programme of DRDO, Indian Navy and Israel Aerospace Industries (IAI), Israel. The missiles are intended to equip the three guided missile destroyers of the Indian Navy. ... LRSAM was successfully tested against a flying target in a range in Israel on November 10, 2014." [TEXT] | MoD_AR_2014-15.pdf | 82 | DDP |
| 2014-15 | MRSAM prototypes integrated at IAI | "MRSAM having a range of 70 km is a joint development programme of DRDO, IAF and IAI, Israel. ... All MRSAM functional prototypes were delivered and integrated at IAI, Israel." [TEXT] | MoD_AR_2014-15.pdf | 83 | DDP |
| 2014-15 | EW joint programmes with MoD Israel / Elisra | "Under a joint development programme between DRDO, MoD Israel and M/s Elisra, Israel development, integration and evaluation of UEWS ... is in progress." / "DRDO along with the joint partner M/s Elisra, Israel is designing and developing DCMAWS for Su-30 MKI aircraft." [TEXT] | MoD_AR_2014-15.pdf | 90 | DDP |
| 2014-15 | 11th JWG 30 June 2014; Ya'alon at Aero India 2015 | "14.12 The Defence relations with Israel have been cordial and friendly. The 11th meeting of the Israel – India Joint Working Group (JWG) was held in Tel Aviv on June 30, 2014. ... Defence Minister of Israel Mr. Moshe (Bogie) Ya'alon visited Aero India – 2015 at Bengaluru and held discussions with RM on further strengthening the defence cooperation. He also called on the Hon'ble Prime Minister." [TEXT] | MoD_AR_2014-15.pdf | 168 | DDP |
| 2015-16 (NDA) | Medium Power Radars from Israel | "(a) MPR : Medium Power Radars from Israel have replaced legacy radars of 80s' technology." [THIRD-PARTY TEXT] | militarydoctrines_india_2015 | ~47 | MD |
| 2015-16 | SPICE-2000 bombs acquired | "5.19 SPICE-2000 Bombs: IAF has acquired precision guided bombs with increased accuracy and penetration for use against fortified and underground command centres." [THIRD-PARTY TEXT] | militarydoctrines_india_2015 | ~48 | MD |
| 2015-16 | LRSAM firings Dec 2015 (2 missiles), Israeli naval platform test 26 Nov 2015 | "7.37 BDL has integrated LRSAM missile for Indian Navy for which HOT (Home On Target) test has been conducted and two LRSAM Missiles have been test fired successfully from Indian Warship in December 2015." / "LRSAM was successfully flight tested from the Israel Naval platform against a jet powered drone for the first time on November 26, 2015." [THIRD-PARTY TEXT] | militarydoctrines_india_2015 | ~67, ~86 | MD |
| 2015-16 | Air Staff Talks Aug 2015; IAF commander visit | "The 8th Air Staff Talks with Israel was conducted on August 11-13, 2015 in New Delhi. Commander of Israeli Air & Space Forces visited India from November 30 to December 3, 2015..." [THIRD-PARTY TEXT] | militarydoctrines_india_2015 | ~176 | MD |
| 2016-17 (NDA) | Galil sniper rifle import (Israeli rifle, not on keyword list) | "Recent ex-import procurement cases include 84 mm RL MK-III, 30 mm AGS/ AGL, 40 mm UBGL, 7.62 mm Galil Sniper Rifle & 9 mm Submachine MP-9 gun." [TEXT] | MoD_AR_2016-17.pdf | 25 | DDP |
| 2016-17 | Spyder with Python 5 and Derby | "5.14 Spyder LLQRM System: IAF is in the process of inducting Spyder Low Level Quick Reaction Surface to Air Missile (LLQRM) system which is equipped with Python 5 and Derby missiles." [TEXT] | MoD_AR_2016-17.pdf | 43 | DDP |
| 2016-17 | MRSAM three flight trials, June/July 2016; LRSAM tests Sept 2016 | "The system is jointly developed by DRDO, IAF and IAI, Israel. During the year, three flight trials were successfully carried out during June/ July 2016..." / "LRSAM Home-on-Tests were conducted at ITR during September 2016 to prove three intercept scenarios with Banshee Jet 80 as target." [TEXT] | MoD_AR_2016-17.pdf | 83 | DDP |
| 2016-17 | HAL UAV engine maintenance under ToT from IAI Malat | "...Depot level maintenance of UAV Engines under ToT from IAI Malat, Israel." [TEXT] | MoD_AR_2016-17.pdf | 72 | DDP |
| 2016-17 | 12th JWG 13 July 2016; staff talks | "14.13 Defence relations with Israel gained in strength. The 12th meeting of Joint Working Group on Defence Cooperation with Israel, co-chaired by Defence Secretary, was held on July 13, 2016 in New Delhi. ... The 9th India-Israel Army Staff Talks (AAST) were held in April 2016 in New Delhi. The 9th India-Israel Air Force Staff Talks were held in December 2016 in Israel." [TEXT] | MoD_AR_2016-17.pdf | 174 | DDP |
| 2017-18 (NDA) | SPYDER inducted into IAF | "5.18 SPYDER LLQRM System: The SPYDER Low Level Quick Reaction Missile system, equipped with Python 5 and Derby missiles, has been inducted into the IAF." [TEXT] | MoD_AR_2017-18.pdf | 49 | DDP |
| 2017-18 | **Value:** ₹1918 crore contract, DRDO and BDL (in the MRSAM-Army paragraph) | "BDL is also lead integrator for Medium Range Surface to Air Missile (MRSAM) for Indian Army. Recently, a contract worth of ₹ 1918 crore has been signed between DRDO, Hyderabad and BDL, Hyderabad for the production and supply to the Indian Army." [TEXT+RENDERED; the sentence continues onto the next page] | MoD_AR_2017-18.pdf | 70-71 (printed 64) | DDP |
| 2017-18 | DRDO CCS programmes (aggregate) | "8.14 There are 11 major programmes approved by Cabinet Committee on Security (CCS) amounting to ₹ 52,000 crore (DRDO's share: ₹ 23,841 crore). ... Out of these, four CCS projects are related to design and development of missiles: Long Range Surface-to-Air Missiles (LRSAM) for Indian Navy and Indian Aircraft Carrier (IAC) of the Indian Navy and Medium Range Surface-to-Air Missiles (MRSAM) for Indian Army & Indian Air Force." [TEXT] | MoD_AR_2017-18.pdf | 86 | DDP |
| 2017-18 | Derby fired from Tejas, 11 May 2017 | "Derby beyond visual range air-to-air missile in radar guided mode was fired from Tejas aircraft (LSP4) on May 11, 2017 ... wherein the missile achieved a direct hit." [TEXT] | MoD_AR_2017-18.pdf | 87 | DDP |
| 2017-18 | **Quantity:** first batch of 5 LRSAM handed over | "LRSAM having a range of 70 km is a joint development programme of DRDO and Israel Aerospace Industries (IAI), Israel for Indian Navy. The missiles are intended to equip three P15 class destroyers ... First batch of five LRSAM missiles were handed over to Indian Navy by DRDO in 2017." [TEXT] | MoD_AR_2017-18.pdf | 88 | DDP |
| 2017-18 | 13th JWG April 2017; CNS visit; Blue Flag | "14.13 Defence relations with Israel continued to gain in strength. The 13th meeting of the bilateral Joint Working Group on Defence Cooperation was held in Israel on April 25-26, 2017. ... Chairman, Chief of Staff Committee and Chief of Naval Staff visited Israel on a goodwill visit from June 12-15, 2017. Chief of Ground Forces, Israel visited India from October 29 –November 2, 2017. India participated in the Multilateral Exercise Blue Flag held in Israel from November 5-16, 2017." [TEXT] | MoD_AR_2017-18.pdf | 173 | DDP |
| 2018-19 (NDA) | **Quantity:** Heron upgrade case, "IAF-10" | "5.18 UAV Upgrade: A combined case for upgrade of Heron UAV systems for three Services (IAF-10) is in progress and IAF is the lead service." [TEXT] | MoD_AR_2018-19.pdf | 52 | DDP |
| 2018-19 | SPYDER procured from Israel | "5.24 Spyder LLQRM System: IAF has procured SPYDER LLQRM Systems from Israel. The system is equipped with Python 5 and Derby missiles." [TEXT] | MoD_AR_2018-19.pdf | 53 | DDP |
| 2018-19 | MRSAM 70 km co-development (DGQA award) | "MRSAM Air Force Project: 'Medium Range Surface to Air Missile (MRSAM)' is a co-development Project between DRDO & IAI Israel with a Missile Range of 70 Km." [TEXT] | MoD_AR_2018-19.pdf | 88 | DDP |
| 2018-19 | **Value:** $30 million Rafael purchase order to Indian JV (Aero India 2019) | "Rafael Advanced Defence Systems presented a $30 million purchase order to ASTRA RAFAEL COMSYS PVT LTD (ARC) for the manufacture, test-before-integration and lifecycle support management for a complete set of the B Net Software Defined Radio system for the Indian Air Force." [TEXT+RENDERED] | MoD_AR_2018-19.pdf | 92 (printed 86) | DDP |
| 2018-19 | DRDO CCS programmes (aggregate) | "8.12 There are 11 major programmes approved by Cabinet Committee on Security (CCS) amounting to ₹ 54,370 crore (of which DRDO's share is ₹ 24,703 crore). Out of these, four CCS projects are related to design and development of missiles: Long Range Surface-to-Air Missiles (LRSAM) ... and Medium Range Surface-to-Air Missiles (MRSAM)..." [TEXT] | MoD_AR_2018-19.pdf | 102 | DDP |
| 2018-19 | LRSAM OFT-3 Jan 2019 | "Operational Flight Test (OFT-3) was conducted successfully in January 2019 from INS Chennai which proved the Joint Target Coordination (JTC) mode capability of LRSAM weapon system ... A number of operational missiles have been delivered to the Indian Navy by DRDO." [TEXT] | MoD_AR_2018-19.pdf | 103 | DDP |
| 2018-19 | Visits and 14th JWG, 2018-19 | "14.12 A delegation led by Chief of Air Staff visited Israel from May 22-24, 2018. The 14th Joint Working Group meeting with Israel was held at New Delhi from July 2-3, 2018. Annual Staff talks between Army, Navy and Air Forces of the two countries were held on March 26-28, June 18-20 and October 15-18, 2018 respectively. A delegation led by the Commander of Israel Air Force visited India from March 10-14, 2019." [TEXT] | MoD_AR_2018-19.pdf | 205 | DDP |
| 2018-19 | **CAG summary: IMI BMCS contract (March 2009), put on hold June 2009 for "illegal gratification", cancelled March 2012; idle boiler house** | "Ordnance Factory Board (OFB) concluded (March 2009) a contract with M/s Israel Military Industries (IMI), Israel for supply of manufacturing plant of Bi-Modular Charge Sysem (BMCS) for Ordnance Factory Nalanda. However, the contract was put on hold by the Ministry of Defence in June 2009 due to illegal gratification by M/s IMI Israel and the contract was finally cancelled in March 2012. Audit observed that despite Ministry's decision to put on hold the BMCS plant and subsequent cancellation of contract, the Ordnance Factory Nalanda went ahead with construction of Boiler House ... Construction was completed in Novembers 2012 and since then Boiler House remained idle, resulting in blocking of funds to the tune of ₹ 1430 crore. (Paragraph 3.5)" [TEXT+RENDERED p.266]. **Internal inconsistency:** the bullet summary on p.265 reads "Blocking of funds of ₹ 14.30 crore due to nonutilisation of Boiler House" [TEXT]. The document gives both figures. Check the CAG report (Paragraph 3.5) before using either. | MoD_AR_2018-19.pdf | 265-266 (printed 259-260) | DDP |
| 2018-19 | CAG summary: Searcher Mk-I imported in 1998 | "Unmanned Aerial Vehicles (UAVs) were introduced in the Indian Army in 1998 through the import of Searcher Mark-I from Israel." [TEXT] | MoD_AR_2018-19.pdf | 272 | DDP |
| 2019-20 (NDA) | MRSAM (IAF) first FU expected June 2020 | "MRSAM: The MRSAM programme for IAF involves joint development and delivery of Firing Units (FUs) with missiles by DRDO and delivery of first FU is likely to commence by second quarter of June 2020 as per the timelines projected by DRDO." [TEXT] | MoD_AR_2019-20.pdf | 145 | DDP |
| 2019-20 | MRSAM Navy cooperative engagement firing | "Medium Range Surface-to-Air Missile (MRSAM) for Navy: MRSAM is a joint development programme of DRDO and Israel Aerospace Industries (IAI), Israel for Indian Navy. During the year, the Indian Navy achieved a significant milestone ... with the maiden cooperative engagement firing of the MRSAM." [TEXT] | MoD_AR_2019-20.pdf | 153 | DDP |
| 2019-20 | Israel visits 2019 | "A delegation led by Commander Israel Air Force, visited India from August 16-19, 2019. 11th Army-to-Army Staff Talks between India and Israel were held in New Delhi from November 11-13, 2019." [TEXT] | MoD_AR_2019-20.pdf | 48 | DDP |
| 2020-21 (NDA) | RM call with Gantz, 24 July 2020; FDI invitation | "Raksha Mantri Shri Rajnath Singh had a telephonic conversation with Defence Minister of Israel Lt Gen Benjamin Gantz on 24th July 2020." [OCR+RENDERED] / "Raksha Mantri invited greater participation of Israeli defence companies under new liberalised foreign direct investment (FDI) regime in defence manufacturing." [OCR] | MoD_AR_2020-21.pdf | 54-55 | DDP |
| 2020-21 | MRSAM (Navy) final production batch Feb 2021 | "Medium-Range Surface-to-Air Missile (MRSAM) for Navy: MRSAM is a joint development programme of DRDO and Israel Aerospace Industries (IAI), Israel for the Indian Navy. ... The weapon system would provide a point and area defence for three P15 A ships ... Final production batch of MRSAM for IN (LRSAM) was flagged off in February 2021." [OCR] | MoD_AR_2020-21.pdf | 158 | DDP |
| 2021-22 (NDA) | 15th JWG Oct 2021; Blue Flag | "The 11th India-Israel Air Staff Talks was held virtually on 10 June 2021. Chief of Air Staff visited Israel from 02-05 August 2021. The 15th meeting of Joint Working Group on Military cooperation between India and Israel co-chaired by Defence Secretary was held on 26-27 October 2021 in Israel. Indian Air Force participated in Exercise Blue Flag held in Israel from 10-28 October 2021." [OCR] | MoD_AR_2021-22.pdf | 73 | DDP |
| 2021-22 | Derby integration on LCA; test April 2021 | "Derby on LCA MK I: Derby air to air missiles have been integrated on LCA and live firing of the missile was carried out in 2017. Subsequently, ADA has taken up integration of all variants of Derby missiles available with IAF namely SPYDER Derby Surface to Air Missile ..., Sea Tiger Derby and Derby Mk-I missiles. The Derby Air to Air Missile was successfully test fired in April 2021..." [OCR] | MoD_AR_2021-22.pdf | 154 | DDP |
| 2021-22 | MRSAM IAF first firing unit 9 Sept 2021; Navy final delivery 2021 | "Final delivery of MRSAM was completed in 2021." / "MRSAM for the IAF is an advanced network centric combat air defence missile system jointly developed by DRDO and Israel ... Raksha Mantri handed over the first firing unit of MRSAM to the Indian Air Force on September 9, 2021." [OCR+RENDERED] | MoD_AR_2021-22.pdf | 183 (printed 172) | DDP |
| 2022-23 (NDA) | RM met Gantz 2 June 2022; India-Israel Vision on Defence Cooperation | "Hon'ble Raksha Mantri held a bilateral meeting with Defence Minister of Israel Mr. Benjamin Gantz on 2nd June 2022 at New Delhi. ... India-Israel Vision on Defence Cooperation was adopted to further strengthen existing framework between the two countries." [DECODED] | MoD_AR_2022-23.pdf | 58 | DDP |
| 2022-23 | MRSAM IAF firing units delivered in 2022 | "During 2022, a number of firing unit of MRSAM were delivered to the Indian Air Force." [DECODED] | MoD_AR_2022-23.pdf | 110 | DDP |
| 2022-23 | **Quantity:** MRSAM Army, 4 flight tests, March 2022 | "MRSAM is a Surface-to-Air Missile developed jointly by DRDO and Israel Aerospace Industries (IAI), Israel for the Indian Army. ... During Mar 2022, four flight tests were conducted." [DECODED+RENDERED] | MoD_AR_2022-23.pdf | 119 (printed 117) | DDP |
| 2023-24 (NDA) | **Date:** MRSAM contract DRDO-IAI, 27 Feb 2009 | "Shaurya MRSAM. MRSAM is being jointly developed by IAI, Israel and DRDO. The MRSAM contract for development and delivery of Firing Units (FUs) by DRDO in collaboration with IAI, Israel was signed between DRDO and IAI, Israel on Feb 27, 2009." [TEXT+RENDERED] | MoD_AR_2023-24.pdf | 166 (printed 161) | DDP |
| 2023-24 | Op Ajay relief flights (Israel-Hamas) | "Towards Op Ajay, one IAF C-17 aircraft was launched on Oct 22, 2023 in support of Palestinian citizens affected by the ongoing Israel-Hamas conflict. IAF C-17 airlifted 6.5 T of medical relief items and 32 T of disaster relief material..." [TEXT] | MoD_AR_2023-24.pdf | 173 | DDP |
| 2024-25 (NDA) | **Value:** MRSAM contract 16 Jan 2025, Rs 2959.63 Cr (BDL, Navy context) | "Medium Range Surface to Air Missile (MRSAM). The contract for MRSAMs was concluded on 16 Jan 25 at a cost of Rs. 2959.63 Cr. Under the contract, the missile and associated equipment would be manufactured and supplied by M/s BDL with more than 50% Indigenous Content. The acquisition of these missile strengthens India's maritime defence with emphasis on 'Make in India' initiative of GoI." [TEXT; "Rs." is in the text] | MoD_AR_2024-25.pdf | 57 | DDP |
| 2024-25 | 16th JWG 23 July 2024 | "The 16th Joint Working Group (JWG) meeting on Defence Cooperation between India and Israel was held on 23 July 2024 in New Delhi. Indian delegation was led by Defence Secretary and the Israeli delegation was led by Director General, Ministry of Defence, Israel." [TEXT] | MoD_AR_2024-25.pdf | 95 | DDP |
| 2024-25 | MRSAM contract Feb 2009; firing units delivered 2024 | "Shaurya (MRSAM): MRSAM is being jointly developed by IAI, Israel and DRDO. The MRSAM contract for development and delivery of Firing Units (FUs) by DRDO in collaboration with IAI, Israel was signed in Feb 09." / "This Joint Development Programme between DRDO & IAI is not only for development, but also for production of Medium Range Surface to Air Missile (MRSAM) for associated end users. A number of firing units of MRSAM (IAF) and MRSAM (IA) have been delivered to User in the year 2024." [TEXT] | MoD_AR_2024-25.pdf | 197, 228 | DDP |
| 2025-26 (NDA) | SPICE-1000 among AoNs accorded in FY 2025-26 (no value for the item) | Section intro: "During the FY 2025-26, Defence Acquisition Council (DAC) ... accorded AoN for 55 capital acquisition proposals for Rs.6.73 Lakh Crore (approx). ... Major proposals for which AoNs have been accorded are as follows:" [p.63]; item: "Spice-1000 Weapon: SPICE 1000 would enhance long range strike capability of the Indian Air Force." [TEXT; the Rs.6.73 lakh crore is for all 55 proposals, not for SPICE] | MoD_AR_2025-26.pdf | 63, 65 | DOD26 |
| 2025-26 | DG Israel MoD visit 23 July 2025; 17th JWG Nov 2025; MoU; Secrecy Agreement Feb 2026 | "Mr. Amir Baram, Director General of Israel Ministry of Defence visited India and held a bilateral meeting with Defence Secretary on 23rd July 2025." / "The 17th India–Israel Joint Working Group (JWG) meeting was held in November 2025 in Tel Aviv ... On the sidelines of the JWG, an MoU on defence cooperation was signed, covering areas such as ... defence procurement, training, industrial partnerships ... Further strengthening bilateral defence ties, a Secrecy Agreement between the two countries was signed in February 2026 in Israel." / "A Joint Resilience Working Group, Co-chaired by DG (Acquisition), MoD, has been established for steering the Joint Resilience Collaboration between India and Israel." [TEXT] | MoD_AR_2025-26.pdf | 124 | DOD26 |
| 2025-26 | Army staff talks with Israel, 3 Feb 2025 | Table "Army level talks ... in year 2025": "Israel 03 February" (under "IN", i.e. held in India). [TEXT] | MoD_AR_2025-26.pdf | 198 | DOD26 |
| 2025-26 | SPyDer engaged Spice/Hammer in firing camp, Sept and Nov 2025 | "During Specialist Weapon Firing Camp conducted from 01-12 Sep 25 and on 11 Nov 25 at Pokaran Range, Spice and Hammer SOW released from Su-30 MKI and Rafale fighter aircraft were successfully engaged by SPyDer and Akash missiles." [TEXT] | MoD_AR_2025-26.pdf | 255 | DOD26 |
| 2025-26 | MRSAM Army, 4 flight tests, April 2025 | "DRDO is developing a Medium Range Surface to Air Missile (MRSAM) weapon system jointly with Israel Aerospace Industry (IAI) Israel for IAF and Indian Army. ... A number of firing units have been delivered to IAF and IA. DRDO and Indian Army conducted four successful flight tests of the Army version of MRSAM ... in April 2025." [TEXT] | MoD_AR_2025-26.pdf | 279-280 | DOD26 |
| 2025-26 | Evacuation from Israel and Iran, June 2025 | "Evacuation of Indian Nationals from Israel & Iran: One C-17 evacuated 165 personnel from Amman on June 24, 2025. One C-17 evacuated 491 personnel from Sharm-El-Sheikh on June 24 & 25, 2025." [TEXT; table row] | MoD_AR_2025-26.pdf | 273 | DOD26 |

### 1b. Mentions without a value, quantity or date of note (grouped)

- **2004-05:** Israeli pullout from Gaza, in the security environment chapter (p9). UNIFIL history (p38). Navy ships visited ports in Israel (p49). Begin-Sadat Centre (Israel) listed as an IDSA partner (p206).
- **2008-09:** Gaza strikes (p8). AWACS "are being procured" for the IAF, with no country named (p48, p51). DARE dual-colour MAWS "in collaboration with Israel" (p91). Israel listed among DRDO's foreign partners (p107). Israel in the UN peacekeeping list (p173).
- **2011-12:** UNIFIL/UNDOF Golan, "Israel (January 2006 till date)" (p38). Navy staff talks list (p47). "three Airborne Warning and Control System (AWACS) aircraft" (p50). "India's Israel Policy" book talk at IDSA, 9 March 2011 (p208).
- **2013-14:** Israel-Palestine violence (p10). UNDOF (p33). Navy staff talks (p41). AWACS photo caption (p46). Israel among export destinations (p67). LCA EW suite with "MoD, Israel" (p101). DRDO bilateral meetings (p107).
- **2014-15:** Israel-Palestine (p10). Israel among export destinations (p63). BDL as MRSAM and LRSAM integrator (p67-68). AWACS(I) programme, which is DRDO's and not the Israeli system (p81, p85). DRDO bilateral meetings (p95).
- **2016-17:** Army procuring MRSAM (p24). UNIFIL (p28). Navy staff talks (p36). "MRSAM is a Joint D&D project of DRDO with Israel" (p43). Israel among export destinations (p60). BDL as MRSAM lead integrator (p64). DRDO project agreements with Israel "under IIMC" (p95).
- **2017-18:** Israeli Army chief visited India (p26). UNDOF/UNIFIL (p32). Haifa port call (p36). White Shipping agreement with Israel (p40). MRSAM induction in progress (p49). Israel named as a "key partner" (p170). IDSA "India-Israel Relations at 25" roundtable, 3 July 2017 (p184). Rescue of Israeli citizens in August 2017 (p160).
- **2018-19:** Haifa Day centenary, 6 September 2018 (p30). WSIE agreement with Israel operationalised (p42). Israel Navy and Indian Coast Guard meeting, 8-12 July 2018 (p59). BDL as MRSAM integrator (p79). D-29 EW evaluation with ELISRA (p112). Derby firing (p106). AWACS ground systems (p116). Israeli medical symposium (p127). IDSA events (p216).
- **2019-20:** ISDEF-2019, Tel Aviv, 4-6 June 2019, with BEML, GRSE, GSL, BEL and MDL participating (p93). Note that this report's "LRSAM" at p144 is the Russian S-400, not the Israeli LRSAM.
- **2020-21 [OCR]:** WHO course at the Galilee Institute (p41). MRSAM (IAF) on a DRDO missile list (p90). MRSAM integrated into IACCS (p138). Israel at a DRDO COVID workshop; "Indo Israel COVID 19 collaboration" (p178).
- **2021-22 [OCR]:** AWACS (p150). Derby on LCA (p152). MRSAM in IACCS (p157). MRSAM on a DRDO list (p182). DRDO bilateral R&D meetings (p215).
- **2022-23 [DECODED]:** UNDOF Israel (p45-46). LRSAM, which here is DRDO's own new long-range system (p125).
- **2023-24:** Op Ajay table (p182). DRDO LRSAM, again the indigenous programme (p204). DRDO bilateral engagements with Israel (p212).
- **2024-25:** Secretary-level talks with Israel (p104). UN missions including Israel (p148). Israel-Hamas maritime security operations (p163).
- **2025-26:** UN missions (p200). COSAPH and the Israel-Hamas conflict (p238). Exercise Vayushakti-2026 with SPYDER (p247). PGLRSAM on a DGQA list (p161).
- **2006-07, 2007-08, 2009-10, 2010-11, 2015-16 [THIRD-PARTY TEXT]:** security-environment references, UNDOF/UNIFIL, Israel among DRDO partners, the "Indo-Israel Managing Committee", and AWACS induction (2009-10: "The AWACS induction into the IAF has heralded a new age...", ~p44).

**Keywords searched with zero hits in every obtained report:** Harop, Harpy, Tavor, Green Pine, Litening, Popeye, Crystal Maze, Rampage, Air LORA, Ice Breaker, Soltam, and "Phalcon" (except one photo caption in the 2006-07 third-party text). "Elta" appears only in the 2010-11 third-party text ("IAI Elta"). "Spike" has no hits. "Searcher" has 2 hits, "Heron" 4-5, and "Barak" 2 (2006-07 third-party text only).

---

## 2. Coverage by report

Hits = lines matching the keyword list. AEW&C (the Indian Netra) and false positives such as "Barakhana" are excluded. This count measures how often the topics come up, not individual facts.

| Report | Obtained? | Source | Text layer | Pages | Keyword-hit lines / pages with hits |
|---|---|---|---|---|---|
| 2004-05 | Yes (PDF) | ETH ISN mirror | Yes | 244 | 9 / 8 |
| 2005-06 | **No** | - | - | - | - (the third-party text "india_2005" is unreadable: garbled font encoding) |
| 2006-07 | Text only | militarydoctrines.com | third-party text | ~193 segments | 20 / 12 |
| 2007-08 | Text only | militarydoctrines.com | third-party text | ~228 | 11 / 8 |
| 2008-09 | Yes (PDF) | ETH ISN mirror | Yes | 226 | 20 / 12 |
| 2009-10 | Text only | militarydoctrines.com | third-party text | ~225 | 24 / 9 |
| 2010-11 | Text only | militarydoctrines.com | third-party text | ~227 | 21 / 11 |
| 2011-12 | Yes | ddpmod.gov.in | Yes | 254 | 25 / 9 |
| 2012-13 | **Partial**: 1-page PDF (contents page only) | ddpmod.gov.in | Yes | 1 | 0 |
| 2013-14 | Yes | ddpmod.gov.in | Yes | 265 | 30 / 14 |
| 2014-15 | Yes | ddpmod.gov.in | Yes | 248 | 33 / 12 |
| 2015-16 | Text only (the ddpmod link is broken: its URL contains "XXXXXX" and returns 404) | militarydoctrines.com | third-party text | ~246 | 26 / 11 |
| 2016-17 | Yes | ddpmod.gov.in | Yes | 222 | 29 / 10 |
| 2017-18 | Yes | ddpmod.gov.in | Yes | 231 | 28 / 13 |
| 2018-19 | Yes | ddpmod.gov.in | Yes | 280 | 40 / 18 |
| 2019-20 | Yes | ddpmod.gov.in | Yes | 184 | 11 / 5 |
| 2020-21 | Yes | ddpmod.gov.in | **No** (image-only); OCR'd → `MoD_AR_2020-21_OCR.txt` | 210 | 15 / 6 |
| 2021-22 | Yes | ddpmod.gov.in | **No** (image-only); OCR'd → `MoD_AR_2021-22_OCR.txt` | 240 | 23 / 10 |
| 2022-23 | Yes | ddpmod.gov.in | Encoded (+29 glyph shift); decoded → `MoD_AR_2022-23_decoded.txt` | 148 | 14 / 6 |
| 2023-24 | Yes | ddpmod.gov.in | Yes | 228 | 10 / 5 |
| 2024-25 | Yes | ddpmod.gov.in | Yes | 282 | 18 / 7 |
| 2025-26 | Yes | dodmod.gov.in | Yes | 336 | 18 / 10 |

Notes:
- A few pages of the OCR'd reports (2020-21 and 2021-22) came out with little or no text (22 and 26 pages; mostly photo and cover pages, page numbers listed in the OCR files' form-feed positions). Israel material on those pages could be missed.
- The 2022-23 PDF's internal title is "01. Defence AR 2022-23 (Ch 1-7).cdr". It runs through the DRDO and ESW chapters but may lack the appendices (for example the CAG audit summaries that other years carry).
- The 2019-20 report (184 pp.) is shorter than its neighbours.
- **File-size warning for the coordinator:** `MoD_AR_2021-22.pdf` is 110.6 MB, over GitHub's 100 MB per-file limit. `MoD_AR_2023-24.pdf` is 79 MB and `MoD_AR_2020-21.pdf` is 52 MB. Use Git LFS or leave the largest out of the commit.

---

## 3. Not obtained

| Report | Reason |
|---|---|
| 2005-06 | Not on ddpmod.gov.in (its archive starts at 2011-12). mod.gov.in lists it (the search snippet showed a 16.62 MB file), but the site's list is loaded from an API that needs a key, which I did not use. Old Drupal file URLs return 404. web.archive.org is blocked by this machine's egress policy. The third-party text file is unreadable (font encoding). Scribd copies need a login, so I skipped them. |
| 2006-07 (official PDF) | Same mod.gov.in and archive.org blocks. Old URL `mod.gov.in/sites/default/files/MOD-English2007_0.pdf` returns 404. Only the third-party text was used. |
| 2007-08 (official PDF) | Same as above. Only the third-party text was used. |
| 2009-10 (official PDF) | Same as above. Only the third-party text was used. |
| 2010-11 (official PDF) | Same as above. Only the third-party text was used. |
| 2012-13 (full report) | The ddpmod.gov.in file is a 95 KB, 1-page contents page. No third-party text exists (militarydoctrines.com returns 404 for 2012). mod.gov.in is blocked as above. |
| 2015-16 (official PDF) | The ddpmod.gov.in link is malformed ("...eff87e714ee018fXXXXXX695f5..."), and the server returns 404. The old URL `mod.gov.in/sites/default/files/AR1516.pdf` returns 404. Only the third-party text was used. |
| mod.gov.in listing API | Needs an `apikey` header (taken from the site's JavaScript). The request was blocked by the session's permission system, and I stopped there. |
| web.archive.org | "Blocked by egress policy" from this machine. |
| idsa.in WordPress media API | 403. The IDSA page for MoD AR 2004-05 links to an MEA report PDF instead. |

To close the gaps: open https://mod.gov.in/en/annual-report-archive in an ordinary browser, which loads the list (2002-03 to 2022-23 per the search snippets), and download 2005-06, 2006-07, 2007-08, 2009-10, 2010-11, 2012-13 and 2015-16 by hand.

---

## 4. Comparable figures (for a Manmohan Singh vs Modi comparison)

**Main caveat:** no MoD Annual Report in this set gives a year-by-year total for imports from Israel, or a per-country breakdown of capital acquisitions. The figures below are one-off items. None of them adds up to a total by government.

### Value figures (money)

| Report (govt) | Figure | What it measures | Caveat |
|---|---|---|---|
| 2008-09 (UPA) | $ 1,56,966.50 (as printed) | BDL **export to** ELOP, Israel, of IRII, in 2007-08 | Indian export to Israel, not an import |
| 2010-11 (UPA) [third-party text] | Rs. 640.70 Cr; Rs. 611 Cr spent | Aerial reconnaissance system from IAI Elta (CAG summary, para 3.1) | Unverified against the official PDF |
| 2017-18 (NDA) | ₹ 1918 crore | DRDO-BDL contract "for the production and supply to the Indian Army" (in the MRSAM paragraph) | Indian vendor (BDL); the sentence does not name MRSAM |
| 2018-19 (NDA) | $30 million | Rafael purchase order **to** the Indian JV Astra Rafael Comsys (B-Net SDR for IAF) | Order placed in India by an Israeli firm; not a GoI import |
| 2018-19 (NDA) | ₹ 1430 crore **or** ₹ 14.30 crore (the document gives both) | CAG: idle boiler house built for the cancelled IMI BMCS plant (contract March 2009, cancelled March 2012) | The figures contradict each other; check CAG Report para 3.5 |
| 2024-25 (NDA) | Rs. 2959.63 Cr (16 Jan 2025) | MRSAM contract; missiles to be made by BDL (>50% indigenous content) | Contract with BDL, not IAI |
| 2013-14 / 2014-15 / 2017-18 / 2018-19 | ₹32,019 cr (12 progs) / ₹36,539.64 cr (10) / ₹52,000 cr (11) / ₹54,370 cr (11) | Total of all DRDO CCS-approved major programmes, which include LRSAM and MRSAM | Not Israel-specific; covers Agni, LCA etc. Do not attribute to Israel |
| 2025-26 | Rs.6.73 lakh crore (55 AoNs) | All DAC AoNs in FY 2025-26; SPICE-1000 is one of the named items | Not item-specific |

### Count and date figures

| Report (govt) | Figure | Type |
|---|---|---|
| 2009-10 (UPA) [third-party text] | 5-year joint UAV maintenance contract with IAI | count (years) |
| 2010-11 (UPA) [third-party text] | 300 TISAS-300 sights (Elbit) | count |
| 2010-11 (UPA) [third-party text] | 15 LLLWR radars contracted from Israel; 9 inducted | count |
| 2011-12 (UPA) | AWACS contract signed 2004 for 3 IL-76 platforms; inducted 2009, 2010, March 2011 (Israel not named in this report; 2007-08 third-party text says "procured from Israel") | count / date |
| 2017-18 (NDA) | First batch of 5 LRSAM handed to Navy, 2017 | count |
| 2018-19 (NDA) | Heron upgrade case "(IAF-10)" | count (as printed) |
| 2022-23 (NDA) | 4 MRSAM-Army flight tests, March 2022 | count |
| 2025-26 (NDA) | 4 MRSAM-Army flight tests, April 2025 | count |
| 2023-24, 2024-25 (NDA reports) | MRSAM DRDO-IAI contract signed 27 Feb 2009 (UPA period) | date |
| 2018-19 (NDA report) | IMI BMCS contract March 2009, put on hold June 2009 for "illegal gratification", cancelled March 2012 (UPA period) | date |
| 2018-19 (NDA report) | Searcher Mk-I import, 1998 | date |

### India-Israel Joint Working Group meetings, as dated in the reports (a count series)

| JWG no. | Date / place | Report |
|---|---|---|
| 3rd | Dec 2004, Tel Aviv | 2004-05 |
| 6th | 30 Dec 2007 to 1 Jan 2008, India | 2007-08 [third-party text] |
| 7th | 12 Nov 2008, Israel | 2008-09 |
| 8th | 22 Dec 2009 | 2009-10 [third-party text] |
| 9th | 15 May 2011, Tel Aviv | 2011-12 |
| 11th | 30 Jun 2014, Tel Aviv | 2014-15 |
| 12th | 13 Jul 2016, New Delhi | 2016-17 |
| 13th | 25-26 Apr 2017, Israel | 2017-18 |
| 14th | 2-3 Jul 2018, New Delhi | 2018-19 |
| 15th | 26-27 Oct 2021, Israel | 2021-22 [OCR] |
| 16th | 23 Jul 2024, New Delhi | 2024-25 |
| 17th | Nov 2025, Tel Aviv | 2025-26 |

Keyword-hit counts per report are in section 2. They measure how prominent the topics are, not procurement. Coverage is uneven, and several UPA-era years are third-party text or missing.

## Files in /home/user/Claude/docs/modi/3/

- `MoD_AR_YYYY-YY.pdf`: downloaded reports (2004-05, 2008-09, 2011-12, 2012-13 [contents page only], 2013-14, 2014-15, 2016-17 to 2025-26).
- `MoD_AR_YYYY-YY.txt`: `pdftotext -layout` output (form feed = page break).
- `MoD_AR_2020-21_OCR.txt`, `MoD_AR_2021-22_OCR.txt`: tesseract OCR, one form feed per PDF page.
- `MoD_AR_2022-23_decoded.txt`: the 2022-23 text layer with the +29 shift decoded.
- `thirdparty_text/militarydoctrines_india_YYYY_AnnualReport.txt`: third-party text conversions (2005 [garbled], 2006, 2007, 2008, 2009, 2010, 2011, 2013, 2015).
- `listing_pages/`: the ddpmod.gov.in annual-report list pages, as downloaded.
