# Findings

Working file. Updated as each item is finished. Every figure below is quoted from a downloaded file in `./docs/`.
Sections marked IN PROGRESS are not finished.

## Download log (updated)

| Item | URL | Result |
|---|---|---|
| RS Q1520 (12 Mar 2025) | rsdebate.nic.in/bitstream/123456789/757376/1/PQ_267_12032025_U1520_p330_p334.pdf | First link hit a CAPTCHA page. Later obtained through the Rajya Sabha question search: `docs/1/RS_267_U1520.pdf`. |
| RS Q399 (3 Dec 2025) | mha.gov.in/MHA1/Par2017/pdfs/par2025-pdfs/RS03122025/399.pdf | mha.gov.in refused (403). Later obtained through the Rajya Sabha question search: `docs/1/RS_269_U399.pdf`. |
| Standing Committee on Defence, 9th report | eparlib.sansad.in/bitstream/123456789/2989702/1/18_Defence_9.pdf | eparlib reset the connection. Later obtained from sansad.in: `docs/1/SCOD_18_Defence_9.pdf` (89 pages). |
| Amnesty "Made in India" | amnesty.org | Downloaded: `docs/2/Amnesty_ASA2013272026.pdf` (42 pages) |
| HAL annual report 2024-25 | stockdiscovery.s3.amazonaws.com | This link refused (403). Later obtained from the NSE filing: `docs/2/HAL_AR_2024-25.pdf` (424 pages). |
| BEL annual report 2024-25 | bel-india.in | The site sends an incomplete certificate chain; fetched with the missing official intermediate certificate added (verification kept on): `docs/2/BEL_AR_2024-25.pdf` (195 pages). |
| Hyderabad Safe City tender | medianama.com | Downloaded: `docs/2/Hyderabad-police-tender.pdf` (89 pages) |
| Kolkata Police NIT-413 | kolkatapolice.gov.in | NOT OBTAINED. Connection reset every time; the Internet Archive copy also unreachable from here. |
| NFSU GeM bid, mobile forensic tool | beta.nfsu.ac.in | Downloaded: `docs/3/NFSU_GeM-Bid-Mobile-Forensic-Tool.pdf` (10 pages) |
| NFSU 66.pdf | beta.nfsu.ac.in | Downloaded: `docs/3/NFSU_66.pdf` (2 pages) |
| NFSU 67.pdf | beta.nfsu.ac.in | Downloaded: `docs/3/NFSU_67.pdf` (2 pages) |

## Task 1. Parliament answers — DONE except the "Israel: 7" answer (not found)

How these were obtained: through the two search pages you gave (sansad.in Lok Sabha and Rajya Sabha question search). Each answer's database record is saved as a `.json` file and, where the site holds one, the answer file (`.pdf` or `.docx`) is saved beside it in `docs/1/`. All answer files have a text layer. Rupee figures in the files that use a rupee symbol (LS Q4318 of 2018, LS *201 of 2024, LS Q625 of 2026, and the Q1994 annexure) were also checked by eye on the page image.

### 1a. The items you listed

| Item | Fact | Exact quote | File (docs/1/) | Page | Link |
|---|---|---|---|---|---|
| RS unstarred Q1786, 10 Aug 2005 (Shahid Siddiqui; MoS Defence Bijoy Krishna Handique) | Value of purchase contracts with Israeli companies, "last three years": Rs 11,882.54 crore. CONFIRMED. | "(b) & (c): Contracts have been concluded with Israeli companies for purchase of military hardware, equipment, ammunition etc. The total value of the purchase contracts, concluded during the last three years is Rs. 11882.54 Crores." | RS_205_U1786.pdf / .json | 1 | https://sansad.in/getFile/annex/205/Au1786.pdf?source=pqars |
| same | The answer says "last three years"; it does not print the years "2002-2005". | (as above) | | 1 | |
| RS unstarred Q4481, 16 May 2007 (Shobhana Bhartia; Defence Minister A.K. Antony) | Purchases from Israel 2002-2007 "over US $ 5 billion". CONFIRMED. | "(c) The defence purchases from Israel during the period 2002-2007 have been over US $ 5 billion." | RS_210_U4481.pdf / .json | 3 (answer text; the site's PDF has a garbled ministry heading on pp.1-2, the answer itself is clean) | https://sansad.in/getFile/annex/210/Au4481.pdf?source=pqars |
| same | Elta radar | "(b) M/s ELTA, Israel is the lowest bidder in response to a Request for Proposal (RFP) issued for procurement of some Radars for the Indian Air Force. However, no contract has been signed with the firm." | same | 3 | |
| LS unstarred Q2189, 5 Dec 2014 (Bhagwant Mann; Defence Minister Manohar Parrikar) | Two contracts with Israeli vendors in the current financial year; details withheld. No value given. | "Two contracts have been concluded with Israeli vendors during Current Financial Year in respect of capital procurement of defence equipment. Divulgence of details will not be in the interest of national security." | LS_16_3_Q2189.json (the site holds no PDF for this answer; text is from its database record) | — | search page |
| LS unstarred Q2819, 13 Mar 2015 (Pralhad Joshi; Manohar Parrikar) | Barak-1: Rs 875.49 crore. CONFIRMED. | "(a) & (b): Yes, Madam. The contract for procurement of Barak-1 Missiles for Indian Navy was signed in October 2014 with M/s Rafael Advanced Defence Systems Ltd., Israel at a cost of Rs.875.49 Crores." | LS_16_4_Q2819.json (no PDF held by the site) | — | search page |
| same | Not blacklisted | "(c) & (d): The Ministry has not issued any instructions blacklisting M/s IAI and M/s Rafael from doing business with Government of India. However, vigilance instructions on procurement proposals involving M/s IAI and M/s Rafael were issued in 2011." | same | — | |
| LS answer of March 2018 by Subhash Bhamre listing foreign-vendor contracts by country ("Israel: 7") | NOT FOUND. I read the database text of all 180 Defence answers of that Lok Sabha session (Feb-Apr 2018) and the 173 Rajya Sabha Defence answers of the same session. None gives a country-by-country count, and none says 7 for Israel. The nearest answers are in 1b below (rows marked ★). | | | | |
| RS unstarred Q1520, 12 Mar 2025 (Brij Lal; MoS Home Bandi Sanjay Kumar), "Forensic Science Laboratories" | Forensic labs scheme is "Nirbhaya funded"; Rs 245.29 crore approved for 30 States/UTs. No release figure is given. | "(i) Projects of 30 States/UTs to the tune of ₹245.29 crore have been approved under the Nirbhaya funded scheme for Strengthening of DNA Analysis and Cyber Forensic Capacities in State Forensic Science Laboratories." | RS_267_U1520.pdf | 2 | https://sansad.in/getFile/annex/267/AU1520_ITBmeb.pdf?source=pqars (obtained through the Rajya Sabha question search, not the rsdebate link) |
| same | Six more national cyber forensic labs under "Safety of Women" | "(viii) Setting up of 06 additional National Cyber Forensic Laboratories with a financial outlay of ₹126.84 crore has been approved under the umbrella scheme "Safety of Women"." | same | 4 | |
| same | Modernization of Forensic Capacities scheme | "(vi) A Scheme for Modernization of Forensic Capacities with a total financial outlay of Rs. 2080.5 Crore has been approved." ... "So far, funds to the tune of about ₹200 crore have been approved for 21 States / Union Territories for the component of "Modernization / Upgradation of Forensic Science Laboratories in States / Union Territories" and about ₹309 crore have been approved for 25 States / Union Territories for the component of "Mobile Forensic Vans for all districts and State FSLs in the country" under the Scheme." | same | 4 | |
| same | National Forensic Data Centre | "(c) The Government has approved establishment of National Forensic Data Centre under the umbrella scheme "Safety of Women" with a total financial outlay of ₹200.16 crore to systematically store and manage forensic data electronically." | same | 5 | |
| same | Other figures | 8th CFSL in Jammu "₹99.9 crore" (p.1); National Forensic Infrastructure Enhancement Scheme, 07 additional CFSLs "₹860.3 crore" (p.1); 09 NFSU off-campuses "₹1309.13 crore" (p.4); "34,626 Investigating Officers, Prosecutors and Medical Officers have been trained" and "18020 Sexual Assault Evidence Collection Kits" (p.2). No product or brand is named. | same | 1-4 | |
| RS unstarred Q399, 3 Dec 2025 (Sandeep Kumar Pathak; Bandi Sanjay Kumar) | Forensic-labs scheme: assistance to 20 States/UTs; State-wise annexure (reproduced below) | "Assistance has been provided to 20 States / UTs inter-alia for Strengthening of Cyber Forensic Capacities in State FSLs under the Nirbhaya funded scheme for Strengthening of DNA Analysis and Cyber Forensic Capacities in State FSLs. The State-wise list of these 20 States / UTs along with year-wise amount released for both DNA & Cyber Divisions is at Annexure-II." | RS_269_U399.pdf | 2-3 (text), 5 (Annexure-II) | https://sansad.in/getFile/annex/269/AU399_wy1o1g.pdf?source=pqars (obtained through the Rajya Sabha question search, not the mha.gov.in link) |
| same | CCPWC: Rs 116.5 crore for cyber forensic-cum-training labs | "The Ministry of Home Affairs has also provided financial assistance of Rs. 116.5 Crores under the 'Cyber Crime Prevention against Women and Children (CCPWC)' Scheme, to the States/UTs for setting up of cyber forensic-cum-training laboratories. So, far Cyber Forensic-cum-Training Laboratories have been commissioned in 33 States/UTs." | same | 3 | |
| same | Number of labs | "At present, 07 Central Digital Forensic Labs and 24 State Forensic Science Laboratories are operational across the country' to assist in investigation of cybercrime cases." | same | 2 | |
| same | NCFL Hyderabad set up under CCPWC | "A National Cyber Forensic Laboratory (Evidence) has been established in Hyderabad in the year 2018 under the Cyber Crime Prevention against Women and Children Scheme for Evidentiary purposes." | same | 2 | |
| same | Annexure-I: State-wise cyber crime cases 2021-2023; all-India totals 52974, 65893, 86420 | "TOTAL (ALL INDIA) 52974 65893 86420" | same | 4 | |
| Standing Committee on Defence, 9th report 2024-25 (89 pages, all read; full extraction in `docs/1/scod9_extract.md`) | 337 capital contracts, 12 with foreign vendors; countries named: Russia, USA and France only | "During the last financial year (2023-24) and current Financial year 2024-25 (upto December, 2024), total 337 capital acquisition contracts have been signed for capital procurement of defence equipment for Armed forces, out of which 12 contracts have been signed with vendors from foreign countries (Russia, USA and France) for capital procurement of defence equipment." | SCOD_18_Defence_9.pdf | PDF p.34 (printed p.27), para 3.7 | https://sansad.in/getFile/lsscommittee/Defence/18_Defence_9.pdf?source=loksabhadocs (the eparlib link reset; this is the Lok Sabha site's own copy) |
| same | Committee's observation repeats it and adds the items | "...out of which 12 contracts have been signed with vendors from foreign countries (Russia, USA and France) for capital procurement of defence equipment and the major defence equipments imported includes Assault Rifles, Missiles, etc. The Committee also note that the value of foreign capital procurement is also going down during the last three years and current year." | same | PDF p.57 (printed p.50), Part II para 10 | |
| same | Not stated in the report: the value of the 337 or the 12 contracts, a per-country split, vendor names. | | same | | |
| same | **Israel is mentioned once, in Hindi**, in the Ministry's oral evidence on why the capital budget was under-spent (it follows a remark that two of five Russian systems are held up). Confirmed on the page image. | "वैसा ही कुछ इश्यू इजराइल के उपकरण के साथ हुआ है।" [my translation, not document text: "A somewhat similar issue has occurred with Israel's equipment."] Which equipment, vendor, value or delay is not stated. | same | PDF p.14 (printed p.7), para 1.8 | |
| same | The English word "Israel" appears nowhere. IAI, Elta, MRSAM, LRSAM, Barak, Heron, Spike: no mentions. "M/s Eibit Systems Ltd" [as printed] appears once in a table of approved FDI/JV proposals (PDF p.45, para 3.18), with no country given. | | same | | |
| same | Foreign capital procurement by year (Rs crore): 35,746.70 for 2023-24 and 8,898.77 for 2024-25 up to Dec 2024. The report's own tables disagree for 2021-22 (39,651.02 in paras 3.8/3.9; 40,325.09 in para 3.10). See the extract for the full tables. | | same | PDF pp.35-37 | |

### 1b. Other answers since 2004 giving the number or value of defence contracts with Israel

| Date, House, Q no. | Fact | Exact quote | File (docs/1/) | Page |
|---|---|---|---|---|
| 10 Aug 2005, RS U1790 (Defence Minister Pranab Mukherjee) | One rifle contract with an Israeli company: US$ 18,074,634 | "(a) A contract for procurement of 5.56mm Assault Rifles along with certain accessories was signed by Ministry of Defence with an Israeli company at a total cost of US$ 18,074,634." | RS_205_U1790.pdf; RS_search_Defence_title_Israel_2004-2025.json | 1 |
| 2 Dec 2009, RS U1397 (A.K. Antony) | "A number of contracts", no figure | "A number of contracts were concluded with Israel during the last five years for acquisition of various types of defence equipment." | RS_search_Defence_title_Israel_2004-2025.json | — |
| 5 May 2010, RS U4347 (A.K. Antony) | AWACS contract date | "(a) The contract for supply of three Airborne Warning And Control System (AWACS) aircraft was signed with M/s Elta, Israel on 5th March 2004." | same | — |
| 28 Jul 2017, LS U2239 (Subhash Bhamre) | 5 contracts with Israeli vendors in "the last year and current year" | "(c) to (e): During the last year and current year, 5 contracts have been signed with Israeli vendors for capital procurement of defence equipment. No contract for supply of drones has been signed during this period." | LS_16_12_Q2239_UNSTARRED.pdf | 1 |
| same | All vendors: 160 contracts, Rs 2,30,722.77 crore; foreign: 61 contracts, Rs 1,23,142.30 crore | "During the last three years and the current year, 160 contracts involving Rs.230722.77 crore have been signed with Indian and Foreign vendors for capital procurement of defence Equipment and ammunition, out of which 61 contracts involving Rs.123142.30 Crore have been signed with foreign vendors, including those from Israel." | same | 1 |
| ★ 5 Feb 2018, RS U191 (Subhash Bhamre) | 9 contracts worth Rs 6,498.69 crore with Israeli vendors, out of 58 foreign contracts, "last three financial years" | "During the last three financial years, 96 contracts have been signed with Indian vendors for capital procurement of defence equipment for defence forces. During the same period, out of 58 contracts signed with foreign vendors, 9 contracts involving Rs.6498.69 crore have been signed with Israeli vendors for capital procurement of defence equipment such as missiles, radars, Weapons for Garuds, pods for aircraft and Laser Designation Pods." | RS_245_U191.docx | 1 |
| ★ 5 Feb 2018, RS U192 (Subhash Bhamre) | What was imported from Israel (no count) | "The major Defence equipment imported during last three years include rockets, simulator and component level repair facility for Tanks from Russia; Laser Designation Pods, Radars, Pods for aircraft, Weapons for garuds and missiles from Israel; aircraft, helicopters, missiles, artillery guns and simulators from USA and aircraft, High Zone Modules of Bimodular Charge System (BMCS) for 155 mm Guns from France." | RS_245_U192.docx | 1 |
| ★ 14 Mar 2018, LS U3034 (Subhash Bhamre) | 58 foreign contracts, 2014-15 to 2016-17; no country split | "(c) In the last three financial years (2014-15 to 2016-17), 58 contracts were signed with foreign vendors for procurement of defence capital equipment for Defence Forces." | LS_16_14_Q3034_UNSTARRED.pdf | 1 |
| ★ 21 Mar 2018, LS U4362 (Subhash Bhamre) | 192 contracts: 121 Indian, 71 foreign; no country split | "During the last three years and current year (upto January 2018), 192 contracts have been signed with Indian vendors (121 contracts) and foreign vendors (71 contracts) for capital procurement of Defence equipment for armed forces, out of which 74 contracts have been signed for Army; 84 for Navy and 34 for Air Force" | LS_16_14_Q4362_UNSTARRED.pdf | 1-2 |
| ★ 21 Mar 2018, LS U4318 (Subhash Bhamre) | Values: total Rs 2,43,069.47 crore; Indian Rs 1,16,583.02 crore; foreign Rs 1,26,486.45 crore | "During the last three years and current year (upto 31.01.2018), 192 contracts for capital procurement of defence equipment with total value of ₹243069.47 crore have been signed including 121 contracts with Indian vendors involving ₹116583.02 Crore and 71 contracts with foreign vendors for value of ₹126486.45 crore." (rupee signs confirmed on the page image) | LS_16_14_Q4318_UNSTARRED.pdf | 1-2 |
| 21 Mar 2018, LS starred 375 (Nirmala Sitharaman) | 96 Indian, 58 foreign | "During the last three years, 96 contracts have been signed with Indian vendors and 58 contracts have been signed with foreign vendors for capital procurement of defence equipment for Armed Forces." | LS_16_14_Q375_STARRED.pdf | 2 |
| 2 Apr 2018, RS U3853 (Subhash Bhamre) | No figure | "(a) to (c): Procurement of defence equipment is made from various indigenous as well as foreign sources, including Israeli vendors." | RS_245_U3853.docx | 1 |
| 1 Aug 2018, LS U2457 (text from search database) | 62 foreign contracts, Israel named, no split | "During the last three years and current year (upto June, 2018), 106 contracts have been signed with Indian vendors and 62 have been signed with foreign vendors including those from Russia, Israel, USA, France, UK and Germany for procurement of defence equipment for Armed Forces." | not saved as a file; from the Lok Sabha search record | — |
| 26 Jun 2019, LS U804 (MoS Shripad Naik) | 9 contracts with Israeli vendors in 2017-18 and 2018-19 | "(a) to (c): During the last two financial years (2017-18 & 2018-19), 09 contracts have been signed with Israeli vendors for capital procurement of defence equipment such as missiles, radars, software defined radios, search and rescue equipment (SAR) etc. and the delivery schedule of the equipments is specified in each contract." | LS_17_1_Q804_UNSTARRED.pdf | 1 |
| 9 Dec 2019, RS U2252 (Shripad Naik) | 18 contracts with Israel out of 93 foreign, 2014-15 to 2018-19 | "During last five financial years (2014-15 to 2018-19), 93 contracts have been placed on foreign vendors out of which 18 contracts have been signed with Israel for capital procurement of defence equipment for the Indian Armed Forces." | RS_250_U2252.docx | 1 |

Other Defence answers with Israel in the title were read and give no number or value (many say details are withheld for national security). The full Rajya Sabha list (27 answers, 2005-2019) is in `RS_search_Defence_title_Israel_2004-2025.json`. The Lok Sabha list (13 Defence answers, 2004-2019) is in the table rows above plus: Q1382 of 26 Nov 2007, Q1458 of 30 Nov 2006, Q2286 of 8 Dec 2005, Q4310 of 26 Aug 2004, Q1700 of 8 Mar 2010, Q775 of 7 Feb 2018, starred 246 of 2 Dec 2016, Q3382 of 5 Aug 2016, Q3223 of 18 Dec 2015, Q767 of 24 Jul 2015, Q3994 of 20 Mar 2015. Neither House's search shows any Defence question with Israel in its title after December 2019.

Limit of this search: the search pages match question titles. An answer that mentions Israel only in its body, under a title without the word, is found only where I read the whole session (done for Lok Sabha Defence answers Dec 2017 to Feb 2019 and Rajya Sabha Defence answers Feb-Apr 2018).

### 1c. CCPWC and forensic funding: State-wise tables and totals

| Date, House, Q no. | Fact | Exact quote | File (docs/1/) | Page |
|---|---|---|---|---|
| 11 Mar 2025, LS U1994 (Kanimozhi) | FULL STATE-WISE TABLE of CCPWC releases, 2017-18 to 2023-24, 36 States/UTs | "State-wise details of funds released to the States/UTs up to 31.03.2024 under CCPWC Scheme (Rupees in Crore)". Total row: "Total 93.13 0 2.65 0.36 3.75 22.35 10.69" (2017-18, 2018-19, 2019-20, 2020-21, 2021-22, 2022-23, 2023-24). The whole table is reproduced below. | LS_18_4_Q1994_UNSTARRED.pdf | 7 (table); 2 (text) |
| same | The same table is annexed again to LS U1459 of 29 Jul 2025 | "State-wise details of funds released to the States/UTs up to 31.03.2024 under CCPWC Scheme" | LS_18_5_Q1459_UNSTARRED.pdf | 5 |
| 5 Aug 2025, LS U2667 (MoS Home Bandi Sanjay Kumar) | CCPWC releases Rs 132.93 crore. MATCHES your figure. | "The Ministry of Home Affairs has released financial assistance to the tune of Rs. 132.93 crores under the 'Cyber Crime Prevention against Women and Children (CCPWC)' Scheme, to the States/UTs for their capacity building such as setting up of cyber forensic-cum-training laboratories, hiring of junior cyber consultants and training of LEAs' personnel, public prosecutors and judicial officers." | LS_18_5_Q2667_UNSTARRED.pdf | 2 |
| 28 Mar 2023, LS U4487 | Earlier total Rs 122.24 crore | "...has provided financial assistance to the States / Union Territories to a tune of Rs. 122.24 Crore from financial year 2017-2018 to 2022-2023 under Cyber Crime Prevention against Women & Children Scheme (CCPWC) for their capacity building..." | LS_17_11_Q4487_UNSTARRED.pdf | 2-3 |
| 9 Jul 2019, LS U2610; 8 Jan 2019, LS U4558; 11 Dec 2018, LS U183 | Earlier total Rs 93.12 crore | U183: "Rs. 93.12 crore have been released to all the States and UTs for cyber forensic training laboratory in each State/ UT and capacity building programmes." | LS_17_1_Q2610, LS_16_16_Q4558, LS_16_16_Q183 (_UNSTARRED.pdf) | 1; 3; 1 |
| 11 Dec 2018, LS U183 (MoS Home Hansraj Ahir) | CCPWC is paid from Nirbhaya funds | "Ministry of Home Affairs is implementing the 'Cyber Crime Prevention against Women and Children' (CCPWC) scheme from NIRBHAYA funds during the period 2017-2020, which inter alia, includes setting up of an online cyber-crime reporting portal, a National Cyber Forensic Laboratory, cyber forensic training laboratories in States/UTs, Research & Development, awareness campaign and capacity building." | LS_16_16_Q183_UNSTARRED.pdf | 1 |
| 8 Jan 2019, LS U4558 | CCPWC outlay Rs 223.198 crore | "...total estimated outlay of Rs. 223.198 crores and main features of the scheme are given below:" | LS_16_16_Q4558_UNSTARRED.pdf | 2 |
| 10 Dec 2024, LS starred 201 (Dilip Saikia) | State forensic labs (DNA and cyber): Rs 245.29 crore approved (MATCHES); Rs 185.28 crore released "so far" (your figure is 186.96; see Contradictions) | "(vi) In order to strengthen DNA Analysis and Cyber Forensic Capacities in State Forensic Science Laboratories (State FSLs), all projects (30) received from States/UTs have been approved to the tune of ₹245.29 crore. ₹185.28 crore have been released so far." | LS_18_3_Q201_STARRED.pdf | 4 |
| same | Six more national cyber forensic labs: Rs 126.84 crore | "...the Government of India has approved for setting up of 06 additional NCFLs in the country at the CFSL Chandigarh, Delhi, Kolkata, Kamroop, Bhopal, and Pune with a total outlay of ₹126.84 crore." | same | 3 |
| 3 Feb 2026, LS U625 (Putta Mahesh Kumar) | Same scheme, later answer: Rs 244.89 crore approved; names it "Nirbhaya funded" (see Contradictions) | "Projects worth ₹244.89 crore have been approved for 30 States / Union Territories under the Nirbhaya funded scheme for Strengthening of DNA Analysis and Cyber Forensic Capacities in State/UT FSLs." | LS_18_7_Q625_UNSTARRED.pdf | 2 |
| same | NCFL Hyderabad Rs 37.34 crore; six NCFLs Rs 126.84 crore under "Safety of Women"; Rs 22.51 crore used | "The Government of India has established a National Cyber Forensic Laboratory (Evidentiary) (NCFL (E)) at the CFSL, Hyderabad with a total financial outlay of ₹37.34 crore. Further, funds to the tune of Rs. 126.84 crore have been approved under the umbrella scheme "Safety of Women" for establishment of 06 NCFLs(E) in Central Forensic Science Laboratories located at Delhi, Chandigarh, Kolkata (West Bengal), Kamrup (Assam), Bhopal (Madhya Pradesh), and Pune (Maharashtra). So far ₹22.51 crore has been utilized." | same | 2 |
| same | State-wise list of cyber forensic divisions in State labs (32 rows: available / not available / under establishment) | Annexure, "State-wise list of Cyber forensic divisions available / under establishment in the State / Union Territory FSLs." | same | 4 |
| 28 Mar 2023, LS U4487 | State labs: Rs 175.32 crore released 2018-19 to 2022-23 "under Nirbhaya Fund" | "Further, in order to strengthen the Cyber Forensic and DNA Division in State Forensic Science Laboratories, Rs. 175.32 Crore have been released from financial year 2018-2019 to 2022-2023 under Nirbhaya Fund." | LS_17_11_Q4487_UNSTARRED.pdf | 3 |

None of these ten answers names Cellebrite, UFED or any other phone-extraction product.

**CCPWC State-wise table, copied from LS U1994, page 7 (Rupees in crore; checked against the page image).** Columns: 2017-18, 2018-19, 2019-20, 2020-21, 2021-22, 2022-23, 2023-24.

| S.No. | State/UT | 17-18 | 18-19 | 19-20 | 20-21 | 21-22 | 22-23 | 23-24 |
|---|---|---|---|---|---|---|---|---|
| 1 | Andhra Pradesh | 4.42 | 0 | 0 | 0 | 0.49 | 0 | 1.24 |
| 2 | Arunachal Pradesh | 1.65 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | Assam | 4.19 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | Bihar | 2.47 | 0 | 0.6 | 0.12 | 0 | 0 | 0 |
| 5 | Chhattisgarh | 2.59 | 0 | 0 | 0 | 0.29 | 0 | 0.39 |
| 6 | Goa | 1.63 | 0 | 0 | 0 | 0 | 0 | 0.29 |
| 7 | Gujarat | 2.72 | 0 | 0.73 | 0 | 0 | 0 | 0 |
| 8 | Haryana | 2.53 | 0 | 0 | 0 | 0.23 | 0 | 1.28 |
| 9 | Himachal Pradesh | 1.65 | 0 | 0.04 | 0.12 | 0.12 | 0 | 0 |
| 10 | Jammu and Kashmir | 1.7 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | Jharkhand | 1.82 | 0 | 0 | 0 | 0.34 | 0 | 0 |
| 12 | Karnataka | 4.46 | 0 | 0 | 0 | 0.4 | 0 | 0.96 |
| 13 | Kerala | 4.35 | 0 | 0 | 0 | 0 | 0 | 0.64 |
| 14 | Madhya Pradesh | 2.85 | 0 | 0 | 0 | 0 | 0 | 1.06 |
| 15 | Maharashtra | 4.58 | 0 | 0 | 0 | 0 | 0 | 0.92 |
| 16 | Manipur | 1.63 | 0 | 0 | 0 | 0.26 | 0 | 0 |
| 17 | Meghalaya | 1.62 | 0 | 0 | 0 | 0 | 0 | 0.06 |
| 18 | Mizoram | 1.62 | 0 | 0 | 0.12 | 0.12 | 0 | 0.16 |
| 19 | Nagaland | 1.63 | 0 | 0.08 | 0 | 0 | 0 | 0 |
| 20 | Odisha | 2.62 | 0 | 1.2 | 0 | 0.2 | 0 | 0 |
| 21 | Punjab | 2.55 | 0 | 0 | 0 | 0 | 0 | 0 |
| 22 | Rajasthan | 4.4 | 0 | 0 | 0 | 0.47 | 0 | 0.75 |
| 23 | Sikkim | 1.62 | 0 | 0 | 0 | 0 | 0 | 0.03 |
| 24 | Tamil Nadu | 2.99 | 0 | 0 | 0 | 0.35 | 0 | 0 |
| 25 | Telangana | 4.34 | 0 | 0 | 0 | 0 | 0 | 1.05 |
| 26 | Tripura | 1.64 | 0 | 0 | 0 | 0.12 | 0 | 0 |
| 27 | Uttar Pradesh | 4.71 | 0 | 0 | 0 | 0 | 0 | 0 |
| 28 | Uttarakhand | 1.66 | 0 | 0 | 0 | 0 | 0 | 0.75 |
| 29 | West Bengal | 4.32 | 0 | 0 | 0 | 0.24 | 0 | 0.26 |
| 30 | A&N Islands | 1.62 | 0 | 0 | 0 | 0 | 0 | 0 |
| 31 | Chandigarh | 1.61 | 0 | 0 | 0 | 0 | 22.35 | 0 |
| 32 | Dadra and Nagar Haveli & Daman and Diu | 3.20 | 0 | 0 | 0 | 0 | 0 | 0 |
| 33 | Delhi | 2.51 | 0 | 0 | 0 | 0 | 0 | 0 |
| 34 | Ladhak [as printed] | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 35 | Lakshadweep | 1.6 | 0 | 0 | 0 | 0 | 0 | 0.85 |
| 36 | Puducherry | 1.63 | 0 | 0 | 0 | 0.12 | 0 | 0 |
| | Total | 93.13 | 0 | 2.65 | 0.36 | 3.75 | 22.35 | 10.69 |

The annexure prints no grand total across years. By my own addition (not printed in the document) the seven yearly totals come to 132.93, the same as the Rs 132.93 crore stated in LS U2667. Two things to notice in the printed table: the whole 2022-23 release (22.35) is shown against Chandigarh alone, and the 2017-18 total is printed as 93.13 while the 2018-19 answers say Rs 93.12 crore.

**Annexure-II of RS Q399 (3 Dec 2025), page 5, copied as printed.** Title: "List of States / UTs to which assistance has been provided for Cyber Forensics under the Nirbhaya funded scheme for Strengthening of DNA Analysis and Cyber Forensic Capacities in State FSLs". Footnote: "*Funds have been released to these States/UTs since FY 2018-19."

| S.No. | State | Total release in last 03 years i.e. from FY 2022-23 to 2024-25 (in Crores) | Total release since FY 2018-19 (in Crores) | Amount for which UC received in GFR Form 12-C |
|---|---|---|---|---|
| 1 | Arunachal Pradesh | 0.865 | 0.865 | 0 |
| 2 | Assam | 1.125 | 1.125 | 0 |
| 3 | Chhattisgarh | 2.183 | 3.683 | 2,01,61,069 |
| 4 | Gujarat* | 0.6075 | 1.8225 | 1,08,01,037 |
| 5 | Himachal Pradesh* | 0 | 7.29 | 7,29,00,000 |
| 6 | Jharkhand | 1.6625 | 4.9875 | 3,26,79,489 |
| 7 | Karnataka* | 0 | 13.96 | 0 |
| 8 | Kerala | 1.625 | 6.455 | 4,82,72,502 |
| 9 | Meghalaya | 1.7715 | 1.9365 | 1,77,15,000 |
| 10 | Mizoram* | 0 | 4.19 | 4,19,00,000 |
| 11 | Nagaland* | 2.725 | 5.45 | 5,45,00,000 |
| 12 | Odisha* | 3.1425 | 9.4275 | 9,30,60,819 |
| 13 | Punjab* | 0 | 7.98 | 3,99,00,000 |
| 14 | Rajasthan* | 0 | 6.28 | 6,27,96,750 |
| 15 | Telangana | 2.98 | 2.98 | 0 |
| 16 | Tripura* | 0 | 2.11 | 2,11,00,000 |
| 17 | Uttar Pradesh* | 0 | 7.75 | 7,06,81,508 |
| 18 | Uttarakhand | 2.48 | 2.48 | 2,48,00,000 |
| 19 | Andaman & Nicobar Islands | 2.18 | 2.18 | 1,59,68,474 |
| 20 | Puducherry* | 3.395 | 6.9 | 6,05,33,389 |

The annexure prints no total row. The last column has no unit printed; the figures are written in rupee style. This table lists 20 States/UTs, while Q1520 and LS starred 201 speak of projects approved for 30.

### 1d. Nirbhaya Fund answers (Lok Sabha, 2014–2026)

146 distinct Lok Sabha answers with "Nirbhaya" in the title (25 in the 18th LS, 69 in the 17th, 52 in the 16th), dated 18.07.2014 to 07.08.2026. Files in `docs/1/nirbhaya/`; the full extract with every quoted passage and table is `docs/1/nirbhaya_extract.md`. All pages were text-searched; the tables and passages below were read, and the rows marked "checked" were checked again by me against the PDF. Rajya Sabha was not searched, and answers whose titles do not contain "Nirbhaya" are not in this set.

| Fact | Exact quote | File, page | |
|---|---|---|---|
| State forensic labs scheme, released/utilised (latest) | "Strengthening DNA analysis, cyber forensic & related facilities in SFSLs in 30 States/ UTs … 184.80" (column "Total Amount Released/ Utilised (Rs. In Crore)") | `LS_18_8_S283.pdf` (LS Starred *283, Women & Child Development, 07.08.2026), Annexure-I, p. 3 | checked |
| Same scheme, Aug 2024 | "Strengthening DNA analysis, cyber forensic & related facilities in SFSLs in 30 States/ UTs … 185.59" | `LS_18_2_U1997.pdf` (LS U1997, 02.08.2024), p. 2 | checked |
| Same scheme, appraised | "Strengthening of DNA analysis, Ministry of Home Affairs 252.79" (column "Amount appraised by EC (Rs. in crore)") | `LS_18_5_U1017.pdf` (LS U1017, 25.07.2025), Annexure-II, p. 6 | checked |
| CCPWC released/utilised (latest) | "Cyber Crime Prevention against Women & Children (CCPWC) / Sub-project under CCPWC … 179.00" | `LS_18_8_S283.pdf`, p. 3 | checked |
| CCPWC appraised | "Cyber Crime Prevention against … Ministry of Home Affairs 224.76" | `LS_18_5_U1017.pdf`, Annexure-II | checked |
| Safe City (8 cities) released/utilised | "Safe City for 8 Cities i.e. Ahmedabad, Bengaluru, Chennai, Delhi, Hyderabad, Kolkata, Lucknow, Mumbai … 1686.73" | `LS_18_8_S283.pdf`, p. 3 | checked |
| Whole fund | "a total amount of Rs 8212.85 Crore has been allocated under the Nirbhaya Fund. The total amount released and utilized out of the Nirbhaya fund is Rs 6581.84 Crore." | `LS_18_7_U1249.pdf` (LS U1249, 06.02.2026), p. 1 | checked |

Other released figures for the State forensic labs scheme, as the reader extracted them (Rs crore): 64.46 (26.07.2019, LS17 U5521 p.2), 162.33 (29.07.2022, LS17 U2153 p.3), 180.36 (08.12.2023, LS17 Starred 93 p.3), 183.02 (02.02.2024). Appraised: 131.09 (2019), 235.90 for 28 States/UTs (03.02.2023, LS17 U431 p.2), 252.79 (2025, 2026).

What the 146 answers do **not** contain:
- **Rs 186.96 crore and Rs 245.29 crore appear in none of these Lok Sabha answers.** Both are in Rajya Sabha unstarred 1909 and 2713 of December 2024 (section 1e).
- The released figure for the forensic labs scheme goes **down** from 185.59 (Aug 2024) to 184.80 (Aug 2026). No answer explains why.
- No answer names Cellebrite, UFED, XRY, Oxygen, Magnet or any vendor. None uses "mobile forensic tool", and none mentions the "Women Safety Division". The nearest is "33 Cyber Forensic cum Training Labs have been established in States/UTs" (LS17 U1055, 08.12.2023, p. 3).
- From December 2023 the answers give "released and utilized" as one combined figure; before that, released and utilised were two separate numbers.
- (Superseded: see R2 and section 1c.) The latest State-wise CCPWC / forensic lab split in the Nirbhaya-title answers is LS17 U840 of 05.02.2021, p. 8 (in lakhs, 36 States/UTs, reproduced in the extract). No later answer gives a State-wise split.

### 1e. Rajya Sabha December 2024: source of the Rs 186.96 crore figure

| Fact | Exact quote | File, page | Link |
|---|---|---|---|
| Forensic labs scheme: appraised, approved, released | Annexure "Details of 49 projects along with the amount appraised by EC, amount finally approved by Competent Financial Authority (CFA) … and the funds released/ utilized by different Implementing Agencies (IAs) out of Nirbhaya Fund" (₹ in Crores); row 9: "Strengthening DNA analysis, cyber forensic & related facilities in SFSLs in 30 States/ UTs 252.793 245.29 186.96" (appraised by EC / approved by CFA / released-utilised) | `docs/1/RS_266_U1909.pdf` (RS unstarred 1909, Women & Child Development, 11.12.2024, "Utilisation of Nirbhaya Funds", asked by Shri Sanjay Kumar Jha), Annexure p. 3. **Checked by eye.** | https://sansad.in/getFile/annex/266/AU1909_e91n13.pdf?source=pqars |
| Same row, one week later | Same annexure and figures: "252.793 245.29 186.96" | `docs/1/RS_266_U2713.pdf` (RS unstarred 2713, 18.12.2024, "NIRBHAYA Fund", asked by Shri Akhilesh Prasad Singh), Annexure p. 4 | https://sansad.in/getFile/annex/266/AU2713_75ilu8.pdf?source=pqars |
| CCPWC in the same table | "Cyber Crime Prevention against Women & Children (CCPWC) 195.83 / Sub-project under CCPWC 28.93 … 223.19 … 180.49" (appraised / approved / released-utilised) | `RS_266_U1909.pdf` p. 3 (checked by eye) | as above |
| Other rows on the same page (checked by eye) | Safe City (8 cities) "2840.05 2840.05 1577.76"; "Establishment of State of Art DNA Lab. at CFSL, Chandigarh 99.76 99.76 42.84" | `RS_266_U1909.pdf` p. 3 | as above |

### Task 1: Not obtained
- RS Q1520, RS Q399 and the Standing Committee report have since been obtained by other routes (see 1a).
- **The March 2018 "Israel: 7" answer.** Not found in either House (see 1a). If you have the question number or the news report that cites it, I can look it up directly.
- **Lok Sabha answers before 2014 and some 2014-15 answers** have no PDF on the site; the quotes come from the site's own database text.
- I did not open the roughly 80 Nirbhaya Fund answers (mostly Women and Child Development) that the Lok Sabha search lists for 2014-2026. Thirty-odd of them mention CCPWC in their text and may carry further scheme-wise or State-wise tables. Tell me if you want them read.

## Task 2. Documents read in full — DONE except Kolkata NIT-413 (not obtained)

### 2a. Amnesty International, "Made in India" (`docs/2/Amnesty_ASA2013272026.pdf`, 42 pages, all read)
Link: https://www.amnesty.org/en/wp-content/uploads/2026/07/ASA2013272026ENGLISH.pdf
Index number ASA 20/1327/2026; "First published in 2026" (p.2); "JULY 2026" (p.42). No day of publication and no author is printed.

**The complete extraction, with every quote and page, is in `docs/2/amnesty_extract.md`** (method, 16 shipment rows, every company, every HS code, DGFT/SCOMET passages, legal findings, recommendations). The main points:

Method
| Fact | Exact quote | Page |
|---|---|---|
| Data and period | "Amnesty International collected and analysed data on 2,580 shipments categorized within Chapter 93 and 16 shipments under Heading 8710 shipped between 7 October 2023 and 30 November 2025." | 8 |
| Sources | "Two different providers were consulted regarding items categorized under Harmonized System (HS) codes 9301-9307 and 8710, which cover most types of arms and ammunition and armoured and fighting vehicles, respectively." The providers are not named. | 7 |
| Right to Information request | "In September 2025, Amnesty International filed a Right to Information request under India's Right to Information Act 2005 to the Directorate General of Foreign Trade. The request sought details about export licences issued to Premier Explosives Limited and Blue Stampings & Forgings Limited for the transportation of arms to Israel Aerospace Industries Limited and Elbit Systems Land Limited ... No response was received prior to the publication of this report." | 8 |
| Right of reply | Letters to the Ministry of Defence and DGFT on 16 June 2026: "Neither agency had responded at the time of writing." Letters to companies between 23 June and 10 July 2026; no company response is quoted. | 8 |

Shipments (every one the report describes; no value, port or route is given for any)
| Indian exporter | Item | Quantity | Date | Recipient | HS code | Exact quote | Page |
|---|---|---|---|---|---|---|---|
| PLR Systems Private Limited | parts for IWI Negev machine guns | 10,571 | reporting period | not stated in the sentence | not stated | "...the Indian company PLR Systems Private Limited, a joint venture between the Adani Group and the Israeli weapons manufacturer Israel Weapon Industries (IWI), exported 10,571 parts for IWI Negev machine guns used by Israeli forces units." | 27 |
| PLR Systems | feeding trays | 30 shipments | 2024 and 2025 | not stated | not stated | "...in 2024 and 2025, PLR Systems exported 30 separate shipments of feeding trays, a metal plate that helps direct belted ammunition into machine gun chambers." | 27 |
| PLR Systems | "barrel case for Negev" | one shipment | not stated | IWI | "military weapons" | "One single shipment, from PLR Systems to IWI and categorized as "military weapons", actually includes a direct reference to the Negev, with the product description labelled as "barrel case for Negev"." | 27 |
| PLR Systems | bolt carriers and subassemblies | 33,033 | reporting period | IWI | 93059100 | "During the reporting period, PLR Systems exported 33,033 bolt carriers and associated subassemblies to IWI. All the shipments are categorized under HS 93059100..." | 28 |
| Indo-MIM Private Limited | automatic sears | more than 59,637 | reporting period | IWI | not stated | "Over the reporting period, Indo-MIM Private Limited exported more than 59,637 automatic sears to IWI." | 29 |
| Indo-MIM | automatic sears, count unspecified | two shipments, 28 kg | not stated | not stated | not stated | "This figure does not include two shipments (totalling 28 kilograms) where the number of items is unspecified." | 29 |
| Indo-MIM | weapons parts | 1,273 shipments (54 identified as for military use) | after 7 Oct 2023 | Israel; "almost all shipped to IWI" | not stated | "Indo-MIM Private Limited exported 1,273 shipments of weapons parts to Israel after 7 October 2023, representing hundreds of thousands of components. Based on the product description, 54 of these shipments were identified as destined for military use." | 29 |
| Kalyani Systems Strategic Limited [as printed here; "Kalyani Strategic Systems Limited" in Table 3] | "bodies" of 155mm artillery rounds | 9,600 | reporting period | Israel Military Industries | not stated | "During the reporting period, Kalyani Systems Strategic Limited, a subsidiary of the Bharat Forge Group, exported 9,600 "bodies" of 155mm artillery rounds." | 29 |
| Munitions India Limited (state-owned) | 155mm artillery rounds, labelled "Defence goods 155mm Shell HE" | 1,000 (one shipment) | not stated | Elbit Systems | not stated | "...the Indian state-owned company MIL supplied one shipment of 1,000 155mm artillery rounds to Elbit Systems." | 29 |
| Ashoka Manufacturing Private limited | "Con liner MT-02-1043 (6A003-Munitions Metal Parts)" | 320 items (one shipment) | not stated | MCT Materials Limited | not stated (SCOMET code 6A003 in label) | "...Ashoka Manufacturing Private limited, exported one shipment of 320 items labelled as "Con liner MT-02-1043 (6A003-Munitions Metal Parts)"." | 30 |
| Alpha Elsec Defence & Aerospace Systems | warheads "WH 5 KG Armed Assy" | 122 (one shipment) | December 2025 | Elbit Systems | not stated | "One shipment of 122 warheads, labelled "WH 5 KG Armed Assy", was supplied by Alpha Elsec Defence & Aerospace Systems to Elbit Systems in December 2025." | 31 |
| India Optel Limited (state-owned) | semi-conductor products incl. vanadium oxide sensors | 178 items | not stated | Semiconductor Devices Ltd. | "8710+" | "It exported various semi-conductor products categorized under HS code 8710+, a total of 178 items, including vanadium oxide 640 x 480 sensors and extender boards interface cards." | 33 |
| Advanced Weapons & Equipment India Limited (state-owned) | 81mm launchers | 120 | February 2024 | Elbit Systems | 8710 | "Shipment-level trade data shows that in February 2024 AWEIL exported 120 81mm launchers to Elbit Systems, under the HS code 8710." | 33 |
| not named | parts of missile interceptors | 39 shipments | reporting period | Rafael Advanced Defense Systems | 93059100 | "Thirty-nine of these shipments of military weapons consisted of various parts of interceptors used in missile defence systems exported to Rafael Advanced Defense Systems." | 27 |
| not named | parts of armoured vehicles | 15 shipments (16 on p.8) | reporting period | "military actors" | 8710+ | "...Amnesty International was able to obtain details about 15 shipments categorized under HS 8710+..." | 27 |
| not named | small arms parts | 315 shipments | reporting period | not stated | 93059100 | "The remaining 315 shipments of military weapons mostly consisted of small arms parts." | 27 |

Premier Explosives Limited is listed in the report's Table 3 and conclusion, and Blue Stampings & Forgings Limited in the Right to Information request, but no shipment is described for either.

HS codes and counts (Table 4, p.26, and pp.26-27)
| HS code | Count | Exact quote | Page |
|---|---|---|---|
| 9301-9307 | 2,581 shipments | "...between 7 October 2023 and 30 November 2025, 2,581 shipments of arms, parts and ammunition under HS codes 9301-9307 originating from India were exported to Israel." | 26 |
| 93051000 | 1,838 shipments, 54 suggesting military end-use | "1,838 / 93051000 / "Parts and accessories for revolvers or pistols" / Possible civilian and military use; 54 of the shipments under HS code 93051000 are linked to product descriptions that strongly suggest military end-use..." | 26 |
| 93059100 | 354 shipments | "354 / 93059100 / "Military weapons, other than revolver or pistol" / Military use; 39 of these shipments included parts of missile interceptors for air defence (to Rafael Advanced Defense Systems)" | 26 |
| 93069000 | 389 shipments | "389 / 93069000 / "Others" / Mainly consist of parts of ordnance, missiles, rockets and some items that cannot be identified based on product descriptions" | 26 |
| 8710 | 15 shipments | "15 / 8710 / "Armoured and fighting vehicles" ..." | 26 |

DGFT, SCOMET, minutes, withheld names
| Fact | Exact quote | Page |
|---|---|---|
| Licensing review is confidential | "This review before the Inter-Ministerial Working Group (IMWG) is confidential, with only the final outcome regarding the grant or denial of the licence being made public." | 24 |
| DGFT and SCOMET | "Arms and ammunitions fall under Category 6 of the SCOMET list and may be exported only with prior DGFT authorization." | 24 |
| No public record | "It operates through a confidential inter-ministerial process that is entirely opaque and has produced no public record of India's treaty obligations ever being assessed in the context of arms transfers to Israel." | 38 |
| Licensing minutes; withheld or removed company names | **The report says nothing on this.** The word "minutes" does not appear (apart from video timestamps), and neither do "redact", "withheld" or "anonym". It does not cite any DGFT or IMWG meeting minutes and does not say company names were removed from them. | whole report |
| Licences of named companies | No licence number, date, quantity or value is given for any company. | whole report |

Values: the report prints no money value for India-Israel arms trade at all, in any currency. Everything is a shipment count or an item count.

Inconsistencies inside the report (quotes in the extract file): 2,580 + 16 shipments on p.8 against 2,581 + 15 on p.26; small-arms parts "390,516" on p.5 against "at least 339,065" on p.27; the reporting period ends 30 November 2025 but the Alpha Elsec shipment is dated December 2025; letters to "the 15 companies" (p.8) against "the nine companies" (p.39).

### 2b. Hyderabad Safe City tender (`docs/2/Hyderabad-police-tender.pdf`, 89 pages, all read)
Link: https://www.medianama.com/wp-content/uploads/2021/04/Hyderabad-police-tender.pdf
**The complete extraction is in `docs/2/hyderabad_extract.md`** (all 23 line items with quantities, deposits and specification pages). Pages 4, 5, 6 and 16 were checked on the page image.

| Fact | Exact quote | Page |
|---|---|---|
| Identity | "Supply, Installation, Commissioning & Maintenance of Cyber Forensic Crime Tools for SAFECITY PROJECT-HYDERABAD CITY POLICE Govt of TELANGANA April-2021"; tender "TSTS/CS/SCP- Forensic/2020"; issued by Telangana State Technology Services "on behalf of Hyderabad City Police" | 1, 4, 2 |
| **Funding source** | **Not stated.** "Nirbhaya", "Home Affairs", "MHA", "WCD", "women", "Ministry", "scheme", "sanction" and "Government of India" do not appear anywhere in the 89 pages. | whole file |
| "Safe City" | Appears only as a label: the cover title; the email "safecityhyd@gmail.com"; and "As part of strengthening the Police Department & ensuring Hyderabad City is a 'Safe City', the Hyderabad City Police intends to use modern technology & latest tools in speedy solving of the Crimes and investigation." | 1, 4, 5 |
| Budget | Only mention: "the Committee shall finalize the quantities to be procured in this tender based on the commercial quotes received and availability of the budget" | 57 |
| Who pays the supplier | "Payments shall be made by TSTS to the Supplier..." | 7 |
| Cellebrite UFED | "UFED 4PC Ultimate with Cloud Analyzer, Chinex Add On with High End Laptop: Software & Hardware", quantity 5; bid deposit Rs 3,00,000 | 5, 16 |
| UFED specification | "...allow extraction of Cloud Data source tokens accessed by the Mobile Phone with or without consent." | 22 |
| Oxygen | "Oxygen Mobile Forensics detective Software", quantity 5; deposit Rs 1,25,000 | 5, 16 |
| MOBILedit | "COMPELSON MOBILedit forensic solutions", quantity 2; deposit Rs 25,000 | 5, 16 |
| MSAB XRY | "MSAB XRY mobile tool", quantity 1; deposit Rs 50,000. Specification: "Includes Android exploits for bypassing security locks" | 5, 16, 41-42 |
| Other phone and password tools | "ELCOMSOFT MOBILE FORENSIC BUNDLE Software" qty 2; "BelkaSoft Bundle" qty 1; "Black BAG Bundle tool" qty 1; "ADF TRIAGE Software" qty 3; "Passware Decryptum" qty 1 | 5-6 (specs pp.37-50) |
| Magnet / Axiom | Do not appear. | whole file |
| Prices | No unit price or total cost appears anywhere. Only per-item bid deposits. Quantities may vary "+/- 25%". | 13, 16 |

Brand names come from the item names and specifications; every "Make & Model" cell reads "<< To be specified>>".

### 2c. BEL annual report 2024-25 (`docs/2/BEL_AR_2024-25.pdf`, 195 PDF pages; all pages searched by script for every term, the pages quoted below read in full)

Source: https://bel-india.in (annual report 2024-25). Each PDF page is a two-page spread; "PDF p." is the page of the file, "printed p." the number printed on the page. Financial-note figures are "₹ in Lakhs" as the page headers say. The text layer shows the rupee sign as a backtick; on the pages marked (eye) the page image was opened and the ₹ sign and digits confirmed.

| Fact | Exact quote | PDF p. / printed p. |
|---|---|---|
| Joint venture with IAI | "To grow inorganically, your Company formed a Joint Venture (JV) with IAI, Isarel, viz. BEL IAI AeroSystems Pvt Ltd., as single point of contact (SPOC) for catering to product support of MRSAM." (spelling "Isarel" as printed) | 9 / 15 (eye) |
| JV date and purpose | "Bharat Electronics Limited (BEL) and Israel Aerospace Industries (IAI) have formed a joint venture company “BEL IAI AeroSystems Private Limited (BIA)” for providing post warranty product life cycle support in India. The JVC was incorporated on 25th September 2024 with its registered office in Delhi." | 49 / 94 (eye) |
| Money put in, shareholding | "An amount of ₹ 164 has been contributed towards equity capital in M/s BEL IAI Aerosystem Private Limited (BIAPL) during FY 2024-25. BIAPL was incorporated on 25 September 2024 under Companies Act, 2013 with an authorised share capital of ₹ 410 (BEL: 40%; IAI 60%) with an objective to establish Single Point of Contact (SPOC) for Carrying out Post Warranty Product Support Services." (₹ in Lakhs, so ₹164 lakh and ₹410 lakh) | 109 / 215 (eye) |
| Shares held | "BEL IAI Aerosystems Private Ltd., New Delhi … 164 … -" and "1,64,000 (Nil ) equity shares of INR 100 each fully paid" | 109 / 214 (eye) |
| JV accounts (un-audited) | Carrying amount "146"; "Net assets 364"; "Profit for the year (46)"; BEL's share "(18)"; Revenue "-" | 182-183 / 360-363 (eye) |
| Auditor on the JV | "…associates, namely BEL IAI Aero Systems Private Limited and GE-BE Private Limited, whose financial statements reflect the Group's share of loss of ₹ 18 Lakhs and net profit after tax of ₹ 3,572 Lakhs respectively…" | 143 / 282 (eye) |
| Israel conflict note | "In view of ongoing conflict in Israel, the Company has analysed the existing contract/agreements with companies based in Israel. In our opinion there is no material financial impact as on 31.03.2025." No contracts, values or company names are listed. | 128 / 253 (eye); repeated 178 / 353 |
| Exports to Israel (no value) | "Some of the countries to which your Company has exported its products and systems are France, Spain, USA, UK, Israel, Sweden, Mauritius, Armenia, Sri Lanka, Seychelles, and SEZs." | 35 / 66 |
| Exports to Israel (no value) | "Our products continued to find increased acceptance in France, USA, Spain, Israel, China, Mauritius, Sri Lanka, ASEAN, UK and Sweden, among other nations." | 9 / 15 |
| Elbit supply chain | "Your Company has established itself as a part of global supply chain of M/s Thales, SAAB, Elbit Systems, etc." | 35 / 66 |
| Customers met | List of international customers with whom interactions were held includes "Elbit Systems, Israel" and "IAI, Israel" | 35 / 67 |
| LRSAM | "Missile systems and C41 (Akash, LRSAM, Air Defence Control and Reporting System)" (PDF p.7) and "LRSAM & MFSTAR sub-systems for P17B/P17A." (PDF p.36). No rupee figure attached. | 7 / 10; 36 / 69 |
| Related-party table: BEL IAI | In standalone note 31(d) the BEL IAI column is "-" in every row except "Investment in Equity as on 31.03.2025 … 164". No sales, purchases, services, loans, dividends, receivables or payables with BEL IAI. "All transactions dealt with related parties are on arm’s length basis." | 131 / 258 (eye) |
| Related-party table: totals | "Purchase of Goods" 20,427 (BELOP 9,448; BEL-THALES 10,979); "Sale of Goods" 2,547 (GE BE); "Investment in Equity" total 25,065 | 131 / 258 (eye) |
| Imports | "Imports to the extent of around 13% (13%) of annual foreign exchange outgo are not covered by the Exchange Rate Variation (ERV) clause" | 133 / 262 |

What the report does **not** contain: the words Israeli, Elta, Rafael, HALBIT and Barak do not occur. MRSAM occurs once (the JV sentence above) and LRSAM twice; no rupee value, order value or quantity is attached to either. IAI itself is not listed as a related party, only the joint venture. No value is given for exports to Israel or for any contract with an Israeli company. Foreign exchange outgo and imports are not broken down by country or supplier. Full extract with more rows: `docs/2/bel_extract.md`.

Limits: not every one of the 195 pages was read line by line; text that exists only inside pictures would not be found by the term search.

### 2d. HAL annual report 2024-25 (`docs/2/HAL_AR_2024-25.pdf`, 424 PDF pages; all pages searched by script, the pages quoted below read)

Source: NSE filing of 30 Jul 2025, https://nsearchives.nseindia.in/annual_reports/AR_27176_HAL_2024_2025_A_30072025110348.pdf. Figures "₹ in Lakhs" unless the table says crore.

| Fact | Exact quote | PDF p. / printed p. |
|---|---|---|
| HALBIT is a 50% joint venture | "Halbit Avionics Private Limited (HALBIT) Design, Develop, Market & Support (Operations & Maintenance) Products. … 50% 50%" | 401 / 399 |
| HALBIT turnover 2024-25 | Table "(Amount in ₹ Crores)": "HALBIT Avionics Pvt. Ltd. 50 3.55 0.12" (HAL holding %, revenue from operations, profit before tax) | 61 / 59 |
| HAL's investment written off | "HALBIT Avionics Pvt Ltd -3,82,500(3,82,500-P.Y.) Shares of ₹100 FV each fully paid 383 383 / Less Provision for Impairment in value of Investment 383 383 / Net - HALBIT Avionics Pvt. Ltd. 0 0" | 218 / 216 |
| Related-party dealings with HALBIT (eye) | Note 49, clause 45A, HALBIT column: purchases of goods and services "50" (previous year "(24)"); sales "-"; outstanding on purchases "329" ("(326)"); outstanding on sales "321" ("(252)"); "Income on Rent, Water and Electricity Expenses" "134" ("(56)") | 282 / 280 |
| Disputed amount | "* Does not include disputed amount of ₹1686 lakhs (previous year - ₹ 1686 lakhs), as the same is shown under clause 2(b) in respect of M/s HALBIT Avionics Private Ltd." | 283 / 281 |
| HALBIT going concern | "The Company, as on 31 March 2025, has a net liability of ₹ 1015.30 lakhs (March 31st 2024: ₹1022.06 lakhs) … However, the bulk of its current liability is subject to the satisfactory completion of the performance obligations by the supplier, who is also a shareholder of this Joint Venture Company." | 304 / 302 |

What the report does **not** contain: the words Israel, Israeli, Elbit, IAI, Elta, Rafael, MRSAM, LRSAM and Barak do not occur anywhere in the 424 pages. The report never names HALBIT's other shareholder; the "supplier, who is also a shareholder" is not named. (That HALBIT's partner is Elbit is not stated in this document.)

### 2e. Kolkata Police NIT-413 (`docs/2/Kolkata_NIT413.pdf`, 29 pp., text layer; pp. 1, 3 and 12 also checked by eye)
| Fact | Exact quote | Page |
|---|---|---|
| Number, date | "No. : WBKP/CP/NIT-413/UPGRADATION CYBER LAB/TEN, Dated : 16.10.2025" | 1 |
| Buyer and purpose | "e-Tenders are invited by the Commissioner of Police, Kolkata … for Supply & Maintenance of different items/equipment for up-gradation of Cyber Crime Investigation Labs and Cyber Surveillance, Security & Awareness alongwith strengthening of Cyber Infrastructure as well as for developing a back-up infrastructure to provide timely support to the cyber crime investigation labs to enhance safety and security of Women under "Nirbhaya Project"." | 3 |
| Total estimate (MATCHES) | "Rs. 5,68,22,095/- (Rupees five crores sixty eight lakhs twenty two thousand ninety five) only including GST" | 3 |
| EMD (figure and words differ) | "Rs.4,00,000/- (Rupees four lakhs twenty thousand) only" | 3 |
| Dates | Published "17.10.2025 at 15.00 hrs."; bid closing "14.11.2025 up to 15.00 hrs."; technical opening "17.11.2025 at 15.00 hrs."; financial opening "To be intimated in due course." | 3 |
| Magnet (MATCHES) | "15 Magnet Axiom Cyber 1 No. 56,05,000.00 Bidder to specify" | 12 |
| MSAB (MATCHES) | "16 MSABXRY Pro 1 No. 1,94,70,000.00 Bidder to specify" | 12 |
| Oxygen (MATCHES) | "17 Oxygen Forensics Detective 1 No. 23,30,500.00 Bidder to specify" | 12 |
| Selection | "Note : Item-wise selection will be done." | 12 |
| XRY features (spec) | "The MSABXRY Pro should be able to Unlock Samsung Secure startup using brute-force for Qualcomm."; "should identify, extract and decrypt Huawei Private Space." | 20 |
| Funding wording | The only reference to money's source: "reserves the right to revise the quantity … as per requirement and/or availability of fund". No budget head, scheme or ministry is named. | 10 (cl. 7) |

- The same "Nirbhaya Project" sentence is repeated in Annexure I (bidder's declaration, "for the use of Kolkata Police") and in the Security Deposit bank-guarantee form.
- My arithmetic: the 18 BoM lines add to 5,68,22,095, the printed total. The three phone-extraction software lines add to 2,74,05,500, about 48% of the estimate. The rest is cameras, lenses, body-worn cameras, a drone ("Aerial imaging device"), forensic workstations and IKENA video software.
- What the document does and does not say: it describes the whole tender, including the XRY, Axiom and Oxygen lines, as work "under "Nirbhaya Project"". It does not use the words "Nirbhaya Fund", "Safe City" or "MHA", and does not name a budget head. Parliament lists Kolkata among the eight Nirbhaya-funded Safe Cities (LS18 S283, section 1d) and reports "9 Cyber Crime Investigation Lab completed" in Kolkata under Safe City (LS17 Q.1055); linking those answers to this tender is my inference. No award is held (L3 open).

- **Central releases for "Safe City Kolkata" (context, not a link to this tender).** LS starred Q299, 07.08.2026, Women and Child Development, "WOMEN SAFETY INITIATIVES IN WEST BENGAL" (`docs/1/nirbhaya/LS_18_8_S299.pdf`; https://sansad.in/getFile/lsapps/loksabhaquestions/annex/188/AS299_TPdQLX.pdf?source=lsapps): p.2, "The ongoing projects are Safe City project implemented in 8 Cities including Kolkata, Setting-up/ Strengthening WHDs, Cyber forensics and related facilities in SFSL in Kolkata." Annexure table "Details of funds released/ utilized for the projects in West Bengal", "Amount in Rs Crores": "Safe City Kolkata 0.00 26.25 0.00 25.00 1.97" for FY 2021-22 to 2025-26. NIT-413 (Oct 2025) falls in FY 2025-26; whether any of these releases paid for it is not stated.
- RS starred Q115, 13.12.2023 (`docs/1/statewise/rs/RS_262_S115.pdf` p.2-3): Safe City projects "approved by the Ministry of Home Affairs with centrally sponsored funding"; "Kolkata 181.32 132.57" (project cost; released/utilised, Rs crore, Central and State share).
- wbtenders.gov.in (10 Dec 2026): reachable from here, but the public "Results of Tenders" and "Tender Status" pages return "Your session in the client area has expired" / "Unauthorised Access" for every request, even after opening a session on the home page. The portal warns about networks that return "more than one IP address during the session", which fits this machine's proxy. Not pursued further; the award search needs your browser.

- **wbtenders "Results of Tenders", keyword "Nirbhaya" (11 Dec 2026, captcha typed by you; files `docs/2/wbtenders/results_of_tenders_Nirbhaya_11Dec2026.*`).** Three results; NIT-413 is not among them, so no award (AOC) for it was listed under that keyword on that date. One result is a Kolkata Police Safe City tender: tender ID "2021_WEBEL_330933_1", ref. "WEBEL/EOT/COM/20-21/00064", published "07-May-2021 04:45 PM", title "Supply, Installation, and Commissioning and Maintenance of video conferencing system at the courts and correctional homes within Kolkata Police jurisdiction for In Camera TI parade under the safe city women safety project (Nirbhaya).", org chain "WEBEL||COMMERCIAL DEPT.", AOC date ("contractDate") "21-Dec-2021", AOC file "SRSG_Broadcast_PO.pdf". Downloading the AOC file (second captcha, typed by you) returned "File Not Found" from the portal (`download/document/validate`, status 500). My note: this shows Kolkata Police's Safe City tenders were labelled "(Nirbhaya)" and that some were procured through WEBEL; it does not concern NIT-413's items.

- **NIT-413 status on wbtenders (11 Dec 2026, captcha typed by you; files `docs/2/wbtenders/tender_status_NIT413_11Dec2026.*`, `tender_summary_NIT413_2025_KP_928259_1_11Dec2026.json`).** Tender ID "2025_KP_928259_1"; org chain "KOLKATA POLICE"; "formOfContract": "Item Wise"; stage "Financial Bid Opening". Process: "Technical Opening" Completed; "Technical Evaluation" Completed; "Financial Opening" Completed; "Financial Evaluation" and "AOC" blank (not done). So **no award had been made** as of 11 Dec 2026, eleven months after the financial bids were opened.
  - Bids list (name, status, submitted): "4N6 Care Technologies Private Limited" Rejected-Technical (03-Dec-2025); "Cyint Technologies" Rejected-Technical (03-Dec-2025); "Krypton Systems" Admitted-Finance (01-Dec-2025); "K.S.ENTERPRISE" Admitted-Finance (13-Nov-2025); "PASCAL COMPUTERS PRIVATE LIMITED" Admitted-Finance (25-Nov-2025); "Pelorus Technologies Private Limited" Rejected-Technical (04-Dec-2025); "TIHOTS" Admitted-Finance (02-Dec-2025). Status updated "09-Jan-2026 11:55 AM" (rejections) and "09-Jan-2026 01:09 PM" (admitted).
  - Technical bids opened "09-Dec-2025 12:18 PM" by "RABINDRANATH MISTRI" (doc "technical_2164242.pdf"). Technical evaluation committee: chairperson "Addl. CP (II) Kolkata"; members "Jt.. CP (TP) Kolkata DC Cyber DD- in the rank of Jt. CP OC SW DD OC Cyber Forensic Lab Cyber Crime Branch Insp. Tanmoy Maiti STF" (as printed); summary "techsummary_2164242.pdf" (4215.34 KB), uploaded "09-Jan-2026 11:55 AM".
  - Financial bids opened "09-Jan-2026 01:09 PM" by "Hardeep Singh Jagpal" ("finance_2164242.pdf"); BOQ comparative chart "boqcomparativechart.xlsx" listed.
  - My note: Pelorus Technologies is one of the GeM sellers on your original list. Bids are item-wise, so the four admitted bidders may each have quoted on only some items; which bidder quoted for XRY, Axiom or Oxygen is in the BOQ chart, not yet downloaded.

- **NIT-413 BOQ Comparative Chart (downloaded 11 Dec 2026, captcha typed by you; `docs/2/wbtenders/NIT413_boqcomparativechart.xlsx`).** Created "09-Jan-2026 01:00 PM" by "RABINDRANATH MISTRI". Sheet BoQ1 lists the four admitted bidders (Krypton Systems, PASCAL COMPUTERS PRIVATE LIMITED, K.S.ENTERPRISE, TIHOTS).
  - For the forensic items the item names read "Magnet Axiom Cyber or Equivalent or Better", "MSABXRY Pro or Equivalent or Better", "Oxygen Forensics Detective or Equivalent or Better", "IKENA FORENSIC STUDIO or Equivalent or Better" and "DIGITAL INTELLIGENCE Digital Forensic Workstation FRED-S or Equivalent or Better" (the NIT's p.12 BoM has the names without "or Equivalent or Better"). Against each of these, Krypton, Pascal and TIHOTS show "TR" in both rate columns and K.S.ENTERPRISE shows "Not Quoted". No L1 is given.
  - Sheet "Not Quoted" lists exactly these five items with their estimated rates: FRED-S "3309900.00", Axiom "5605000.00", XRY "19470000.00", Oxygen "2330500.00", IKENA "1858500.00".
  - Ranked rates exist only for items 1–12 and 14 (cameras, lenses, memory cards, video cameras, light source, tripods, body-worn cameras, dry cabinet, "Aerial imaging device", forensic laptop). L1 bidders: Krypton Systems (items 1–4, 8–12, 14), PASCAL COMPUTERS (items 6–7), K.S.ENTERPRISE (item 5).
  - My note: "TR" is not defined in the file; on NIC GePNIC portals it is commonly used for "Technically Rejected". The three bidders rejected at the technical stage (4N6 Care Technologies, Cyint Technologies, Pelorus Technologies) are the ones whose names suggest forensic specialists, but which items each bid on is not in this file. **On this record, no admitted bidder has a valid price for the XRY, Axiom or Oxygen lines, so those items could not be awarded under NIT-413 as it stands.** Whether they were re-tendered is not known (check wbtenders "Cancelled/Retendered" and the new portal tenders.wb.gov.in).

- **Kolkata Police tender list on wbtenders (Tender Status, reference "WBKP/CP/NIT", 11 Dec 2026; `docs/2/wbtenders/KP_tender_status_p1_11Dec2026.json`, `…_p2_…`).** "tendersCount": 2568. Sorted by tender ID, newest first; the newest is "2026_KP_998969_1", "WBKP/CP/NIT-41/CBRN EQUIPMENT/DMG/TEN, Dated 03.02.2026" (Cancelled). None of the 20 newest (NIT-24 to NIT-41 of 2026, dated 30.01–03.02.2026) is for cyber, forensic or phone-extraction items. My note: no Kolkata Police tender on this portal is dated after 03.02.2026, which fits the State's move to tenders.wb.gov.in (not reachable from here). Paging is capped per captcha ("Limit reached").

- **Re-tender check: reference search "CYBER" (wbtenders Tender Status, 11 Dec 2026; `docs/2/wbtenders/CYBER_ref_*.json`).** "tendersCount": 78 (matches anywhere in the reference); rows 1–50 obtained, 51–78 (older, 2019 and before) not obtained ("Limit reached"). The newest match is NIT-413 itself ("2025_KP_928259_1"). **No later Kolkata Police tender with "CYBER" in its reference exists on wbtenders**; any re-tender after 03.02.2026 would be on tenders.wb.gov.in (not reachable from here).
  - Earlier Kolkata Police cyber tenders in the results (reference, stage as listed): "WBKP/CP/NIT- 66/Renewal Cyber Forensic equipment/Cyber PS/TEN, Dated. 06.03.2024" (Financial Bid Opening); "WBKP/CP/NIT- 23/CCTV Camera/ICD and Cyber PS/TEN, Dated. 30.01.2024" (Financial Bid Opening); "WBKP/CP/NIT- 155/Renewing of Licence /Cyber PS/TEN" (2023, Financial Bid Opening); "WBKP/CP/NIT- 157/Repairing of FRED /Cyber PS/TEN" (2023, Financial Bid Opening); "WBKP/CP/NIT- 150/Renewal and Procurement of Cyber" (2023, **AOC**); "WBKP/CP/NIT-152/ITEMS FOR CYBER LAB/TEN" (2022, Cancelled); "WBKP/CP/NIT-01/ITEMS FOR CYBER LAB/RE/TEN" (2022, **AOC**); "WBKP/CP/NIT-90/ITEMS FOR CYBER LAB/TEN" (2021, Cancelled); "WBKP/CP/NIT-33/ITEMS FOR CYBER LAB/TEN" (2021, **AOC**).
  - My note: four of these Kolkata Police cyber tenders (NIT-66/2024, NIT-23/2024, NIT-155/2023, NIT-157/2023) also sit at "Financial Bid Opening", the stage NIT-413 has been stuck at. The awarded ones (NIT-33/2021, NIT-01/2022, NIT-150/2023) are the place to look for actual purchases of extraction tools.

- **Kolkata Police cyber tenders: portal summaries (11 Dec 2026; `docs/2/wbtenders/kp_cyber_summaries/sum_*.json`, fetched by tender ID without captcha after the "CYBER" search).** Awards as recorded on wbtenders ("aocDetails"/"aocBidsList"):
  - **NIT-150/2023** ("WBKP/CP/NIT- 150/Renewal and Procurement of Cyber Forensic Equipments/STF and Cyber PS/TEN, DATED. 09.08.2023", ID 2023_KP_555929_1): AOC "contractDate": "27-Feb-2024", "contractValue": "9,087,737", file "Scan000127.02.24.pdf", "letterOfAward": "Manual". Awarded: "Pelorus Technologies Private Limited" "6,785,000"; "ESEC FORTE TECHNOLOGIES PVT. LTD." "658,053"; "Krypton Systems" "1,644,684". Rejected at finance: Cyint Technologies, Lab systems India Pvt Ltd, **Nextechno Gen Private Limited** (evaluator value "1,02,78,433.00", rank L5), Pyramid Cyber Security & Forensics. Technical committee chair "JT CP STF"; members "DC CYBER KP, AO KP, OC TECH. STF, OC CYBER PS KP". Financial evaluation summary "finsummary_1158081.pdf" uploaded 23-Feb-2024.
  - **NIT-33/2021** ("ITEMS FOR CYBER LAB", 2021_KP_333367_1): AOC "08-Jun-2022", "5,061,852" ("LoA.pdf"); awarded to M/s Systech "3,599,215", PKS DIGI BROADCAST SYSTEM AND SERVICE "1,034,622", R D ENTERPRISE "284,173", The Modern Enterpries "90,624", Krypton Systems "53,218".
  - **NIT-01/2022** ("ITEMS FOR CYBER LAB/RE/TEN", 2022_KP_364319_1): AOC "10-Jun-2024", "1,042,340" to Krypton Systems.
  - **Stuck at "Financial Opening" completed, no evaluation or AOC on the portal:** NIT-155/2023 "Renewing of Licence /Cyber PS" (bidders Cyint, Krypton, Pyramid Cyber); NIT-157/2023 "Repairing of FRED /Cyber PS" (Cyint, Krypton, TIHOTS); NIT-66/2024 "Renewal Cyber Forensic equipment/Cyber PS, Dated. 06.03.2024" (Cyint, Forensic Care Technologies, Krypton); NIT-413/2025.
  - Cancelled: NIT-90/2021 and NIT-152/2022 ("ITEMS FOR CYBER LAB"; NIT-152 "Cancelled before technical bid opening summary").
  - My notes: (1) the award for NIT-150 is marked "Manual", so a stalled portal stage does not by itself prove that nothing was bought under NIT-155, NIT-66 or NIT-413; (2) none of these titles mentions Nirbhaya; (3) Pelorus (₹67.85 lakh, NIT-150) and Nextechno Gen (later NIA's Cellebrite supplier) are both on your GeM seller list; which items each won is in the BOQ chart, not yet downloaded.

- **NIT-150/2023 documents (11 Dec 2026, captchas typed by you):** the BOQ comparative chart ("boqcomparativechart.xlsx") and the award letter ("Scan000127.02.24.pdf", 2787 KB) both returned "File Not Found" from `download/document/validate` after the captcha was accepted. The 2021 WEBEL AOC file gave the same result. My note: older documents appear to be purged from the portal; NIT-413's January 2026 files were still available. The items and brands Pelorus, Krypton and ESEC Forte supplied under NIT-150 therefore need an RTI to Kolkata Police (copy of the letter of award dated 27.02.2024, the purchase/supply orders, the financial evaluation summary "finsummary_1158081.pdf", and the comparative statement).

### Task 2: Not obtained
- **HAL annual report 2024-25:** the link you gave returns "AccessDenied"; obtained instead from the NSE filing (see 2d).
- **Kolkata Police NIT-413.** Now obtained (your upload, 10 Dec 2026); see section 2e below. Earlier note: kolkatapolice.gov.in resets every connection from this machine. A copy exists on the Internet Archive (`web.archive.org/web/20260808215739/https://kolkatapolice.gov.in/wp-content/uploads/2025/10/NIT413.pdf`) but the Archive also resets connections from here. None of the four figures or the "Nirbhaya Project" sentence could be confirmed. If you can download the file, put it in `docs/2/` and I will read it.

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

## Task 4. Court orders (Indian Kanoon) — DONE

Searches "UFED" and "Cellebrite" on indiankanoon.org (no block met). UFED: site reported 815 results but listed only 400 (oldest listed 29 Jul 2024), so most UFED results before mid-2024 were never shown. Cellebrite: 22 reported, 22 listed. Unique listed: 417; dated 2020 or later: 416; fetched 416; all 416 searched by script for UFED, Cellebrite, XRY, MSAB, Oxygen, Magnet, Axiom; 42 had a hit and each was read around every mention. **37 distinct orders** name a tool (41 documents incl. 4 duplicate copies). No order names Magnet/Axiom or MSAB by name; XRY in 2 orders, Oxygen in 3, always alongside UFED/Cellebrite. Each order's exact sentence naming the tool is in `docs/4/orders.csv` and `docs/4/orders.md` (four sampled quotes checked against the saved pages: all match).

Caveats: two orders name the tool only as not used (an NDPS trial; the Najeeb Ahmed/CBI writ); two are CIC RTI orders on FSL Delhi buying UFED kits; three are interim orders in one NIA appeal; offence and agency groupings are my reading of each order.

| Date | Court | Case | Agency | Tool / version | Offence | Link |
|---|---|---|---|---|---|---|
| 2026-11-03 | Chattisgarh High Court | Shahib Khan vs State Of Chhattisgarh | Cyber Forensic Lab, Police Headquarters, Atal Nagar, Raipur (report dated 18-07-2026, quoted in Hindi in the order) | UFED VER-7.66.1.150 (three phones); UFED VER-7.72.0.45 (one phone) | Cheating / online betting | https://indiankanoon.org/doc/167999338/ |
| 2026-10-08 | Income Tax Appellate Tribunal - Jaipur | Jadau Jewelles & Mfg. Pvt Ltd,Jaipur vs Assistant Commissioner Of Income Tax, ... | Income Tax Department (survey u/s 133A on 09.12.2020; report produced by ACIT, Central Circle-3, Jaipur) - who ran the tool is not stated | Cellebrite extraction report (no version) | Income tax (civil/tax) | https://indiankanoon.org/doc/119833544/ |
| 2026-09-24 | Delhi District Court | Cc No. 134/2019 In Fir No. 51/14 State vs . Anil Dutt Sharma Page 1 Of 263 | FSL, Rohini, Delhi (PW-50, Assistant Director) | Universal Forensic Extraction Device (UFED) of Cell Brite's (no version) | Corruption (PC Act) | https://indiankanoon.org/doc/80383032/ |
| 2026-08-31 | Bangalore District Court | State By vs Mohammed Ajaruddin | Not used - Nandini Layout Police Station IO admitted no UFED data was obtained | Universal Forensic Extraction Device (UFED) (no version) | Narcotics (NDPS) | https://indiankanoon.org/doc/132681838/ |
| 2026-08-13 | Kerala High Court | Prasanth T vs State Of Kerala | State Forensic Science Laboratory, Thiruvananthapuram (PW40, Assistant Director) | UFED Cellebrite 4PC Physical Analyzer; UFED Cellebrite device; UFED Cellebrite Physical Analyser (no version number) | Murder | https://indiankanoon.org/doc/42775239/ |
| 2026-08-05 | Calcutta High Court (Appellete Side) | Mallik @ Abdul Mallick vs The Union Of India | NIA (report filed by NIA) | Cellebrite Report (no version) | NIA case (offence not stated in order) | https://indiankanoon.org/doc/169300947/ |
| 2026-07-28 | Calcutta High Court (Appellete Side) | Md. Saddam @ Mohammad Saddam @ vs Unknown | NIA | Cellebrite Report/Extraction Report (no version) | NIA case (offence not stated in order) | https://indiankanoon.org/doc/42899761/ |
| 2026-07-14 | Chattisgarh High Court | Shahid @ Chishti Ansari vs State Of Chhattisgarh | Cyber Forensic Lab, Raipur (PW-14, Inspector) | UFED software of 7.66 version | POCSO / sexual offences | https://indiankanoon.org/doc/108612536/ |
| 2026-06-29 | Calcutta High Court (Appellete Side) | Md. Saddam @ Mohammad Saddam @ vs Unknown | NIA | Cellebrite report / Cellebrite report/Extraction report (no version) | NIA case (offence not stated in order) | https://indiankanoon.org/doc/184995818/ |
| 2026-05-30 | Delhi District Court | State vs Prashant Kumar Sinha | National Cyber Forensic Lab (NCFL), Dwarka, New Delhi - named as having the tools; phones later sent there | UFED, Oxygen and XRY (no versions) | Dowry death / cruelty | https://indiankanoon.org/doc/7122555/ |
| 2026-05-14 | Custom, Excise & Service Tax Tribunal | Ms Uttam Steel Alloys Pvt Ltd vs Principal Commissioner Of ... | Directorate of Revenue Intelligence (DRI) investigation; extraction by 'Shri Vishal Digital Forensic Expert' under panchnama | UFED Celebrite 7.60 forensic software | Customs / tax evasion | https://indiankanoon.org/doc/7487033/ |
| 2026-04-28 | Bangalore District Court | East Cen Crime Police Station vs Yash Kumar | East CEN Crime Police Station, Bengaluru (investigating officer, P.W.4) | UFED Celebrate device (sic; no version) | CSAM / obscenity (IT Act 67/67B) | https://indiankanoon.org/doc/161758866/ |
| 2026-04-21 | Bangalore District Court | Shruthi Pathak vs Kiran Raghv | FSL, Madiwala, Bengaluru (Dr. Kumuda Rani, Assistant Director) | Cellebrite; UFED software (no version) | Sexual harassment (IPC 354A etc.) | https://indiankanoon.org/doc/107186266/ |
| 2026-04-02 | Telangana High Court | Namubudri Mohan vs The State Of Telangana | TS FSL, Hyderabad (PW.40, Assistant Director) | UFED touch ultimate hardware/software | Murder | https://indiankanoon.org/doc/149367715/ |
| 2026-03-27 | Bangalore District Court | East Cen Crime Police Station vs Mithul | FSL, Bengaluru (mobile forensics section) | UFED 4PC version 7.60.0.222 Oxygen Forensic Detective version and XRY version | CSAM / obscenity (IT Act 67/67B) | https://indiankanoon.org/doc/129403926/ |
| 2025-12-24 | Central Information Commission | Amarpal Singh vs Forensic Science Laboratory | FSL Delhi (Rohini) - as purchaser of the equipment, not in a criminal case | UFED physical pro-ruggedized Kit; 06 UFED with cloud analyzers | Not a criminal case (RTI) | https://indiankanoon.org/doc/125397042/ |
| 2025-12-19 | Delhi High Court - Orders | Fatima Nafees vs Central Bureau Of Investigation | CBI - tools NOT used; petitioner's counsel suggests them, CBI counsel could not say whether available | Cellebrite UFED and Cellebrite Premium | Kidnapping / missing person | https://indiankanoon.org/doc/109135571/ |
| 2025-11-10 | Delhi District Court | State vs Ravinder Kumar | FSL (report sealed 'FSL CFD DELHI') | Universal Forensic Extraction Device (UFED) v7.69.0.1397; Physical Analyzer v7.67.0.15 | Extortion / criminal intimidation | https://indiankanoon.org/doc/115944887/ |
| 2025-10-13 | Kerala High Court | Shinoj vs State Of Kerala | State Forensic Science Laboratory, Thiruvananthapuram (PW15, Assistant Director) | universal forensic mobile phone data extraction device (UFED) (no version) | POCSO / sexual offences | https://indiankanoon.org/doc/60778611/ |
| 2025-09-27 | Delhi District Court | State vs Rishi Kumar Mishra | FSL Rohini (PW-42, Sr. Scientific Officer) | UFED of M/s Cellebrite Mobile Synchronization LTD version 7.3.0.809, Israel | Murder | https://indiankanoon.org/doc/126782228/ |
| 2025-08-02 | Bangalore District Court | Sit, Cid, Bengaluru vs Prajwal Revanna | Scientific Officer of Mobile Forensic Division (PW.21; other witnesses in the judgment are from FSL, Bengaluru) for SIT, CID, Bengaluru | cellebrite UFED4PC 7.69.0.1397; Oxygen / Oxygen Forensic Detective - 15.3.0.86 | Rape (IPC 376) | https://indiankanoon.org/doc/167219511/ |
| 2025-07-15 | Calcutta High Court (Appellete Side) | Vineeta Burman & Ors vs The State Of West Bengal & Anr | Cyber Forensic & Digital Evidence Examiners Laboratory, CID, West Bengal (Senior scientific examiner, CF & DEEL) | cellebrite physical analysed version 7.44.2.10 (sic) | Cheating / forgery / cyber fraud | https://indiankanoon.org/doc/42573768/ |
| 2025-07-11 | Central Information Commission | Amarpal Singh vs Forensic Science Laboratory | FSL Delhi (Rohini) - as purchaser of the equipment, not in a criminal case | UFED physical pro-ruggedized Kit; 06 UFED with cloud analyzers | Not a criminal case (RTI) | https://indiankanoon.org/doc/75101249/ |
| 2024-12-24 | Bangalore District Court | Pulakeshi Nagara P.S vs Syed Ismail Afaaq | FSL (PW.49 Dr. Kumuda Rani; articles received from 'the FSL registration counter') for Pulakeshi Nagar PS / CCB Bengaluru | Cellbrite, FTK (Forensic Tool Kit); UFED Software and Encase Software | Terrorism (UAPA) | https://indiankanoon.org/doc/138113227/ |
| 2024-11-18 | Delhi District Court | Cbi vs Vinay Kumar | CFSL, New Delhi (Computer Forensic Division assistant) at CBI's request | UFED mobile forensic software (no version) | Corruption (PC Act) | https://indiankanoon.org/doc/124186714/ |
| 2024-10-28 | Gauhati High Court | Page No.# 1/14 vs The State Of Assam | Central Forensic Science Laboratory, 'Urput', Kamrup, Assam (PW.15, Assistant Director) - as written in the order | UFED extraction device and physical analyser software | Corruption (PC Act) | https://indiankanoon.org/doc/198442448/ |
| 2024-10-08 | Delhi District Court | Smt Hemlata Bhardwaj vs Smt Uma Jain | FSL (not further identified) - result quoted from police action-taken report, PS Nihal Vihar | Universal Forensic Extraction Device (UFED) (no version) | Abetment of suicide | https://indiankanoon.org/doc/110113353/ |
| 2024-09-23 | Supreme Court of India | Just Rights For Children Alliance vs S. Harish | Forensic Science Laboratory (Computer Forensic Analysis Report CF/52/2020; lab not further identified in the passage) | UFED 4 PC | CSAM / obscenity (IT Act 67/67B) | https://indiankanoon.org/doc/37078038/ |
| 2024-07-29 | Bangalore District Court | Raghavendra Sr vs Thomas Newton | Group Cyber ID Technology Pvt. Ltd. (authorised officer issued the Analysis Report, Ex.P.6) for South-East CEN Crime Police Station, Bengalu | Cellebrite UFED 4PC (VER. 7.52); Cellebrite UFED Physical Analyzer (VER. 7.52); Cellebrite SIM card adaptor | CSAM / obscenity (IT Act 67/67B) | https://indiankanoon.org/doc/42652810/ |
| 2023-07-12 | Punjab-Haryana High Court | Raghbir Singh @ Shingara Singh vs State Of Punjab | FSL ('Mobile Forensics Lab' / 'Cyber Team'; lab not further identified) - report produced by State of Punjab | UFED Cellebrite Mobile Forensics Tool (no version) | Murder | https://indiankanoon.org/doc/195169609/ |
| 2023-06-26 | Delhi High Court | Parveen Rana vs State | Laboratory report Ex.PW-43/E (lab not named in the passage; the companion voice report is sealed 'FSL-V.L.N.-DELHI') | Universal Forensic Extraction Device (UFED) of M/s CelleBrite Mobile synchronization Ltd. (no version) | Murder | https://indiankanoon.org/doc/69267873/ |
| 2023-04-24 | Calcutta High Court (Appellete Side) | Riki Das @ Babai @ Goutam Das vs The State Of West Bengal & Anr | Laboratory of PW-10 (report folder marked '05-20-CFDEEL'; lab name not spelled out in the passage) | Cellebrite UFED 4PC Ultimate Version:7.40.0.85 & Cellebrite Physical Analyzer Version: 7.45.0.96 | POCSO / sexual offences | https://indiankanoon.org/doc/17493364/ |
| 2023-02-20 | Supreme Court - Daily Orders | Juli Gupta vs State (Govt. Of Nct Of Delhi) | Cellebrite Advanced Access (CAS) Lab - vendor report dated 09.01.2023 addressed to Director, FSL, Rohini, New Delhi | Cellebrite Advanced Access (CAS) Lab | Offence not stated in order | https://indiankanoon.org/doc/153891363/ |
| 2023-02-09 | Delhi High Court - Orders | Sunil Mathur vs State & Anr | FSL (not further identified) | Universal Forensic Extraction Device (UFED) of Cellebrite (no version) | POCSO / sexual offences | https://indiankanoon.org/doc/54767778/ |
| 2022-02-15 | Delhi District Court | State vs . 1) Sahil Mathur | FSL (PW-49; exhibits resealed with seal 'FSL, MSN, Delhi') | Universal Forensic Extraction Devise of M/s. Cellebrite Mobile Synchronization Ltd. Israel (no version) | Murder | https://indiankanoon.org/doc/138768903/ |
| 2021-12-13 | Karnataka High Court | Sri Chander Rajagopal vs State Of Karnataka | Forensic Science Laboratory (not further identified) for Indiranagar Police | Universal Forensic Extraction Device (UFED) of M/s CelleBrite Ltd. (no version) | Criminal breach of trust / data confidentiality | https://indiankanoon.org/doc/23039307/ |
| 2021-09-22 | Uttarakhand High Court | State Of Uttarakhand vs Abid Ali @ Asad Ali @ Ajit Singh @ Abu Bakar | FSL, Chandigarh (report dated 26.04.2010) | CelleBrite (no version) | Official Secrets / forgery (espionage-related) | https://indiankanoon.org/doc/152572760/ |

**By main offence:** Murder 6; POCSO / sexual offences 4; CSAM / obscenity (IT Act 67/67B) 4; Corruption (PC Act) 3; NIA case (offence not stated in order) 3; Not a criminal case (RTI) 2; Cheating / online betting 1; Income tax (civil/tax) 1; Narcotics (NDPS) 1; Dowry death / cruelty 1; Customs / tax evasion 1; Sexual harassment (IPC 354A etc.) 1; Kidnapping / missing person 1; Extortion / criminal intimidation 1; Rape (IPC 376) 1; Cheating / forgery / cyber fraud 1; Terrorism (UAPA) 1; Abetment of suicide 1; Offence not stated in order 1; Criminal breach of trust / data confidentiality 1; Official Secrets / forgery (espionage-related) 1

**By agency:** FSL (state, Delhi or not further identified) 20; State police cyber forensic lab 4; NIA 3; Tool named but not used 2; Income Tax Department 1; NCFL Dwarka 1; DRI (customs) 1; Police cyber/CEN station 1; CFSL (for CBI) 1; CFSL 1; Private forensic firm 1; Cellebrite vendor lab (for FSL Rohini) 1

**By year:** 2026 15; 2025 8; 2024 6; 2023 5; 2022 1; 2021 2

### Task 4: Not obtained
- UFED results beyond the first 400 listed (415 more reported by the site) were not shown by the site; not read.
- 374 fetched documents without a tool name were searched by script only, not read in full (364 are Andhra Pradesh HC pages where the site matched "UFE"/"UFES", not UFED).

## Task 5. Tender files — PARTLY DONE (one GeM bid, from your screenshots; the rest blocked)

### 5a. GeM bid GEM/2026/B/7172473 and reverse auction GEM/2026/R/647936 (NIA)

Source: screenshots you took on bidplus.gem.gov.in on 8 Dec 2026, saved as `docs/5/GEM_2026_*.png`. I read every figure off the images. The pages show no scheme, fund or head of account.

| Fact | Exact text on the page | File |
|---|---|---|
| Bid number, dates | "Bid Number: GEM/2026/B/7172473" … "Bid Start Date / Time: 06-02-2026 15:58:28" … "Bid End Date / Time: 02-03-2026 15:00:00" … "Bid Opening Date / Time: 02-03-2026 15:30:00" … "Quantity: 1" … "Average Turn Over of Last 3 Years: 245 Lakhs" | `GEM_2026_B_7172473_bid_details_1.png` |
| Buyer | "Ministry: Ministry Of Home Affairs" … "Department: Central Police Organisation" … "Organisation: National Investigation Agency (Nia)" … "Office: National Investigation Agency"; buyer name "Dushyant Singh", address "NATIONAL INVESTIGATION AGENCY, OPPOSITE CGO COMPLEX, LODHI ROAD, NEW DELHI … 110003" | same |
| Product offered by all five bidders | "Make : CELLEBRITE" / "Model : Cellebrite Unlocking Tool for Unlimited Actions with 1 Year Subscription License" | `GEM_2026_B_7172473_technical_evaluation_1.png` |
| Bidders and technical result | 1 CYPHY TECH SECURITY PRIVATE LIMITED (26-02-2026 16:07:20) "Disqualified"; 2 HGM TECHNOLOGIES PRIVATE LIMITED (28-02-2026 11:55:16) "Disqualified"; 3 LAB SYSTEMS (INDIA)PVT LTD (02-03-2026 10:07:04) "Qualified"; 4 NEXTECHNO GEN PRIVATE LIMITED (25-02-2026 15:00:22) "Qualified"; 5 REACH SPIRE PRIVATE LIMITED (02-03-2026 00:25:04) "Disqualified". EMD status for all: "Offline upload"; MSE/MII status for all: "N/A" | same |
| Reverse auction | "RA has been created for this Bid" … "RA Number: GEM/2026/R/647936" … "RA Start Date / Time: 22-03-2026 20:00:00" … "RA End Date / Time: 23-03-2026 20:00:00"; same NIA buyer | `GEM_2026_R_647936_RA_details.png` |
| **Winning price** | "List Of Sellers Qualified Financially": "1 NEXTECHNO GEN PRIVATE LIMITED … Item Categories : Software Based Solution for Mobile Phone Forensic and Photo Recognizer … ₹ 49799515.00 … L1"; "2 LAB SYSTEMS (INDIA)PVT LTD … ₹ 50566713.00 … L2" | `GEM_2026_R_647936_financial_evaluation.png` |

Notes:
- ₹49799515.00 is Rs 4,97,99,515, the NIA Cellebrite award figure you hold. The pages show L1 rank and a "View Contract" button; the contract itself was not captured.
- The status lines still read "Bid Status: Active" and "RA Status: Active" on the day of the screenshots.
- The pages do not show the bid PDF, the ATC/annexures or any funding source. The contract (behind "View Contract") and the bid document would be needed for scheme, fund and head of account.

### 5b. Bid document for GEM/2026/B/7172473 (`docs/5/GeM-Bidding-8910062.pdf`, 12 pages, read in full; you downloaded it on 8 Dec 2026)

| Fact | Exact quote | Page |
|---|---|---|
| Bid number, date | "Bid Number : GEM/2026/B/7172473" / "Dated: 06-02-2026" | 1 |
| Item, proprietary purchase | "Item Category Software Based Solution for Mobile Phone Forensic and Photo Recognizer (Q2) ( PAC Only )" | 1 |
| Estimated value | "Estimated Bid Value 49815000" | 2 |
| Payee | "Beneficiary : ACCOUNT OFFICER National Investigation Agency (NIA), Ministry of Home Affairs … (Pao Nia Hqrs New Delhi)" | 3 |
| Make in India waiver: Home Minister | "MII Purchase Preference No" … "Name of Competent Authority Shri Amit Shah" … "Designation of Competent Authority Hon'ble Home Minister of India" … "CA Approval Number 232" … "Competent Authority Approval Date 13-08-2025" … "Brief Description of the Approval Granted by Competent Authority As no other Company is manufacturing the software with same name and specifications" | 3 |
| Proprietary-article (PAC) approval | "Name of Competent Authority Ms Aparna N, IPS" … "Designation of Competent Authority SP(I&O)" … "NIA Hqrs New Delhi" … "CA Approval Number 232" … "2025-08-13" … "As no other Company is manufacturing the product with same name and specifications." | 4 |
| Brand fixed in the bid | "Make cellebrite" / "Model cellebriteunlockingtoolforunlimitedactionswith1yearsubscriptionlicense" | 5 |
| Features asked for | "Supported Files/Images 5. Cellebrite UFDR"; "Supported Features 1. Physical Data Analysis for Mobile Phone Data, 11. iOS Passcode Bypass, 13. OEM Cable Kit, 14. Phone connection wizard, 3. Password Recovery features to decrypt the devices" | 6 |
| Additional specification | "3. CLB Unlocking Tool 4. Unlimited Action 5. Cellebrite 6. Subscription 3 years 7. 3 years" … "12. … cellebrite.com" | 7 |
| Scope in the buyer's extra terms | "Scope of Work of Cellebrite Premium Tool Software has been uploaded. Bidder must have comply the scope of work and submit the supporting documents." The uploaded scope-of-work file itself is behind a link ("Click here to view the file") and is not in this PDF. | 10 |

What the bid document does **not** contain: any scheme, fund or head of account. "Nirbhaya" does not appear. The payee is the NIA's own accounts office.

Internal difference (as printed): the GeM category specification says support for "1" year (p. 6) and the model name says "1 Year Subscription", but the additional specification says "03 Years" and "Subscription 3 years" (p. 7).

**Already published:** this bid, the Home Minister's waiver and the ₹4,97,99,515 award have been reported by the Internet Freedom Foundation ("The Home Minister signed off on it…", internetfreedom.in), and then by The Wire and Al Jazeera (12 Nov 2026). I have not read those articles in full or compared them line by line with this PDF.

### Task 5: Not obtained
- **GeM contract for GEM/2026/B/7172473 ("View Contract" returns 404 for you) and the buyer-uploaded scope-of-work file; GeM bids GEM/2025/B/6087335, GEM/2026/B/8069531, GEM/2024/B/5555881, and the GeM contract search for the seven sellers:** bidplus.gem.gov.in and gem.gov.in drop the connection from this machine during the secure handshake (the proxy itself connects). A second, separate web-fetch service got HTTP 503 for every bid page. A web search for the four bid numbers found no copies on other sites.
- **Karnataka (kppp.karnataka.gov.in), Himachal (hptenders.gov.in), Kerala (etenders.kerala.gov.in):** same as GeM. The connection is dropped from this machine, and the web-fetch service gets HTTP 503. No CAPTCHA was reached.
- Likely cause (my inference): these Indian government sites refuse connections from non-Indian addresses. They would need to be opened from an Indian connection, by you or through a trusted Indian proxy added to this environment.

## Task 6. Forbes India — DONE

Files: `docs/6/forbesindia_2991371.html` (page as served), `docs/6/forbesindia_DefenceDeal_graphic.jpg` (the graphic, viewed by eye), `docs/6/globes_1001535026.html` (the Israeli report that cites it).

| Fact | Exact quote | File | Link |
|---|---|---|---|
| The item | Headline: "Graphic of the day: India's largest defence deals". It is a one-paragraph graphic item in the "News by Numbers" section, not a reported article. | forbesindia_2991371.html | https://www.forbesindia.com/article/upfront/news-by-numbers/graphic-of-the-day-indias-largest-defence-deals/2991371/1 |
| Date | "First Published: Feb 13, 2026, 14:54" | same | |
| Author | "By Samreen Wani" | same | |
| The whole text | "India cements France as its top defence partner with a record $39.7 billion deal for 114 additional Rafale fighter jets—nearly five times larger than any previous contract. The mega-order dwarfs 2018's $5.4 billion Russian S-400 deal and Israel's recent $8.6 billion missile package, clearly signalling India's strategic pivot toward Western military hardware." | same | |
| What the graphic says about Israel | "2026 / $8.6 bln (approx)"; "WHICH COUNTRY: Israel"; "FOR WHAT: SPICE-1000 precision-guided bombs, Rampage air-to-surface missiles, Air LORA air-launched ballistic missiles and the Ice Breaker missile system" | forbesindia_DefenceDeal_graphic.jpg | https://images.forbesindia.com/blog/wp-content/uploads/2026/02/DefenceDeal-2026-02-9442f92ff5c2a16c9e35777dd16a8ce0.jpg |
| **What the figure is attributed to** | The graphic's only source line: "SOURCE Media reports". No named publication, official, document or contract. The text paragraph gives no source at all. | same | |
| Wording | Forbes India calls it "Israel's recent $8.6 billion missile package" and marks it "(approx)". It does not use the words "agreed" or "signed", and does not say India "agreed arms deals". | both | |
| Where "agrees arms deals" comes from | Globes (Israel), 15 Feb 2026, by Dean Shmuel Elmas, headline "India agrees arms deals with Israel worth $8.6b - report": "Israel has agreed arms deals with India worth $8.6 billion in 2026, "Forbes India" reports, making Israel India's biggest weapons supplier after France." | globes_1001535026.html | https://en.globes.co.il/en/article-1001535026 |

In short: the $8.6 billion figure traces back to a Forbes India graphic that itself cites only unnamed "Media reports". Later reports (Globes and those that followed it) cite Forbes India as the source. I did not find an earlier original report behind "Media reports"; Forbes India does not identify one.

### Task 6: Not obtained
- The media reports Forbes India relied on. They are not named.

## Task 7. Company registry — NOT STARTED (only on your instruction, after login)

## Comparison with the Internet Freedom Foundation (IFF) articles

Articles read in full (through a web reader; I did not open IFF's linked Google Drive documents):
- **IFF-1:** Vikram Raj, "The Home Minister signed off on it. Who is cracking India's phones, and whose phones have they cracked?", 07 Nov 2026. https://internetfreedom.in/the-home-minister-signed-off-on-it-who-is-cracking-indias-phones-and-whose-phones-have-they-cracked/
- **IFF-2:** Vikram Raj, "Your cloud, your chats, even your Tinder. What the Home Minister signed off on before Cellebrite", 11 Nov 2026. https://internetfreedom.in/your-cloud-your-chats-even-your-tinder-what-the-home-minister-signed-off-on-before-cellebrite/

### A. Already published by IFF (our documents agree)
| Item | IFF | Our document |
|---|---|---|
| NIA Cellebrite bid GEM/2026/B/7172473, Amit Shah named as the authority for the Make in India waiver, estimate ₹4,98,15,000, award ₹4,97,99,515 to Nextechno Gen, five bidders | IFF-1 | `docs/5/GeM-Bidding-8910062.pdf` pp. 1–3; screenshots (5a). Match. |
| 1-year vs 3-year licence inconsistency in the NIA bid | IFF-1 raises it | Bid pp. 5–7 (5b). Match. |
| MHA Women Safety Division letter No. 23011/14/2024-WS-III, 7 Jan 2026, signed by an Under Secretary (IFF-2: exempts "422 items") | IFF-2 | NFSU bid GEM/2026/B/7339828 p. 3 cites the same number and date, authority "Shri Vikas Prasad, Under Secretary". Match on number and date; IFF does not name the Under Secretary. |
| Delhi Police Crime Branch bid GEM/2025/B/6087335 (estimate ₹4,18,02,189; award ₹4,98,04,850 to 3rd Eye Techno Solutions) | IFF-1, IFF-2 | On your list; we could not obtain it (portal blocked). |
| FSL Rohini bid GEM/2026/B/8069531 (MSAB XRY Pro; one bidder, Themis Forensics; contract GEMC-511687760885839, ₹4,58,72,000 for two units) | IFF-2 | On your list; not obtained. |
| SFIO (TNS Networking Solutions, ₹21,98,350 of which ₹11,99,780 Cellebrite; origin Israel); Kerala (Alibi Global, ₹99,99,910) | IFF-1 | Seller names on your list; contracts not obtained. |
| Cellebrite DI Ltd, Petah Tikva, Israel, named as sole proprietor in the NIA certificate | IFF-1 | Our bid PDF does not include the certificate; not checked. |

### B. Points where our documents add to or differ from IFF
1. **NIA approval date (worth checking).** Our bid PDF p. 3 gives the Make in India approval date as "13-08-2025". IFF-1 says the MHA letter of 20 Jan 2026 refers to an NIA note of **20 Aug 2025**, with the Home Minister approving on a note of **17 Jan 2026**. On those dates, the bid's 13 Aug 2025 is earlier than the NIA's own request. IFF-1 mentions the 13 Aug date; from what I read, it does not point out this gap. (Comparison of dates is mine.)
2. **The NIA bid's four other bidders and the runner-up price.** Your screenshots name all five bidders and the technical result: Cyphy Tech Security, HGM Technologies and Reach Spire disqualified; Lab Systems (India) and Nextechno Gen qualified. They also give the second-lowest auction price, Lab Systems at **₹5,05,66,713**. IFF-1 gives the count "five" and the winner; the report I read named no others.
3. **An earlier NFSU bid that uses the 7 Jan 2026 letter.** IFF-2 discusses an NFSU bid of **14 Oct 2026** (Delhi campus) and says it gives the approval date wrongly, as 7 Sep 2026. Our NFSU bid **GEM/2026/B/7339828 is dated 10 Mar 2026** (Bhopal campus). It gives the date correctly ("07-01-2026"), and its **buyer department is "Women Safety Division"** (p. 1). IFF-2 names the Women Safety Division only as the issuer of the letter.
4. **Nirbhaya Fund.** Neither IFF article mentions the Nirbhaya Fund, any scheme or any head of account. Our Parliament answers give the Nirbhaya-funded forensic scheme figures: ₹252.793 cr appraised, ₹245.29 cr approved, ₹186.96 cr released (RS U1909, 11.12.2024). CCPWC was ₹180.49 cr released at that date. None of our documents links a specific phone-tool purchase to Nirbhaya money. That the Women Safety Division handles the Nirbhaya Fund is not stated in any of our documents.
5. **Court orders.** IFF does not use court records. We have 37 orders from 2020 onward naming UFED/Cellebrite (XRY in 2, Oxygen in 3), with agencies, offences and tool versions (Task 4). Three are NIA orders in one Calcutta HC appeal.
6. **Other material IFF does not have:** the Hyderabad Safe City tender (UFED 4PC ×5, Oxygen ×5, MOBILedit ×2, XRY ×1, no funding source named); NFSU files 66 and 67; the MHA contradiction between ₹245.29 cr and ₹244.89 cr approved; Kolkata NIT-413 (in your other chat).

### C. On your list but not covered by IFF
- GeM bid **GEM/2024/B/5555881** and seller **Bhavi Commtech**: not mentioned in either article (based on the report I read).
- **Pelorus Technologies** appears in IFF-2 only as MSAB's distributor (citing The Wire); no contract.

### D. Inconsistencies within IFF's own articles (from the reader's report; not checked against IFF's documents)
- IFF-1 says "fifteen listings … spread across eleven tenders", but its table has 11 rows.
- Different Google Drive links are given in the two articles for the same three documents (the Crime Branch bid, the 108-page RFP and the 20 Mar 2025 MHA order). Downloaded and compared: the files are byte-identical, so this is not a discrepancy in substance.
- MediaNama 2020 list of Dwarka-lab tools differs between IFF-1 (UFED, Physical Analyzer, XRY, Oxygen, MOBILedit) and IFF-2 (Cellebrite, MSAB, Oxygen, Compelson).

### E. IFF documents we could pull for our own files
IFF links its source documents on Google Drive, including the Crime Branch bid and RFP, the Rohini MSAB bid, specifications and contract, the SFIO contract, the 20 Mar 2025 and 7 Jan 2026 MHA orders, the NIA certificate and specification, and the Oct 2026 NFSU bid. These would cover most of the Task 5 gaps. They are IFF's copies, so cite them as obtained via IFF.

### F. IFF's linked documents: downloaded and checked (8 Dec 2026)
All 25 Google Drive links downloaded to `docs/iff/`. Three pairs that IFF links differently in its two articles are **byte-identical files** (Crime Branch bid, 108-page RFP, MHA order of 20 Mar 2025), so the two articles point to the same documents; only the links differ. IFF's NIA bid copy is byte-identical to the one you downloaded (`docs/5/GeM-Bidding-8910062.pdf`).

| IFF claim | Checked in IFF's document | Result |
|---|---|---|
| Women Safety Division letter, 7 Jan 2026, 422 items, Home Minister's approval | `docs/iff/MHA_WSD_letter_7Jan2026.pdf` p.1: "to convey the approval of the Competent Authority i.e. Hon'ble Union Home Minister for exemption … for procurement of 422 items (Hardware 274; Software 129; Hardware and Software - 19)"; addressed to "Shri C. D. Jadeja, Executive Registrar, National Forensic Sciences University (NFSU)"; signed "(VikasPrasad) Under Secretary"; para 2: "The above order would also be applicable to all the Central Forensic Science Laboratories." | Confirmed |
| NFSU Oct 2026 bid gives approval date 7 Sep 2026 | `docs/iff/NFSU_bid_14Oct2026.pdf`: "GEM/2026/B/8053471", "Dated: 14-10-2026", "Department Name Women Safety Division", "Mobile Device Forensic Extraction Software (Q2)", "Estimated Bid Value 1500000", approval number 23011/14/2024-WS-III, "Approval Date 07-09-2026", consignee "Delhi Campus, Sector 3 Rohini" | Confirmed |
| SFIO contract: ₹21,98,350; Cellebrite from Israel | `docs/iff/SFIO_contract_GEMC-511687772082761.pdf`: "Generated Date : 25-Mar-2026"; "Brand : CELLEBRITE / Model: Cellebrite Digital Collector + Cellebrite Inspector Subscription for 3 years / Country Of Origin: Israel"; "Total Order Value (in INR) 2,198,350" | Confirmed |
| Rohini MSAB contract ₹4,58,72,000 to Themis | `docs/iff/Rohini_contract_GEMC-511687760885839.pdf`: "Generated Date : 06-Nov-2026"; "MSAB XRY PRO"; "Country Of Origin: Sweden"; "Total Order Value (in INR) 45,872,000"; seller "THEMIS FORENSICS PRIVATE LIMITED" | Confirmed |
| Crime Branch estimate ₹4,18,02,189 | `docs/iff/CrimeBranch_bid_6087335_a1.pdf`: "Dated : 25-03-2025"; "Estimated Bid Value 41802189" | Confirmed |


### G. IFF's scanned documents, read by eye
| Document | What it says (exact words) | Notes |
|---|---|---|
| MHA letter, 20 Jan 2026 (`docs/iff/MHA_letter_20Jan2026_NIA.pdf`) | From "Ministry of Home Affairs, Police Modernisation Division (Procurement Wing)". Subject: "Approval for one-time exemption … for procurement of Qty. 01 No Cellebrite Premium Tool (Software Based Solution for Mobile Phone Forensic and Photo Recognizer) with 03 years license by NIA". Refers to "NIA UO No. PC-42/001/UPED/NIA/2024-25-10962 dated 20.08.2025" and conveys "the approval of the Hon'ble Home Minister for one time exemption … of financial implication Rs. 4,98,15,000/-". Para 2: "concurrence of IFD (Home) vide Note dated 13.01.2026 and approval of Hon'ble Home Minister on Note dated 17.01.2026". Signed "(Vinod Kumar Dubey) AC (Procurement)", "ID Note No. D/21013/83/09.09.2025/PW.II/07 Dated, the 20th Jan' 2026". Header "80016/2026/ADMIN NIA-HQ". | Matches IFF. **This letter comes from the Police Modernisation Division, not the Women Safety Division.** The NIA purchase sits on a separate approval track from the NFSU/CFSL exemptions. |
| NIA Proprietary Article Certificate (`docs/iff/NIA_PAC_Cellebrite.pdf`) | "RULE 166 OF GFR-2017 - SINGLE TENDER ENQUIRY / PROPRIETARY ARTICLE CERTIFICATE". Product: "Mobile Forensic Hardware & Software Products (Cellebrite Premium)". "M/s Cellebrite DI Ltd., 94 Shlomo Shmelzer Rd. Petah Tikva 4970602, P.O.B. 3925, Israel, with its corporate office at 150 Beach Road, #08-05/08 Gateway West, Singapore 189720. The Company is the sole developer & proprietor of this product." "Cellebrite Premium is listed on GeM … as "Cellebrite Unlocking Tool for Unlimited Actions"". Signed "Superintendent of Police (I&O), NIA HQ, New Delhi". | Paras 3 and 4 ("Concurrence of finance wing … vide note para ____"; "Approval of the DG NIA, vide note para ____") are **left blank**. The handwritten date by the signature appears to read **"18/7/24"** (the last digit could be a 5; check the original). |
| NIA technical specification (`docs/iff/NIA_tech_spec.pdf`, 2 pp.) | Title "Cellebrite Premium Tool for Unlimited Actions with 3 Year License". Requires e.g. "Unlock Huawei devices with Kirin processor using brute-force capability"; "Unlock Samsung Secure startup using brute-force"; "brute-force (cold) on iPhone chip A8 all the way to A13 (iPhone 11 and iphone SE Gen 2) to determine the device passcode"; "Before-First-Unlock (BFU) extraction for iPhone 6 and above"; "identify, extract and decrypt Samsung Secure folder, Huawei Private Space and Xiaomi second space". | Both pages are signed with the same handwritten date, which appears to read "18/7/24". |
| Rohini MSAB XRY Pro specification (`docs/iff/Rohini_MSAB_spec.pdf`, 4 pp.) | Requires support "for iOS devices running up to iOS version 26.2"; collection of data from "Signal Private Messenger, Session, Silent Phone, Simplex, and Proton Mail, which utilize keystore-based security mechanisms"; "unlimited device unlocks"; speech-to-text "including (but not limited to) English, Hindi, Spanish, French, German, Arabic, Chinese". | Signed 10.07.2026 by "Dr. C P Singh DH(CFD)", "Dr. P.V. Jiju DD/PHY(CFSL)", "Dr. Kavita Goyal AD/CHEM", "Sh. Ankit Chaturvedi Jr.F/ACE(CFD)". |
| Rohini Oxygen specification, new licences (`docs/iff/Rohini_Oxygen_spec_10Aug.pdf`, 3 pp.) | "Support is required for 35,450+ device models"; "400+ locked Android devices"; image engine with "18 different categories: pornography, extremism, graphic violence, drugs, alcohol, weapons, gambling, child abuse…"; facial categorisation "faces wearing glasses, hats, and protective masks"; dataset support including "GrayKey"; "Validity 03 years on site". | Signed 10.08.2026 by "Sh. Geetesh Patel JF/ACE, Physics", "Ms. Annu Arora AD, IT", "Dr. P V Jiju DD, Physics **(External Member)**", "Dr. C P Singh DH, Physics (AV)". |
| Rohini Oxygen renewal specification (`docs/iff/Rohini_Oxygen_renewal_spec_20Aug.pdf`, 3 pp.) | The same specification text, with "Warranty/Subscription For 03 Years Subscription". | Signed 20.08.2026 by "Dr. C.P. Singh DH (CFD)", "Dr. P.V. Jiju DD (Phy), CFSL", "Sh. Ashish Saini Jr. F/ACE(CFD)", "Ms. Anu Arora AD (IT)". |

Novelty, checked against the **full text** of both IFF articles (downloaded and saved to `docs/iff/articles/iff1.txt` and `iff2.txt`; 5,483 and 7,362 words):
- **Already in IFF-1 (not novel):** the 13 Aug 2025 date being "five months before the Minister's note"; the certificate's blank finance-wing and DG lines; the Police Modernisation Division letter; Rule 166.
- **Novel:** the certificate's **handwritten date** appears to read 18 Jul 2024 (uncertain). IFF-1 says 13 Aug 2025 is "the date on the Proprietary Article Certificate", but the date written on IFF's own scan does not read 13 Aug 2025. Also novel: 13 Aug 2025 comes *before* the NIA's own request of 20 Aug 2025 (IFF compares it only with the Minister's note).
- **Novel:** the names of the Rohini committees, and a CFSL officer signing as "External Member" on all three specifications. IFF-2 says only "a four-member committee".

## Novel material (not in the IFF articles, as far as the articles show)

### N1. The 422-item list shows an earlier exemption that lapsed in October 2025
`docs/iff/MHA_WSD_letter_7Jan2026.pdf`, NFSU's enclosed list ("Approximate Cost", checked by eye):
- p.12 (Digital Forensics and Multimedia Forensics, hardware): "34 UFED for PC with Chinex Support … 4,800,000 … Exemption was upto Oct 2025, Hence now added in the list"; "35 UFED Touch 3 with Chinex Support and analytics … 5,600,000 … Exemption was upto Oct 2025, Hence now added in the list".
- p.19 (software): "64 Cellebrite Inseyets Offline 600,00,000 Proposal Submitted in July 2025"; "66 Mobiledit Forensic Tool 1,500,000 … However exemption was there upto October 2025"; "68 Cellebrite Premium 9,100,000 Exemption was upto Oct 2025, Hence now added in the list".
- NFSU's covering letter refers to an MHA letter "No. 23011/14/2024-WS-III dated 24.11.2025".

### N2. The earlier exemption: same file number, approved by the Home Minister on 15 Oct 2024
`docs/novel/NFSU_Title4_document_examination.pdf` (from beta.nfsu.ac.in): bid "GEM/2024/B/5558001", "Dated: 29-10-2024", NFSU, "Advance Document Examination System"; "Name of Competent Authority Ministry of Home Affairs"; "Designation of Competent Authority Hon'ble Home Minister"; "CA Approval Number No. 23011/14/2024-WS-III"; "Competent Authority Approval Date 15-10-2024"; "MII Purchase Preference No".
- So the **same Women Safety Division file** carried a Home Minister exemption from **15 Oct 2024**. The list says the exemption ran to October 2025, which matches the one-year limit in the 2026 letter (the matching is my inference). The tool list covered by the 2024 approval is not in our files.
- Note: this bid number, 5558001, is close to the number on your list, GEM/2024/B/5555881. It is **not** the same bid.

### N3. NFSU bought mobile/cloud extraction software in June 2024 *with* Make in India preference
`docs/novel/NFSU_Title1_mobile_cloud_extraction.pdf`: "GEM/2024/B/5077489", "Dated: 21-06-2024", NFSU, "DIGITAL FORENSIC PLATFORM SOFTWARE (Q3)" (title on NFSU's site: "Forensic Analysis Software for Hard Disk, Mobile and Cloud Data Extraction & Analysis"), "MII Purchase Preference Yes". This is before the Oct 2024 exemption, and the same category as the Mar 2026 NFSU bid that was exempted.

### N4. Women Safety Division's remit covers both the Nirbhaya Fund and NFSU
MHA web page (`docs/novel/MHA_women_safety_division.html`, https://www.mha.gov.in/women-safety-division) lists among the division's work: "Coordination and implementation of projects under Nirbhaya Fund"; "Matters related to the National Forensic Sciences University"; "National Forensic Infrastructure Enhancement Scheme"; "Scheme for Modernization of Forensic Capacities". This establishes that the **same division** handles both. It does **not** show that any phone-tool purchase was paid from the Nirbhaya Fund. NFSU's own campus building is described in budget documents under a separate line ("strengthening of National Forensic Infrastructure … off campuses of NFSU"), per a search summary I have not checked against the budget PDF.

### N5. NFSU Bhopal ATC (your upload): the Mar 2026 Women Safety Division bid is for a teaching lab, with no brand named
`docs/5/ATC_PurchaseBhopal.pdf` (21 pp., buyer's ATC for GEM/2026/B/7339828):
- p.1: "Tender for Mobile Forensics Tool - Comprehensive Academic Lab for Mobile Forensic and Intelligence Solution with Cloud and Chinese Phone support (30 students + 1 instructor Academic license)".
- p.19, clause 19: "Exemption from Make in India Purchase Preference: As per the No. 23011/14/2024-WS-III dated 07.01.2026 from Women Safety Division, Ministry of Home Affairs".
- p.18, clause 7: "Minimum Average Annual Turnover of the bidder (For 3 Years): 133 Lac". The GeM bid itself says "15 Lakh (s)". The two figures differ.
- p.21, Annexure-X: "Make:" and "Model:" are left blank. Features: "Bypass for locked or damaged devices (with lawful access)", "GPU-accelerated password recovery (for PINs, patterns, passcodes)", acquisition from "Chinese phones with customized ROM support".
- Your copy of the bid (`docs/5/GeM-Bidding-9102262.pdf`) gives bid end "20-03-2026 16:00:00", one hour later than the copy on NFSU's site (15:00). That suggests a later revision.

### N7. The 15 Oct 2024 Home Minister approval itself, and its 63-item list (your upload)
`docs/novel/upload_1730186565.pdf` (4 pp., read by eye):
- p.1: "No. 23011/14/2024-WS-III … Women Safety Division … New Delhi, the 15th October, 2024", to "Shri C. D. Jadeja, Executive Registrar, National Forensic Sciences University (NFSU)". Reply to "NFSU … letter No. NFSU_DC/4209/Prov./2024-25 dated 09.09.2024 seeking for exemption … for procurement of various equipment/hardware and software tools items to create an active infrastructure of forensics to assist the police and the judiciary for investigation of criminal cases."
- "I am directed to convey the approval of the Hon'ble Home Minister for exemption from Public Procurement (Preference to Make in India) Clause, for procurement of the items (list of 63 items enclosed as Annexure-I …)", "for a maximum period of one year". Signed "(Virender Kumar) Section Officer (Women Safety-III)".
- Annexure-I, "Forensic Electronics Division/Digital Forensics", "Cost (In Lacs)", checked by eye: "Magnet Axiom 42 Lacs"; "Belkasoft Evidence Center 38 Lacs"; "UFED for PC with Chinex Support 48 Lacs Mobile Forensic"; "XRY 48 Lacs Mobile Forensic"; "Oxygen Forensics 32 Lacs Mobile Forensic"; "Chipoff Lab 100 Lacs"; "UFED Touch 3 with Chinex Support and analytics 56 Lacs Mobile Forensic"; "Passware Kit 36 Lacs"; "Elcomsoft 37 Lacs Mobile Forensic"; "Cellebrite Premium 91 Lacs Mobile Forensic"; "MOBILedit Forensic 24 Lacs Mobile Forensic"; "Facial Recognition Software (3D) 30 Lacs". Usage column: "Regularly used".
- This is the exemption the 2026 list says ran "upto Oct 2025". The stated purpose is to "assist the police and the judiciary". The March 2026 Bhopal bid, by contrast, is for an academic lab.
- Your file `docs/5/GeM-Bidding-7082189.pdf` is bid GEM/2024/B/5558001 (same as N2). Its bid end date is "20-11-2024 11:00:00" against "19-11-2024 13:00:00" in NFSU's copy, which suggests an extended version.

### N6. Leads that could be obtained from an Indian connection
- **GeM "View Document" approvals.** Every GeM bid with an exemption carries an approval-document link of the form `bidplus.gem.gov.in/bidding/bid/downloadMseMiiDoc/<id>/<number>.pdf` (seen in a search result for bid 7293674). For the NIA bid this link is "Competent Authority Approval for not opting Make In India Preference : View Document" (p.3). It may hold the approval IFF says it has not seen. Unreachable from here.
- **The 15 Oct 2024 approval and its item list** (file 23011/14/2024-WS-III): RTI to the MHA Women Safety Division, or the GeM "View Document" link on GEM/2024/B/5558001.
- **Other NFSU tenders** on beta.nfsu.ac.in (the site is reachable from here) that cite the same file number.

## What is sourceable and new (checked against the full IFF text)

Each item below has a document in this repo. None of it appears in either IFF article (checked by text search of the full articles).

| # | Fact | Source document | IFF? |
|---|---|---|---|
| 1 | Home Minister's **first** Make in India exemption for NFSU: 15 Oct 2024, file 23011/14/2024-WS-III, 63 items, "to assist the police and the judiciary"; includes Cellebrite Premium ₹91 lakh, UFED Touch 3 ₹56 lakh, UFED for PC ₹48 lakh, XRY ₹48 lakh, Magnet Axiom ₹42 lakh, Elcomsoft ₹37 lakh, Oxygen ₹32 lakh, MOBILedit ₹24 lakh | `docs/novel/upload_1730186565.pdf` | IFF-2 notes only that an earlier exemption "upto Oct 2025" existed. It does not identify it, give its date or authority, or give the 63-item list. |
| 2 | NFSU bid citing that approval: GEM/2024/B/5558001, 29 Oct 2024, authority "Hon'ble Home Minister", date 15-10-2024 | `docs/novel/NFSU_Title4_document_examination.pdf`; `docs/5/GeM-Bidding-7082189.pdf` | No |
| 3 | NFSU mobile/cloud extraction bid of Jun 2024 **with** Make in India preference (GEM/2024/B/5077489) | `docs/novel/NFSU_Title1_mobile_cloud_extraction.pdf` | No |
| 4 | NFSU bid of **Mar 2026** (GEM/2026/B/7339828, Bhopal) lists **Women Safety Division as the buying department**. Its ATC describes an "Academic Lab … (30 students + 1 instructor Academic license)" with Chinese-phone support and lock bypass. Make/Model are blank. Turnover is 133 lakh in the ATC against 15 lakh in the bid. | `docs/3/NFSU_GeM-Bid-Mobile-Forensic-Tool.pdf`; `docs/5/ATC_PurchaseBhopal.pdf`; `docs/5/GeM-Bidding-9102262.pdf` | No (IFF-2 covers only the Oct 2026 Delhi bid) |
| 5 | Names of the NIA bid's other four bidders and result; runner-up Lab Systems ₹5,05,66,713 | `docs/5/GEM_2026_*.png` (your screenshots) | No (IFF-1: "Five bidders participated") |
| 6 | Handwritten date "18/7/24" (uncertain) on the NIA certificate and specification; bid approval date 13 Aug 2025 precedes NIA's 20 Aug 2025 request | `docs/iff/NIA_PAC_Cellebrite.pdf`, `NIA_tech_spec.pdf`, `MHA_letter_20Jan2026_NIA.pdf` | No |
| 7 | CFSL officer "Dr. P.V. Jiju" signs the Rohini MSAB and Oxygen specifications as "External Member"; the other committee members are named | `docs/iff/Rohini_*spec*.pdf` | No (IFF-2: "a four-member committee") |
| 8 | MHA's own description: Women Safety Division handles "projects under Nirbhaya Fund" **and** "Matters related to the National Forensic Sciences University" | `docs/novel/MHA_women_safety_division.html` | No (Nirbhaya never mentioned) |
| 9 | Nirbhaya-funded forensic scheme figures: ₹252.793 cr appraised / ₹245.29 cr approved / ₹186.96 cr released (RS U1909, 11.12.2024); later answers 185.59 and 184.80; CCPWC ₹180.49 cr | `docs/1/RS_266_U1909.pdf`, `docs/1/nirbhaya/` | No |
| 10 | 37 court orders (2020–2026) naming UFED/Cellebrite (XRY 2, Oxygen 3), with agency, offence, tool version; 3 NIA orders in one Calcutta HC appeal | `docs/4/orders.csv`, `docs/4/orders.md` | No |
| 11 | Hyderabad Safe City tender: UFED 4PC ×5, Oxygen ×5, MOBILedit ×2, XRY ×1 | `docs/2/Hyderabad-police-tender.pdf` | No |
| 12 | Kolkata Police NIT-413 (16.10.2025): MSAB XRY Pro ₹1,94,70,000, Magnet Axiom Cyber ₹56,05,000, Oxygen ₹23,30,500 in a tender described as "under "Nirbhaya Project"" | `docs/2/Kolkata_NIT413.pdf` pp.3, 12 | No (Kolkata not mentioned) |
| 13 | Articles A and B material: Parliament answers on Israeli defence contracts (e.g. RS U191, 2018: 9 contracts, ₹6,498.69 cr; RS U2252, 2019: 18 of 93); BEL–IAI joint venture (BEL 40%, IAI 60%, ₹164 lakh, for MRSAM); BEL's "no material financial impact" note on Israeli contracts; HAL report never naming Israel | `docs/1/`, `docs/2/BEL_AR_2024-25.pdf`, `docs/2/HAL_AR_2024-25.pdf` | No (IFF does not cover defence trade) |

Usable but **already published by IFF**, so cite IFF or the document with credit: the NIA bid, Shah's waiver and the ₹4,97,99,515 award; the 20 Jan 2026 letter; blank certificate lines; the 7 Jan 2026 letter (422 items); the Oct 2026 NFSU bid's wrong date; the Crime Branch, Rohini, SFIO, Kerala, Himachal, Karnataka and DMA purchases; the lapsed-Oct-2025 remark.


## Run of 8 Dec 2026: L16 (court orders), mirror test of L1/L2, L17 (State-wise tables)

### R1. RS unstarred Q3117, 20 Aug 2025 — Make in India exemptions for forensic tools (found during L17; not in either IFF article)
File: `docs/1/statewise/rs/RS_268_U3117.pdf` (text layer; 2 pp.). Link: https://sansad.in/getFile/annex/268/AU3117_UJCXEu.pdf?source=pqars

| Fact | Exact quote | Page |
|---|---|---|
| Question (Saket Gokhale) | "(b) whether the Ministry has provided any exemption from Make-in- India clause to purchases of forensic equipment and software by Delhi Police and CAPFs between the period January 2020 till date, if so, the details and the reasons for the exemption?" | 1 |
| Who answered | "MINISTER OF STATE IN THE MINISTRY OF HOME AFFAIRS (SHRI NITYANAND RAI)" | 1 |
| Rule | "As per para 14 of the said Order, the administrative department undertaking the procurement (including procurement by any entity under its administrative control), with the approval of their Minister-in-charge, may for reasons to be recorded in writing exempt any particular item or supplying entities from the operation of this order or any part of this order." | 2 |
| Answer | "Accordingly, exemption for "Make in India(MII) clause" has been provided only in two cases after satisfying the conditions as laid down in the MII order, to Delhi Police, since January 2020. No such exemption has been provided to Central Armed Police Forces (CAPFs) since January' 2020 for procurement of forensic equipment and software." | 2 |

Set against documents already held (dates only; no inference about intent):
- The answer is dated **20.08.2025**. The MHA letter of 20 Jan 2026 (`docs/iff/MHA_letter_20Jan2026_NIA.pdf`) records NIA's request as a UO of **20.08.2025**, the same day.
- The question covered only Delhi Police and the CAPFs. It did not ask about NIA or NFSU. The Home Minister's 15 Oct 2024 exemption for NFSU (`docs/novel/upload_1730186565.pdf`) therefore falls outside what was asked, and the answer does not mention it.
- The answer gives no item, vendor or date for the two Delhi Police exemptions.

### R2. L17 — State-wise CCPWC and State-FSL-scheme tables after 05.02.2021
Correction to the premise: two later State-wise tables were already in this file (LS U1994 of 11.03.2025, CCPWC to 31.03.2024, section 1c; and RS Q399 of 03.12.2025, State-FSL cyber releases). The search below found five more. Method: Lok Sabha keyword searches (15 terms, LS 17 and 18) and Rajya Sabha title searches (16 terms), answers dated after 05.02.2021 from Home Affairs / WCD (and Commerce, Finance for RS); 133 LS and 268 RS answer files downloaded to `docs/1/statewise/` and `docs/1/statewise/rs/`; every page with 15+ State names was checked for a CCPWC / State FSL heading. One RS file failed (RS 271 Starred 113, "Cyber crime and online financial scams": HTTP 000). All tables below have a text layer; those marked "eye" were also checked on the page image.

| Date, House, Q | Table (title as printed) | Unit | Total as printed | File, page |
|---|---|---|---|---|
| 08.02.2022, LS U1014 | "Details of funds released to the States/UTs up to 31.03.2021 under Cyber Crime Prevention against women & Children (CCPWC) Scheme", column "2017-21", 36 States/UTs | ₹ crore | "Total 96.13" | `LS_17_8_U1014.pdf` p.6-7 |
| 06.04.2022, RS U3892 | "Details of funds released to the States/UTs up to 31.03.2022 under Cyber Crime Prevention against women & Children (CCPWC) Scheme", column "2017-22" | ₹ crore | "Total 99.89" | `rs/RS_256_U3892.pdf` p.6 |
| 29.07.2025, LS U1483, Annexure-III (eye) | "Funds approved for strengthening of DNA Analysis and Cyber Forensic Capacities in State FSLs under Nirbhaya Funded Scheme", 30 States/UTs | ₹ cr | "Total 245.2954" | `LS_18_5_U1483.pdf` p.6 |
| 06.08.2025, RS U2078, Annexure-IV (eye) | "Details of funds released under the Cyber Crime Prevention against Women & Children (CCPWC) project under Nirbhaya Fund since inception", 36 States/UTs | Rs. crores | no total printed | `rs/RS_268_U2078.pdf` p.5 |
| 17.03.2026, LS U4120, Annexure-II (eye) | "List of States / UTs to which assistance has been provided for Cyber Forensics under the Nirbhaya funded scheme for Strengthening of DNA Analysis and Cyber Forensic Capacities in State FSLs", 20 States/UTs | crores; UC column in rupees | no total printed | `LS_18_7_U4120.pdf` p.5 |

Points from these tables (each is as printed):
- **245.29 has a State-wise breakdown.** LS U1483 Annexure-III lists 30 States/UTs with a printed total of "245.2954". Largest rows: "Maharashtra 53.7"; "Uttar Pradesh 15.51"; "Haryana 14.0564"; "Karnataka 13.96"; "Odisha 12.57"; "Jammu & Srinagar FSL 10.62".
- **CCPWC, RS U2078 (06.08.2025):** "Chandigarh 23.96" (eye-checked). LS U1994 (section 1c) already shows Chandigarh receiving 22.35 in 2022-23, the whole of that year's release. Other rows include "Lakshadweep 2.45" and "Ladakh Nil".
- **Lab status against money released.** RS U1189, 30.07.2025 (`rs/RS_268_U1189.pdf` p.2): "In Tamil Nadu the laboratory is only partially functional. In Lakshadweep and Ladakh, the laboratory has not been established." RS U3892 shows "Lakshadweep 1.60" released by 31.03.2022, and RS U2078, one week after U1189, shows "Lakshadweep 2.45" "released and utilised".
- **LS U4120 vs RS Q399 (same table, three months apart).** The release columns are the same, but several "Amount for which UC received" figures are higher in U4120: Chhattisgarh "3,51,59,931" (Q399: 2,01,61,069); Gujarat "1,15,57,661" (1,08,01,037); Kerala "4,82,93,502" (4,82,72,502); Telangana "1,76,49,403" (0). A & N Islands' "Total release since FY 2018-19" is "2.28" in U4120 against "2.18" in Q399, while its 3-year release stays "2.18". Jharkhand carries an asterisk in U4120 and not in Q399.
- **Tamil Nadu:** approved "4.87" in LS U1483, but absent from the 20-State cyber-forensics release list in LS U4120. My reading only: the table lists no cyber-forensics release to Tamil Nadu.
- Other answers in the set give lab counts or names but no money split by State (e.g. LS U2533 of 14.12.2021, LS U3136 of 22.03.2022, LS U1402 of 26.07.2022, RS U1164/U1184 of 08.12.2021: "28 States/Union Territories"). RS U1186 of 29.07.2026 says "Assistance has been provided to 30 States and Union Territories under the Nirbhaya funded scheme for Strengthening of DNA Analysis and/or Cyber Forensic Capacities in State Forensic Science Laboratories" (p.3), with no table.
- None of these answers names a product, brand or vendor.

### R3. L16 — Indian Kanoon UFED results beyond the first 400
Full table and method: `docs/4/extra/orders_extra.md` and `orders_extra.csv` (same columns as `docs/4/orders.csv`). 406 further documents fetched; **16 more distinct orders** name a tool (11 dated 2020 or later, 5 earlier); every quote checked against the saved page. Highlights, as written in the orders:
- **Three tools failed together.** Himachal Pradesh HC, 24.05.2021, rape bail (doc 191614737): "mobile phone of petitioner was found encrypted with PIN Lock and could not decrypted with XRY Version 9.3.0, Oxygen Forensic Detective Version 13.0.1.43 and UFED Version 7.40.0.85".
- **Raw extraction files demanded by an accused.** Bombay HC, 17.02.2020, death-sentence confirmation case 7 of 2019 (doc 189974748): prayer for "the raw data files from the UFED Touch and Encase software (in .ufd or .ufdr files ...)" from FSL Kalina.
- **Further CIC orders on FSL Delhi's UFED purchase files.** 28.02.2024 and 12.06.2024, same RTI applicant (Amarpal Singh) and files as the two CIC orders already in Task 4 (docs 186874133, 115077125).
- **Data volume.** Delhi HC, 17.01.2022 (doc 105872756): FSL Rohini "provide the data extracted from the abovesaid exhibits which is almost 04 TB of data".
- Others: HP HC 2024 (RFSL Dharamshala, "UFED 7.10.1.1080", POCSO); Kerala HC 2024 common order (UFED report, CSAM); Delhi HC 2020 and 2022; Bengaluru trial courts 2018 and 2021; Delhi trial courts 2013-2020 (FSL Rohini, "UFED of Cell Brite's Israel").
- No new order names Magnet/Axiom or MSAB. XRY and Oxygen appear once, in the HP order above.
- Combined with Task 4: 37 + 16 = 53 distinct orders (my addition).

### R4. Mirror test of L1 / L2 (bids.professionalutilities.com)
Files: `docs/mirror/` (results of every search page as served, in `search_pages.json` with each page's URL, filters, pagination and bid list; detail pages `detail/*.html`, table `forensic_bids.csv` with bid number, dates, ministry, department, organisation, office, title, quantity, estimated value, EMD, ePBG, evaluation method, mirror URL).
- **What the mirror can search.** Tests showed its search matches the item title, the buyer department and the bid number, not the tender text. A Kerala bid's office "Police Headquarters" and its buyer e-mail were not matched. Its detail pages carry buyer and money fields but no bid-document text ("items": [] for all 139 bids opened).
- **Result for L1/L2.** "CCPWC", "Nirbhaya", "Safe City", "Cyber Forensic cum Training", "Cyber Crime Prevention", and these combined with "forensic" or "UFED": **0 bids** each. None of the 139 detail pages contains "Nirbhaya", "CCPWC" or "Safe City". Because the tender text is not searchable here, this **does not test** whether any bid is Nirbhaya-funded. L1 and L2 still need the bid documents (Indian connection).
- Search totals: UFED 2, XRY 4, Cellebrite 5, Mobile Forensic 16, Cyber Forensic 7, Digital Forensic 60, Forensic 328, Extraction 438, Oxygen 1341 (first 600 read; mostly medical oxygen).
- **NFSU buys as "Women Safety Division".** A search for "Women Safety" returned 621 bids whose department is "Women Safety Division" (start dates 18.11.2025 to 27.11.2026, as far back as the mirror goes). Detail pages for the 33 forensic ones show "ministry": "Ministry of Home Affairs", "department": "Women Safety Division", "organisation": "National Forensic Sciences University" (32 of 33; one blank), office field "382007". Forensic titles among them include "Software Based Solution For Mobile Phone Forensic And Photo Recognizer" (GEM/2026/B/7640681, quantity 60, EMD 180000.00), "Comprehensive Mobile Forensic Tool with Cloud Support" (GEM/2026/B/7797629), "Comprehensive Academic Lab for Mobile Forensic and Intelligence..." (GEM/2026/B/8047243, quantity 2), "Mobile Device Forensic Extraction Software" (GEM/2026/B/8053471, estimate 1500000.00; GEM/2026/B/8149114, EMD 200000.00), and six "Integrated Multi-Source Forensic Extraction and Analysis Suite" bids (Oct 2026). IFF-2 names the Women Safety Division only as the author of the 7 Jan 2026 letter.
- **Named-brand bids not on your list or in IFF** (titles as the mirror gives them; estimate/EMD blank where shown blank):
  - GEM/2025/B/6658848, 10.09.2025, Home Department Kerala: "Ufed Cellebrite 4pc Software Renewal Key,Ufed Cellebrite Tou..." (quantity 10).
  - GEM/2026/B/7475976, 07.05.2026, Indian Railways: "A Set of High- End Forensic Workstation and Mobile Forensic ..." (detail page names XRY).
  - GEM/2026/B/8125736, 07.10.2026, Vigilance Department Haryana / Anti Corruption Bureau: "RENEWAL OF MSAB MOBILE FORENSIC SOFTWARE".
  - GEM/2026/B/8232959, 03.11.2026, Department of Higher Education / IIT Kanpur: "MSAB XRY Office Version– Logical & Physical with XAMN Pro" (EMD 40000.00).
  - GEM/2026/B/8240455, 05.11.2026, Home Department Chhattisgarh / State Forensic Science Laboratory, Directorate Raipur: "MSAB XRY Pro" (EMD 82000.00).
- Already known (yours or IFF's): Navy Cellebrite Inseyets 7657702 (estimate 17788500.00, EMD 355770.00) and 7953310; Himachal Directorate of Forensic Science Cellebrite Inseyets 7971176 (EMD 500000.00); Rohini 8069531 (EMD 1378000.00); Chhattisgarh SFSL 8208078.

### R5. Mirror check of the other session's leads (11 Dec 2026)
Pages fetched 11.12.2026 and saved in `docs/mirror/detail/`; rows added to `forensic_bids.csv`. Values as the mirror gives them; nothing here is confirmed on GeM.

| Bid | Title (mirror "category_name") | Buyer as shown | Qty | Estimate | EMD | Start → end | Mirror page |
|---|---|---|---|---|---|---|---|
| GEM/2026/B/8066220 | "Oxygen Forensic Detective (Advanced Digital Forensic Analysis Tool)" | Home Department Delhi; office "Rohini" | 2 | blank | 168000.00 | 25.09.2026 → 13.10.2026 | tenders/9927030 |
| GEM/2026/B/8065866 | "Renewal of Oxygen Forensic Detective Licenses" | Home Department Delhi; office "Rohini" | 4 | blank | 282000.00 | 25.09.2026 → 10.10.2026 | tenders/9926625 |
| GEM/2026/B/7890943 | "Renewal of Digital Collector" | Ministry of Defence / Department of Military Affairs / Indian Army; page shows "SOUTH WEST DELHI"; RA "GEM/2026/R/732366" | 1 | blank | blank | 14.08.2026 → 04.09.2026 | tenders/9725419 |
| GEM/2026/B/7645190 | "Software for Forensic lab Make and Model Oxygen Forensics Detective" | Ministry of Defence / Department of Military Affairs / Indian Army | 1 | blank | 74850.00 | 24.06.2026 → 04.07.2026 | tenders/9446868 |

- The two Oxygen bids and 8069531 (MSAB XRY Pro, EMD 1378000.00) were all posted by Home Department Delhi with office "Rohini" between 25 and 28 Sep 2026. "Digital Collector" is a Cellebrite product name (as in the SFIO contract, Task 2/IFF section); the bid title does not name Cellebrite.
- Search note: "Oxygen Forensic" avoids the medical-oxygen results that swamped the "Oxygen" search in R4.
- **Maharashtra (correction to my chat reply, not to this file):** the "₹2.23 crore and ₹2.20 crore" are the mirror's estimate fields for GEM/2026/B/7955045 ("estimated_value": "22300000.00", EMD 223000.00) and GEM/2026/B/7955327 ("22000000.00", EMD 220000.00), both "Mobile Device Forensic Extraction Software", 24.08.2026. They are not GEM/2026/B/8189387. That bid ("Advance Mobile Forensic Tool for Android", Directorate of Forensic Science Laboratories Maharashtra, office Mumbai, 06.11.2026 → 23.11.2026) shows no estimate and EMD 220000.00. Same EMD as 7955327; whether it is a re-tender is not stated.
- **Tamil Nadu:** GEM/2026/B/8054165 and 8054579 match on every field the mirror holds (Tamil Nadu Police, "Dgp Office", quantity 22, EMD 370000.00, ePBG 5.00, end 01.10.2026, "Total value wise evaluation"); posted six minutes apart on 21.09.2026. A duplicate is likely, but the mirror does not show whether either was cancelled. If one is a duplicate, the 20-bid total falls from 105 to 83 licences (my arithmetic).
- Cognyte, Verint, Corsight: the other session reports "0 of 0 tenders" for each on 08.12.2026. Not re-run here.

### R6. Indian Kanoon, orders from 1 Jan 2025 naming phone-extraction tools (post-award check, 11 Dec 2026)
Files: `docs/4/postaward/orders_postaward.csv`, `orders_postaward.md`, 43 search pages, 141 doc pages. Terms: Inseyets, "Cellebrite Premium", "Physical Analyzer", "Digital Collector", XRY, XAMN, MSAB, Axiom, "Oxygen Forensic", UFED, Belkasoft, MOBILedit, Elcomsoft, Passware, Cellebrite, and NFSU combined with each tool. 164 unique documents; 23 already held; 141 read. 109 of 111 UFED hits are false (Indian Kanoon stems "UFED" to "UFE"). Quotes for orders 2-4 below re-checked against the saved pages.

| Doc | Court, date | Lab | Quote |
|---|---|---|---|
| 117748545 | Delhi District Court, 24.02.2025 | FSL Rohini (extraction 06.05.2022) | "…Universal Forensic Extraction Device … & Oxygen Forensic Detective Tool." (two-column page; text runs together as printed) |
| 125324623 | Delhi District Court, 09.09.2025 | FSL Rohini (report 23.12.2021) | "PW9 Gaurav Sharma deposed that the Samsung mobile phone (Ex. MP1) was forensically analyzed using Oxygen Forensic Detective software." |
| 49912367 | HP High Court, 23.09.2025 | SFSL Junga (report 19.8.2016) | "The data was extracted with XRY version 6.14." |
| 156337854 | Karnataka High Court, 14.08.2026 | "the Forensic Science Laboratory" | "…subjected to Forensic acquisition using MSAB XRY ver.10.6.0 and the digital data were analyzed using forensic software MSAB XAMN 7.6.0…" |

- **No order matches a tendered buyer after its bid date.** Both Rohini orders describe 2021-22 extractions, before the Sep 2026 XRY Pro and Oxygen bids. My note: Rohini used Oxygen Forensic Detective by 2021, which fits bid 8065866 being titled a "Renewal". This is not evidence of an award.
- **No order names NFSU with a phone tool.** The only NFSU hit (Jharkhand CBI case, doc 58912746, 14.07.2026) concerns "AMPED FIVE" and "FTK imager" on video exhibits.
- **No hits** for Inseyets, "Digital Collector", Belkasoft, MOBILedit, Elcomsoft or Passware from 2025 on.
- Already-held orders from 2026: NIA "Cellebrite report" (Calcutta HC, 29.06, 28.07, 05.08.2026; appeal CRA (DB) 324 of 2025, extraction date not given); FSL Rohini UFED (24.09.2026); Cyber Forensic Lab Raipur "UFED VER-7.66.1.150" / "7.72.0.45" (03.11.2026; report dated 18-07-2026). These also show possession, not any specific award.

### R7. Parliament answers from 2025 on (post-award check, 11 Dec 2026)
Full table: `docs/1/postaward/answers.md`; 39 answer PDFs in `docs/1/postaward/`. Quotes marked ✓ re-checked against the PDF.

| Date, House, Q | Exact quote | File, page |
|---|---|---|
| 21.03.2025, RS U2445 ✓ | "Out of 259 non-compliant tenders, 132 were found to be non-compliant due to the inclusion of specific brands in the bid documents." (DPIIT scrutiny of 867 tenders in 2024) | `RS_267_U2445.pdf` p.1 |
| 10.03.2026, LS U2883 ✓ | "Funds to the tune of ₹ 64.01 crore have been released and utilized under the scheme, ₹64 crore for the NFSU campuses and ₹0.01 crore for CFSLs." (₹1309.13 crore allocated for 09 NFSU campuses) | `LS_18_7_U2883.pdf` p.2 |
| 28.07.2026, LS U1435 ✓ | "Funds to the tune of ₹119.09 crore have been released and utilized under the scheme for the NFSU campuses and for CFSLs." | `LS_18_8_U1435.pdf` p.2 |
| 11.02.2026, RS U1436 ✓ | Kolkata Safe City items include "8 drones … 9 Cyber Crime Investigation Lab completed, 1070 CCTV Cameras"; no rupee figure for Kolkata | `RS_270_U1436.pdf` p.2 |
| 02.04.2025, RS U3595 | "Under the Nirbhaya fund, projects worth ₹245.29 crore have been approved for enhancing DNA and Cyber Forensic capabilities in State Forensic Labs across 30 States/UTs." | `RS_267_U3595.pdf` p.2 |
| 21.07.2026, LS S38 | "Machinery & equipment have been upgraded in the Central Forensic Sciences Laboratories, including … Digital Forensics"; ₹496.66 crore for "Mobile Forensic Vans" | `LS_18_8_S38.pdf` pp.3-4 |
| 02.12.2025, LS U239 | NIA–NFSU memorandum "for capacity building of NIA officers" (March 2025) | `LS_18_6_U239.pdf` p.5 |
| 20.08.2025, LS U4485 | NFSU Digital Forensic Laboratory among 18 notified examiners of electronic evidence; criteria include "licensed tools and equipment" | `LS_18_5_U4485.pdf` p.2 |

- No answer from 2025 on names Cellebrite, UFED, XRY, MSAB, Oxygen, Magnet or Axiom, mentions a Make in India exemption for forensic tools, or gives Kolkata Safe City rupee figures. Nothing contradicts RS U3117 or LS Q299.
- **NFSU annual reports and accounts laid in Lok Sabha** (papers-laid lists, `docs/1/postaward/search/`): 2021-22 laid 01.08.2023; 2022-23 laid 30.07.2024 ("alongwith Audited Accounts"); 2023-24 laid 10.12.2024; **2024-25 report laid 10.03.2026 with a "Statement … showing reasons for delay", accounts laid 24.03.2026.** My note: the 2024-25 accounts cover the year of the 15 Oct 2024 waiver; their fixed-asset or software schedule may show the purchases. The laid papers are held by the Parliament Library (not obtained).
- Limits: the search covers subject lines (LS) or title and question text (RS) only, not answer text; no questions are indexed after 12–13.08.2026; papers-laid list for 17th LS session XV failed (server error).

### R8. Money trail and vendors (11 Dec 2026)
Full write-up: `docs/money/money.md` (sources in `docs/money/budget/`, `cag/`, `msab/`, `vendors/`). Quotes marked ✓ re-checked here.

| Fact | Exact quote / row as printed | File, page |
|---|---|---|
| **Safe City is paid from the Nirbhaya Fund** ✓ | "30. Scheme for Safety of Women ( Safe City projects) 30.01 Safe City Projects 78.61 … 215.34 … 133.35 … 125.00 … 30.02 Met From Nirbhaya Fund -85.32 … -215.34 … -133.35 … -125.00" (columns: Actual 2024-25, BE 2025-26, RE 2025-26, BE 2026-27) | `budget/2026-27_sbe51.pdf`, Notes on Demands for Grants 2026-27, Demand 51 (MHA), printed p.178 |
| Forensic modernisation sits under "Schemes for Safety of Women" ✓ | "15. Schemes for Safety of Women 15.01 Nirbhaya Fund Transfer …"; "15.08 Modernisation of Forensic Capacitites 148.55 … 500.00 … 350.00 … 500.00"; "Total- Schemes for Safety of Women … 960.12 … 649.00 … 889.05" | same, printed p.177 |
| No "Met From Nirbhaya Fund" deduction appears against the forensic line (my reading of p.177–178; the only such line is Safe City) | — | same |
| Unspent forensic money (CAG) | Modernisation of Forensic Capacities, 2024-25: "700.00 148.55 551.45 78.78" (provision, spent, unspent, % unspent) | `cag/Union_Accounts_2024-25_Report6of2026.pdf` p.105 (agent's quote; not re-checked) |
| Nirbhaya money for forensic equipment (Rajasthan) ✓ | the State "stated that equipment required for DNA test were procured under Police Modernisation Scheme and Nirbhaya Fund Yojana" | `cag/Rajasthan_CrimeAgainstWomen_Report4of2022.pdf` p.50 |
| West Bengal police modernisation (CAG 2015) ✓ | "Costly equipment purchased under Mega City Policing either could not be commissioned as targeted or remained non-functional." | `cag/WB_GSS_Report2of2015.pdf` |
| MSAB: India growth ✓ | "Growth in the Indian market has increased by more than 50% thanks to successful deliveries to the country's law enforcement agencies." | `msab/MSAB_AnnualReport_2024.pdf` p.20 |
| MSAB: major India order ✓ | "…driven in particular by a major order in India, and XRY Pro quickly established itself…" | `msab/MSAB_AnnualReport_2025.pdf` p.37 |
| MSAB: Indian customer quote ✓ (eye) | "Other tools couldn't extract data from feature phones, which XRY does with ease. I remember that quite a few of these were seized from terrorists during an operation. Only XRY was able to help us in that situation. – Law enforcement agency in India" | `msab/MSAB_AnnualReport_2025.pdf` p.24 |
| **Oxygen Forensics domain seized** ✓ (eye) | Page served by oxygenforensics.com on 11.12.2026: "THIS DOMAIN HAS BEEN SEIZED … by the Bureau of Industry and Security pursuant to 18 U.S.C. § 981(a)(1)(A), a(1)(C) and (b), 982(b)(1), and 21 U.S.C. § 853(f), in accordance with a warrant issued by the United States District Court for the Central District of California." | `vendors/oxygenforensics_com_response_2026-12-11.png` |

- **Oxygen case (secondary sources only, not yet checked against the DOJ release):** CNBC, 25.09.2026, "Virginia tech firm's CEO, Russian national charged with hiding firm's Russian ties from U.S. government" (https://www.cnbc.com/2026/09/25/tech-ceo-russian-national-charged-with-hiding-firms-russian-ties.html). Search summaries of this and other reports say a warrant of 19 Sep 2026 led to the seizure of bank accounts and about 57 domains on 20 Sep 2026, and that the CEO and a Russian co-defendant were charged. **Get the DOJ/BIS press release and charging document before using.**
- My note, dates only: FSL Rohini's Oxygen bids GEM/2026/B/8066220 and 8065866 were posted 25.09.2026 (R5), five days after the reported seizure date; the Army's Oxygen bid 7645190 (June 2026) and Kolkata NIT-413's Oxygen line (Oct 2025) predate it; NFSU's 15 Oct 2024 list includes "Oxygen Forensics 32 Lacs".
- Cellebrite customer stories name Maharashtra (district cyber labs), Tripura SFSL and Kerala Police forensic lab (`vendors/`); no prices or tender numbers.

### R9. Vendor OSINT (11 Dec 2026)
Full write-ups: `docs/companies/registry/registry.md` (MCA data as republished by falconebiz, tofler, companydetails, instafinancials; GST data from knowyourgst, an aggregator) and `docs/companies/web/web.md` (company sites, brand partner pages, news, court records). Aggregator data can be stale; confirm on MCA (Task 7) before publishing. ✓ = re-checked here against the saved page.

**Strongest points**
| Fact | Exact quote | File |
|---|---|---|
| ✓ Nextechno Gen (NIA Cellebrite supplier) and Cellebrite's Indian company use the same Noida plot | Nextechno: "Corporate Office Plot No 48, Block - E Sector 63, Noida Uttar Pradesh 201301"; Cellebrite contact page: "India Cellebrite Digital Intelligence Solutions Pvt Ltd E-48, Sector 63, Noida, District – Gautam Budh Nagar, Uttar Pradesh 201301" | `web/pages/nextechnogen_aboutus.txt`; `web/pages/cellebrite_contact.txt` |
| ✓ Nextechno markets Cellebrite products | product list includes "Cellebrite UFED", "Cellebrite Premium", "Cellebrite OSINT" | `web/pages/nextechnogen_home.txt` |
| ✓ MSAB's public partner list for India | "Cyint Technologies – INDIA"; "Pelorus – INDIA" (Themis Forensics, the sole bidder and winner of FSL Rohini's XRY Pro contract, is not listed) | `web/pages/msab_partners.txt` |
| ✓ Magnet's partner list for India | "3rd Eye Techno Solutions Pvt. Ltd."; "eSec Forte Technologies" | `web/pages/magnet_partners.txt` |
| ✓ Maharashtra paid Pelorus for UFED | Order DGP-D36/57/2025, dated "24 जून, 2025": renewal of "८० नग UFED Licenses" and "२ UFED नवीन नग" from "M/s Pelorus Technologies Pvt. Ltd, Mumbai" for "रु. १७,८६,३२,०००/-" (in words "सतरा कोटी शहाऐंशी लाख बत्तीस हजार"), under the Maharashtra Cyber Security Project; further "रू. 66,98,700/-" for warranty/maintenance | `web/pages/mahapolice_order.pdf` |
| ✓ Pelorus size | tofler: "operating revenue range is INR 100 cr - 500 cr for the financial year ending on 31 March, 2025"; same page box "Revenue ₹ 300-400 cr"; "paid-up capital is INR 39.00 lac" | `registry/pages/tofler_pelorus.html` |
| ✓ Pelorus director also on a Delhi cyber firm | falconebiz: Kaushal Manilal Bheda (DIN 10214435) — "PELORUS TECHNOLOGIES PRIVATE LIMITED , CYBER PERISCOPE TECHNOLOGIES PRIVATE LIMITED" | `registry/pages/fe_dir_10214435.html` |
| ✓ Themis Forensics is tiny | tofler: "authorized share capital is INR 1.00 lac and the total paid-up capital is INR 1.00 lac"; "two directors - Dinesh Gaur and Shubh Garg"; last AGM "15 September, 2022" | `registry/pages/tofler_themis.html` |
| ✓ 3rd Eye Techno and Fact Finding Tech share directors | falconebiz lists Bharat Madhavdas Bajaj, Anil Hukumatrai Bajaj, Darshan Arun Wadikar, Niraj Kumar, Manoj Sumarmal Wadhwani on both boards | `registry/pages/falconebiz_3rdeye.html`, `falconebiz_factfinding.html` |

- **Cellebrite's Indian company (registry, 11 Dec 2026; `registry/pages/fe_cellebrite_india.html`, `rw_cellebrite_india.html`).** falconebiz (last updated 28-08-2026): "CELLEBRITE DIGITAL INTELLIGENCE SOLUTIONS PRIVATE LIMITED / U72900DL2019FTC344511"; "incorporated with MCA on 16 th January, 2019"; "classified as subsidiary of company incorporated outside India"; "Auth. Capital ₹1,00,000"; "Paid-up Capital ₹1,00,000"; "Financials Filed 31-03-2025"; registered office "1209, 12th floor, vikrant tower, rajendra place, patel nagar west, new delhi … 110008"; directors "06614793 RAMAVTAR RAMESHWARLAL SHARMA Director 16 th January, 2019" and "11111309 CHARUTA PRAMOD BHATT Director 30 th September, 2025". registrationwala gives a different registered office ("Flat no. 708/26, Pragati tower, Rajendra Palace … 110008") and an older filing date. My notes: (1) "FTC" in the CIN and the classification mean it is the Indian subsidiary of a foreign company; the parent is not named on these pages; (2) neither director is a Nextechno Gen director (Rakesh and Manisha Singh Pilania per registry.md), so the shared Noida address is not, on this evidence, shared ownership or management; (3) the Noida address E-48 Sector 63 is Cellebrite's published India contact office, not its registered office.

- **Has anyone reported the shared address? (checked 11 Dec 2026).** Not found. Web searches for Nextechno with Cellebrite, Noida, Sector 63 and the NIA contract returned no report linking the two addresses. IFF's article ("The Home Minister signed off on it…", saved `web/pages/iff_who_is_cracking.txt`) names Nextechno only as the winner ("GeM now shows the contract awarded to Nextechno Gen Private Limited for ₹4,97,99,515"); the saved Al Jazeera piece (12.11.2026) does not name Nextechno; follow-ups found (Medianama, Maktoob, Madhyamam, The Wire explainer, Middle East Eye, Varthabharati, Hindustan Gazette) were seen only as search results, and none of their snippets mentions the address. The Hindu (10.04.2024, "Digital forensics firm with iPhone cracking technology lists Enforcement Directorate as one of its clients") reported that "Nextechno Gen, a Delhi-based firm, lists the ED as a client" and has "a section on its website dedicated to Cellebrite"; only reposted excerpts were obtained (`web/pages/aroon_hindu_2024_nextechno.html`, `zenith_hindu_2024_nextechno.html`), and these do not mention Noida or the address; the full Hindu article (PressReader, 403) was not read. A Justdial listing gives Nextechno at "E 48, E Block, Sector 9, Sector 63 Road, Noida - 201301" (search result only). My note: absence in search results is not proof that no one has reported it; check The Hindu's full 2024 article and ask IFF.

- **Other Nextechno Gen bids (search-engine snippets of tender-aggregator pages, 11 Dec 2026; every page returned 403 when fetched, so nothing saved or verified):** (a) Kerala Police "KPET/29/2026/PHQ (2026_KP_866402_1)", "Supply installation and commissioning of the Tiered Digital Forensics Architecture Tools and Equipments", Thiruvananthapuram; tender value shown "INR 29.10 Cr"; Nextechno "Accepted-Technical TEC recommended"; no award shown (tenderkart.in, tenderdekho.com). (b) GEM/2025/B/6728960, "DIGITAL FORENSIC PLATFORM SOFTWARE (Q3)", Guntur, Andhra Pradesh; Nextechno L1, "Contract value: INR 22.80 Lakh"; offered product shown as Exterro (AccessData) (tenderkart.in). (c) A Raipur, Chhattisgarh "repair and overhauling of server/storage" result listing Nextechno L1, ₹24.00 lakh, contract date 24 Nov 2026 (tender247.com; the page also shows an inconsistent ₹10 cr figure). (d) A 2023 Kerala-related bid in which Nextechno was "Disqualified" for a "DVR Examiner" offer (sigmatenders.com). Confirm each on GeM / etenders.kerala.gov.in / the Chhattisgarh portal before use.

**Other points (agent reports; not re-checked here)**
- Nextechno Gen: CIN U74999DL2016PTC300948, incorporated 06.06.2016, registered office Patparganj; capital figures conflict between sites.
- Lab Systems (India): CIN U33112MH1989PTC053468; claims "Authorized distributors of EnCase, Magnet" but is not on Magnet's list.
- Cyint Technologies: not a company; Delhi GST-registered partnership (GSTIN 07AAGFC4701J1ZN), Okhla Phase-1; sells UFED, XRY, Magnet and lists "Voice & Data Interception".
- 4N6 Care Technologies: ₹1 lakh paid-up; same two directors as ForensicMind Technologies (Sept 2026).
- Bhavi Commtech: ₹1 lakh paid-up. HGM Technologies (2021), Cyphy Tech (Mar 2023), Reach Spire (Apr 2024): small and recent; HGM, Cyphy and Reach Spire were disqualified on the NIA bid.
- Pyramid Cyber and ESEC Forte: larger, with foreign subsidiaries. No foreign parent or foreign-national director found for any company (nationality not shown by the sources).
- The Wire (3 July 2025) reportedly calls Pelorus MSAB's "national distributor for India" and reports Cellebrite shipments to Pelorus; only short quotes captured (`web/pages/thewire_..._WEBFETCH_NOTES.md`); save the article by hand.
- Name match only, not confirmed same person: a "Dinesh Gaur" appears as a Pyramid Cyber forensic investigator in a 2017 Delhi judgment.
- Systech (Kolkata NIT-33 winner) not found on the register.

**Not obtained:** shareholding, past directors and financial statements (paywalled); zaubacorp and thecompanycheck (Cloudflare); esecforte.com, alibiglobal.com (bot checks); Pelorus website (proxy error); debarment lists.

## Contradictions with figures already held (Tasks 1-4 and 6)

| Your figure | What the documents say | Verdict |
|---|---|---|
| HS 93 exports to Israel US$122.97 million in 2023-24 | No document collected gives any value for this. Amnesty gives shipment counts only; BEL's report lists Israel among export destinations with no value; HAL's report never mentions Israel. | Not tested. Nothing contradicts it. |
| NIA Cellebrite award Rs 4,97,99,515 | GeM reverse auction GEM/2026/R/647936 (from bid GEM/2026/B/7172473, NIA, Ministry of Home Affairs): "NEXTECHNO GEN PRIVATE LIMITED … ₹ 49799515.00 … L1"; product "Make : CELLEBRITE / Model : Cellebrite Unlocking Tool for Unlimited Actions with 1 Year Subscription License" (your screenshots, 8 Dec 2026). | **Matches.** The award to Nextechno Gen (L1) is shown; the contract document itself was not captured. |
| CCPWC releases Rs 132.93 crore | LS U2667, 5 Aug 2025: "Rs. 132.93 crores". | Matches. |
| State forensic labs scheme: Rs 245.29 crore approved | LS starred 201, 10 Dec 2024: "₹245.29 crore". But LS U625, 3 Feb 2026: "Projects worth ₹244.89 crore have been approved for 30 States / Union Territories". | **Two different approved figures in two answers.** The later answer is Rs 0.40 crore lower (my subtraction). RS U1909 (11.12.2024) shows 245.29 as "approved by CFA" against 252.793 "appraised by EC". |
| State forensic labs scheme: Rs 186.96 crore released | RS U1909, 11.12.2024, Annexure p. 3 (checked by eye): "252.793 245.29 186.96" (appraised / approved by CFA / released-utilised); repeated in RS U2713, 18.12.2024. But LS starred 201, **10.12.2024, one day before U1909**, says "₹185.28 crore have been released so far". Later Lok Sabha answers give 185.59 (02.08.2024) and **184.80 (07.08.2026)**. | **Confirmed** (RS U1909 and U2713). But answers within days of each other give different figures (185.28 vs 186.96), and the 2026 figure is lower than the 2024 one. No answer explains either difference. |

Other points that differ from what you expected:
- "Israel: 7" in a March 2018 Bhamre answer: not found. The Bhamre answer that gives an Israel count is RS U191 of 5 Feb 2018, and it says 9 contracts worth Rs 6,498.69 crore.
- The $8.6 billion: Forbes India did not report that India "agreed arms deals"; it published a graphic sourced to "Media reports".
- NFSU files 66 and 67 do not name the Women Safety Division or any ministry; only the GeM bid does.
- The Hyderabad tender names no funding source; "Nirbhaya" does not appear in it.
- The Amnesty report says nothing about licensing minutes or removed company names.
- BEL's annual report: a BEL–IAI joint venture (BEL 40%, IAI 60%) incorporated 25 Sep 2024 for MRSAM product support; BEL put in ₹164 lakh; the report says the Israel conflict has "no material financial impact" on its Israeli contracts but lists none.
- HAL's annual report never names Israel, Elbit or IAI; HALBIT appears only as a 50% joint venture with an unnamed partner.

## Leads you can source yourself (not in either IFF article)

**Status (8 Dec 2026, from you):** L15 (Cellebrite 20-F) done and dropped. Left with you: L2 RTI, L4, L5, L8-L11 (L10 worth filing), L13, L14.

These are leads, not findings: nothing below has been obtained or verified. "Not in IFF" means a text search of both full articles (`docs/iff/articles/`) found no mention. IFF-1 says it has filed an RTI for the Home Minister's note, and IFF-2 describes a GeM tracker (21 Sep to 6 Nov 2026), so do not duplicate those.

| # | What to get | Where / how | What it would show | Not in IFF |
|---|---|---|---|---|
| L1 | State-portal tenders citing CCPWC / "Cyber Forensic-cum-Training Laboratory" | State e-procurement portals (Indian connection only) | Nirbhaya money (CCPWC) tied to extraction tools | **Partly done by you:** Sikkim Police tender 01/CB-CID/19 (24 Dec 2019, "under the CCPWC scheme"; Knox bypass, passcode brute-forcing); West Bengal CID cyber lab tender 2019 under CCPWC (cancelled); Assam CID lab opened 28 Jun 2021 under CCPWC, Rs 3,92,99,900. Mirror test: see "Mirror search" below. Open: State-portal searches from India. |
| L2 | Hyderabad Safe City funding | RTI to Telangana Police or MHA Women Safety Division; Telangana e-procurement award notice for our tender | RS U1909 p.3 lists "Safe City (8 cities)" ₹2,840.05 cr under Nirbhaya. If Hyderabad's UFED, XRY and Oxygen tender was paid from Safe City, that is Nirbhaya money | Hyderabad and Safe City: 0 |
| L3 | Award for Kolkata NIT-413 | wbtenders.gov.in "Tender Status / AOC" (Indian connection) | Winning vendor, price | **Tender confirmed by you** (other chat). Open: the award only. |
| L4 | GeM "View Document" approval PDFs | On bids 7172473 (NIA), 5558001, 7339828 and 8053471 (Indian connection). Link pattern `bidplus.gem.gov.in/bidding/bid/downloadMseMiiDoc/<id>/<n>.pdf` | The approval file actually uploaded. IFF-1: "We have not seen the note itself" | "View Document": 0 |
| L5 | Buyer ATC and Annexure on unbranded bids | GEM/2025/B/6087335 and GEM/2024/B/5555881 (Indian connection) | Which brand the specification describes even where no brand is named, as in Bhopal | ATC is mentioned only for the bids IFF used |
| L6 | Central buyers | eprocure.gov.in (CPPP) AOC; GeM | Central agencies buying extraction tools | **Partly done by you:** CBI bids GEM/2026/B/8029075 (3 licences) and GEM/2026/B/8022556 (2 "pinpoint" tools with cloud extraction), from the mirror. Open: NCB, ED, BSF. |
| L7 | Specs and awards behind the mirror-listed bids | GeM bid PDFs and contracts (Indian connection) | Brand, price, winner per buyer | **Partly done by you:** 20 bids "Mobile Device Forensic Extraction Software", Jul-Nov 2026, 105 licences, 11 buyers (Tamil Nadu, Gujarat, Bihar, Kerala, CBI, Maharashtra, Chhattisgarh, NFSU, Odisha, Assam, Daman and Diu); named Cellebrite bids by Navy (GEM/2026/B/7657702, 7953310), Army (7890943), Chhattisgarh SFSL (8208078). Open: specs and awards. |
| L8 | RTI to MHA Women Safety Division, file 23011/14/2024-WS-III | Ask for NFSU's letter NFSU_DC/4209/Prov./2024-25 (09.09.2024), the note sheets behind the 15.10.2024 approval, and items bought under it with vendor and amount | Whether the 2024 list (Cellebrite Premium ₹91 lakh etc.) was bought, and from whom | IFF doesn't identify the 2024 approval |
| L9 | RTI to NIA | The original Proprietary Article Certificate and specification with their handwritten date (ours appears to read "18/7/24"), and why the bid's approval date (13.08.2025) is earlier than NIA's own request (20.08.2025) | Settles the date question | Our reading only |
| L10 | RTI to MHA / CFSL on Dr P.V. Jiju | Whether a CFSL officer sits as "External Member" on other State FSL committees | Whether one central officer shapes several specifications | CFSL: 0 |
| L11 | Utilisation certificates for the Nirbhaya forensic-lab scheme | RTI to MHA (State-wise items bought under the ₹245.29 cr / ₹186.96 cr scheme) and to State FSLs | Whether "strengthening of State FSLs" money bought UFED, XRY or Oxygen. It would also explain the 185.28 / 186.96 / 184.80 differences | Nirbhaya: 0 |
| L12 | CAG audits of the Nirbhaya Fund itself | cag.gov.in | Audited Nirbhaya spending lines | **Partly done by you:** State police modernisation audits (Kerala 2019, Karnataka 2018, UP 2017) name no extraction tool. Open: Nirbhaya Fund audits only. |
| L13 | Company filings for the seven sellers | MCA (Task 7, once you log in) | Directors, shareholders, revenue against GeM awards, related parties, and whether any is linked to a vendor | MCA: 0 |
| L14 | Import records for Cellebrite / MSAB hardware | Paid shipment databases (Volza, Seair, Zauba-type) or Customs RTI | Importer of record, landed value and dates against GeM awards | customs: 0 |
| L16 | Court orders beyond the first 400 UFED results | Indian Kanoon, date-limited searches | More cases of tool use | **Done** (R3): 16 more orders |
| L17 | Post-Feb 2021 answers with State-wise CCPWC / SFSL tables | sansad.in | State-wise splits | **Done** (R2); also found RS U3117 (R1) |

Articles A and B: the user already has the obvious routes (DGFT archive comparison, UN Comtrade mirror data, DDP authorisations and RTIs, SIPRI), so they are not listed as new leads.
