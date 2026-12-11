# Corporate-registry OSINT: Indian vendors of phone-extraction / digital-forensic tools

Compiled 11 Dec 2026 (UTC) from public company-data aggregators that republish Ministry of Corporate Affairs (MCA) master data, plus one GST-data aggregator. No logins were used.

**Sources used**
- falconebiz.com (FE): company and director pages. Each page shows "LAST UPDATED : dd-mm-yyyy".
- tofler.in (TF): company pages. Each page shows "Updated: dd Mon yyyy". The "Company Network" (companies linked through directors), charges and revenue-band sections come from Tofler.
- companydetails.in (CD): used for name searches and CIN discovery. Its data is visibly stale: AGM and balance-sheet dates show "0", and some capital figures are old.
- instafinancials.com (IF): two pages.
- knowyourgst.com (KYG): GST-registration aggregator, used for GSTIN, legal form and business address. KYG says "one should always refer to government sources before taking any action". It is **not** a government source.

**Blocked:** zaubacorp.com and thecompanycheck.com returned HTTP 403 with a Cloudflare "Just a moment..." challenge on the first request. I stopped using both and saved the challenge pages as `pages/zaubacorp_home_403.html` and `pages/thecompanycheck_home_403.html`.

**Files**
- Every page relied on is saved under `docs/companies/registry/pages/`.
- `fetch_log.txt` records each request: HTTP status, bytes, file name, UTC time and URL.
- Quotes below are the page text as rendered after stripping HTML. Spacing such as "17 th April" is the site's own.
- "my note" marks an inference. Everything else is what a page says.

**Caveat:** Aggregator data can be stale, and FE and TF disagree in places, which is noted per company. FE pages updated more recently show newer AGM dates than TF. Where they conflict, both are given; neither should be treated as final without an MCA V3 master-data check.

**Data deliberately not recorded:** personal e-mail addresses (FE and CD show some Gmail addresses), phone numbers, and directors' home addresses. Registered-office addresses are recorded as the companies' business addresses. Where an address looks like a residential flat, this is flagged (my note).

---

## 1. Pelorus Technologies Private Limited (Kolkata Police NIT-150 winner)

Entity match: there is one exact-name company, CIN U72900MH2009PTC191786, registered in Mumbai. A sister company is Pelorus Forensic Services Pvt Ltd (see 1a). The CD search for "pelorus" also lists Pelorus Consulting, Pelorus Marine Services and Pelorus Shipping (`pages/cd_search2_pelorus.html`). By name these look unrelated to forensics; they were not examined.

| Fact | Exact quote | Source | Saved file | Date shown |
|---|---|---|---|---|
| CIN | "The Corporate Identification Number (CIN) of Pelorus Technologies Private Limited is U72900MH2009PTC191786." | https://www.tofler.in/pelorus-technologies-private-limited/company/U72900MH2009PTC191786 | pages/tofler_pelorus.html | Updated: 10 Dec 2026 |
| Incorporation | "Date of Incorporation 17 th April, 2009" | https://www.falconebiz.com/company/PELORUS-TECHNOLOGIES-PRIVATE-LIMITED-U72900MH2009PTC191786 | pages/falconebiz_pelorus.html | LAST UPDATED : 28-10-2026 |
| Status / RoC | "Company Status Active" ; "RoC RoC-Mumbai I" | FE (as above) | pages/falconebiz_pelorus.html | 28-10-2026 |
| Registered office | "It's registered address is at 7-C SENIOR ESTATE, NEAR SONA UDYOG PARSI PANCHAYAT ROAD, ANDHERI EAST, MUMBAI, Maharashtra - 400069." | TF | pages/tofler_pelorus.html | 10 Dec 2026 |
| Capital | "Authorized Capital ₹10,71,00,000" ; "Paid-up capital ₹39,00,000" | FE | pages/falconebiz_pelorus.html | 28-10-2026 |
| Directors | "06656827 MANOJ RAMASHANKAR DWIVEDI Director 13 th August, 2013" ; "03543652 RAHUL AYYAPPAN Director 3 rd June, 2011" ; "01687815 CHARMAINE RAMESH Whole-time director 1 st October, 2025" ; "10214435 KAUSHAL MANILAL BHEDA Additional Director 16 th February, 2026" ; "11569637 VIKAS SINGH Additional Director 26 th February, 2026" | FE | pages/falconebiz_pelorus.html | 28-10-2026 |
| Director tenure (TF) | TF lists "Charmaine Ramesh . Shareholder 01687815 18 years", "Rahul Ayyappan Shareholder 03543652 15 years" | TF | pages/tofler_pelorus.html | 10 Dec 2026 |
| Last AGM / balance sheet | "Date of Last Annual General Meeting 30 th September, 2025" ; "Date of Latest Balance Sheet 31 st March, 2025" | FE | pages/falconebiz_pelorus.html | 28-10-2026 |
| Revenue band | "Pelorus Technologies's operating revenue range is INR 100 cr - 500 cr for the financial year ending on 31 March, 2025." ; key-metrics box: "Revenue ₹ 300-400 cr" | TF | pages/tofler_pelorus.html | 10 Dec 2026 |
| Charges | "HDFC Bank Limited No. of Loans: 7 Total Amount : 183.7 cr". The most recent charges listed are "52.8 cr 27 Aug, 2026" and "120.0 cr 30 May, 2025". FE: "Charges 6 active" | TF / FE | tofler_pelorus.html / falconebiz_pelorus.html | 10 Dec 2026 / 28-10-2026 |
| GST (FE) | "GST Number 22AAFCP******** … State Chhattisgarh … Registration Date 27 th December, 2021" | FE | pages/falconebiz_pelorus.html | 28-10-2026 |
| GST (KYG, Delhi) | "07AAFCP0380G2ZK … PELORUS TECHNOLOGIES PRIVATE LIMITED … FLAT NO 16/1 FIRST FLOOR DOCTOR LANE New Delhi Delhi … 110001 … Private Limited Company … registered under GST on 04/02/2020" | https://www.knowyourgst.com/gst-number-search/pelorus-technologies-private-limited-07AAFCP0380G2ZK/ | pages/knowyourgst_pelorus-technologies-private-limited-07AAFCP0380G2ZK.html | none shown |
| Other GSTINs (KYG name search) | "PELORUS TECHNOLOGIES PVT LTD Maharashtra , 27AAFCP0380G1ZJ" ; "PELORUS TECHNOLOGIES PVT LTD Chhattisgarh , 22AAFCP0380G1ZT" | KYG POST search "pelorus technologies" | pages/knowyourgst_name_pelorus.html | none shown |
| Companies linked via directors (TF) | U.S.INTERACTIVE (INDIA) PVT LTD (Strike Off), DACS CONSULTANCY (Strike Off), PATHWAY SECURITIES (Strike Off), STELLAGUS MEDIA (Strike Off), PELORUS FORENSIC SERVICES (Active), INFOVAULT SOLUTIONS (Active), DATASEQURE TECHNOLOGIES (Active), FINACUS SOLUTIONS (Active, "2.2 Cr"), ALGOVISION DATA SCIENCES (Active), ACE SMART SOLUTIONS (Active), ROMULAN AI ("Not available for efiling") | TF | pages/tofler_pelorus.html | 10 Dec 2026 |

My note: the KYG name search showed no West Bengal GSTIN for Pelorus. The Kolkata tender bid may have been made under another state's registration, or the KYG index may be incomplete.

**Directors' current directorships (FE director pages; past directorships are behind a paywall):**
- Manoj Ramashankar Dwivedi (DIN 06656827; FE "DIN … allocated on" 12 Aug 2013): "ALGOVISION DATA SCIENCES PRIVATE LIMITED ; U74999MH2018PTC312206 ; Director ; 25 th July, 2018", Pelorus Technologies, "ACE SMART SOLUTIONS PRIVATE LIMITED ; U70200MH2024PTC435290 ; Director ; 9 th May, 2025", "ANANT DWIVEDI FOUNDATION ; U88900MH2025NPL454604 ; Director ; 18 th August, 2025", "INTELLISECURE TECHNOLOGIES PRIVATE LIMITED ; U62020MH2026PTC476700 ; Director ; 14 th October, 2026", "ANANTRAM BUILDMART LLP ; ADC-9046 ; Designated Partner ; 5 th October, 2026". Source: pages/fe_dir_06656827.html (LAST UPDATED : 03-12-2026).
- Rahul Ayyappan (03543652): "USINTERACTIVE (INDIA) PRIVATE LIMITED ; U30007MH1999PTC118517 ; Director ; 1 st September, 2017", "FINACUS SOLUTIONS PRIVATE LIMITED ; U72900MH2007PTC175520 ; Director ; 3 rd June, 2011", Pelorus Technologies. Source: pages/fe_dir_03543652.html (28-10-2026).
- Charmaine Ramesh (01687815): USInteractive (India), Finacus Solutions, Pelorus Technologies, "INFOVAULT SOLUTIONS PRIVATE LIMITED ; U67190MH2021PTC354458", "PELORUS FORENSIC SERVICES PRIVATE LIMITED ; U74999MH2021PTC368394 ; Director ; 29 th September, 2021", "INFOVAULT SYSTEMS PRIVATE LIMITED ; U62011MH2023PTC409262", "DATASEQURE TECHNOLOGIES PRIVATE LIMITED ; U63111MH2024PTC420146 ; Director ; 27 th February, 2024". Source: pages/fe_dir_01687815.html (28-10-2026).
- Kaushal Manilal Bheda (10214435): Anant Dwivedi Foundation, Pelorus Technologies, and "CYBER PERISCOPE TECHNOLOGIES PRIVATE LIMITED ; U62099DL2023PTC410943 ; Additional Director ; 5 th June, 2026". Source: pages/fe_dir_10214435.html (28-10-2026). TF describes Cyber Periscope as "incorporated on 13 March, 2023" with registered address "D-8 3RD FLOOR, SAHYADRI APPARTMENTI.P. EXTENSION, PATPARGANJ New Delhi , Delhi - 110092". TF still lists only "Vaibhav Dange Dange and Shivam Misra" as directors, so it is stale on this point (pages/tofler_cyberperiscope.html, Updated: 06 Oct 2026).
- Vikas Singh (11569637; DIN allocated 25 Feb 2026): Pelorus Technologies only. Source: pages/fe_dir_11569637.html.

### 1a. Pelorus Forensic Services Private Limited (related company, not a named bidder)

| Fact | Exact quote | Source | Saved file | Date shown |
|---|---|---|---|---|
| CIN / incorporation | "PELORUS FORENSIC SERVICES PRIVATE LIMITED HAVING CIN U74999MH2021PTC368394" ; "Date of Incorporation 29 th September, 2021" | https://www.falconebiz.com/company/PELORUS-FORENSIC-SERVICES-PRIVATE-LIMITED-U74999MH2021PTC368394 | pages/falconebiz_pelorusforensic.html | 15-10-2026 |
| Capital / status | "Authorized Capital ₹1,00,000" ; "Paid-up capital ₹1,00,000" ; "Company Status Active" | FE | same | 15-10-2026 |
| Registered office | "registered office address is e 218, floral deck plaza premises co op society, off central midc rd, andheri(e), mumbai, mumbai city, maharashtra, india, 400069" | FE | same | 15-10-2026 |
| Directors | "01687815 ; CHARMAINE RAMESH ; Director ; 29 th September, 2021 ; 07546092 ; RAHUL RAMASHANKAR DWIVEDI ; Director ; 29 th September, 2021" | FE | same | 15-10-2026 |
| AGM / BS | "30 th September, 2025" / "31 st March, 2025" | FE | same | 15-10-2026 |

Rahul Ramashankar Dwivedi (07546092) is currently a director of Finacus Solutions, Infovault Solutions, Pelorus Forensic Services and Infovault Systems (pages/fe_dir_07546092.html, 15-10-2026). My note: he shares the patronymic "Ramashankar" with Pelorus director Manoj Ramashankar Dwivedi. That suggests a family link, but the registry does not state one.

---

## 2. Nextechno Gen Private Limited (NIA Cellebrite Premium GeM bid winner, ₹4,97,99,515)

Entity match: the only CD search hit for "nextechno" (`pages/cd_search_nextechno.html`). The KYG GST record carries the same name and PAN prefix as FE.

| Fact | Exact quote | Source | Saved file | Date shown |
|---|---|---|---|---|
| CIN | "CIN U74999DL2016PTC300948" | https://www.falconebiz.com/company/NEXTECHNO-GEN-PRIVATE-LIMITED-U74999DL2016PTC300948 | pages/falconebiz_nextechno.html | LAST UPDATED : 15-11-2026 |
| Incorporation / RoC | "Date of Incorporation 6 th June, 2016" ; "RoC RoC-Delhi I" | FE | same | 15-11-2026 |
| Status | "Company Status Active" | FE | same | 15-11-2026 |
| Registered office | "registered office address is plot no. 73, patparganj, industrial area, laxmi nagar, opp. hasanpur depot, new delhi, east delhi, delhi, india, 110092" | FE | same | 15-11-2026 |
| Earlier address (CD, stale) | "JS INDIA MART PRIVATEATE LIMITEDGALI AHIRAN, PAHARI DHIRAJ,4193, 2ND FLOOR,110006 DELHI-EAST DELHI" | https://www.companydetails.in/company/nextechno-gen-private-limited | pages/companydetails_nextechno-gen-private-limited.html | CD shows AGM "0" (stale) |
| Capital (FE) | "Authorized Capital ₹50,00,000" ; "Paid-up capital ₹20,00,000" | FE | pages/falconebiz_nextechno.html | 15-11-2026 |
| Capital (TF, conflicting) | "It's authorized share capital is INR 10.00 lac and the total paid-up capital is INR 10.00 lac." | https://www.tofler.in/nextechno-gen-private-limited/company/U74999DL2016PTC300948 | pages/tofler_nextechno.html | Updated: 24 Oct 2026 |
| Capital (CD, conflicting) | "Authorized share capital … is Rs. 1000000 and its paid up capital is Rs. 100000." | CD | pages/companydetails_nextechno-gen-private-limited.html | stale |
| Directors | "06453108 ; RAKESH SINGH PILANIA ; Director ; 6 th June, 2016 ; 02115987 ; MANISHA SINGH PILANIA ; Director ; 6 th June, 2016" | FE | pages/falconebiz_nextechno.html | 15-11-2026 |
| AGM / BS | "Date of Last Annual General Meeting 30 th September, 2026" ; "Date of Latest Balance Sheet 31 st March, 2026" (TF says "held on 30 September, 2022": stale) | FE / TF | as above | 15-11-2026 / 24 Oct 2026 |
| Charges | FE: "Charges 1 active". TF: "As per information available, the company has no registered charges." | FE / TF | as above | — |
| Revenue band | TF: "Revenue Not Available" | TF | pages/tofler_nextechno.html | 24 Oct 2026 |
| GST | "07AAFCN2558Q1ZU … NEXTECHNO GEN PRIVATE LIMITED … 73 PATPARGANJ INDUSTRIAL AREA LAXMI NAGAR Delhi … 110092 … Private Limited Company … Office / Sale Office … 01/07/2017" | https://www.knowyourgst.com/gst-number-search/nextechno-gen-private-limited-07AAFCN2558Q1ZU/ | pages/knowyourgst_nextechno-gen-private-limited-07AAFCN2558Q1ZU.html | none |

Directors' other current directorships (FE):
- Rakesh Singh Pilania (06453108): "BODHAIR LIFESTYLE LLP ; AAL-1263 ; Designated Partner ; 14 th November, 2017" and "GIROW TRADING- LLP ; AAE-2570 ; Designated Partner ; 25 th June, 2015" (pages/fe_dir_06453108.html, 15-11-2026). TF also lists "HILLTOP DEBT MANAGEMENT PRIVATE LIMITED ; Strike Off".
- Manisha Singh Pilania (02115987): Nextechno Gen only (pages/fe_dir_02115987.html).

My notes:
- The capital figures conflict across sources (FE ₹50 L / ₹20 L; TF ₹10 L / ₹10 L; CD ₹10 L / ₹1 L). That pattern is consistent with recent capital increases, but this needs an MCA SH-7 / PAS-3 check.
- This company won a ₹4.98 crore contract. Its NIC activity is "Other business activities n.e.c.", and it has no revenue band on TF.

---

## 3. Lab Systems (India) Pvt Ltd (L2 on NIA bid; bidder in Kolkata NIT-150)

Entity match:
- The CD search for "lab systems" returned only "lab-systems-india-pvt-ltd" and "lab-systems-and-biotech-india-pvt-ltd" (`pages/cd_search_lab_systems.html`).
- I pick U33112MH1989PTC053468 because it is the exact name. Its sister companies are data-recovery-named (Grab Data Technologies, Fetch Data India), which fits forensic work (my note).
- The KYG name search also shows a proprietorship-style "LAB SYSTEMS INDIA Telangana , 36ABAPA0449E1ZD" (PAN 4th letter P = individual; my note). It was not profiled.

| Fact | Exact quote | Source | Saved file | Date shown |
|---|---|---|---|---|
| CIN | "The Corporate Identification Number (CIN) of Lab Systems (India)Pvt Ltd is U33112MH1989PTC053468." | https://www.tofler.in/lab-systems-india-pvt-ltd/company/U33112MH1989PTC053468 | pages/tofler_labsystems.html | Updated: 22 Sep 2026 |
| Incorporation / RoC | "Date of Incorporation 14 th September, 1989" ; "RoC-Mumbai I" | https://www.falconebiz.com/company/LAB-SYSTEMS-INDIA-PVT-LTD-U33112MH1989PTC053468 | pages/falconebiz_labsystems.html | LAST UPDATED : 26-01-2026 |
| Status | "Company Status Active" | FE | same | 26-01-2026 |
| Registered office | "registered office address is b/27 dharma nagarshiv shrusti kurla east, mumbai, maharashtra, india, 400029" | FE | same | 26-01-2026 |
| Capital | "Authorized Capital ₹5,00,000" ; "Paid-up capital ₹5,00,000" | FE | same | 26-01-2026 |
| Activity | "Manufacture of instruments and appliances used in medical, surgical, dental or veterinary practice…" | FE | same | 26-01-2026 |
| Directors | "00591188 ; VENKATESAN SUBRAMANIAN ; Director ; 14 th September, 1989 ; 06482092 ; YOGENDRA RADHEYSHYAM YADAV ; Director ; 27 th March, 2017" | FE | same | 26-01-2026 |
| AGM / BS | "30 th September, 2025" / "31 st March, 2025" | FE | same | 26-01-2026 |
| Revenue band | "Lab Systems (India)'s operating revenue range is INR 1 cr - 100 cr for the financial year ending on 31 March, 2025." ; "Revenue ₹ 1-10 cr" | TF | pages/tofler_labsystems.html | 22 Sep 2026 |
| Charges | "Lakshmi Vilas Bank Limited No. of Loans: 6 Total Amount : 1.0 cr" ; "DBS BANK INDIA LIMITED No. of Loans: 2 Total Amount : 0.2 cr" (latest "0.1 cr 20 Feb, 2024") ; FE "Charges 8 active" | TF / FE | as above | — |
| GST | "27AAACL1178P1Z3 … LAB SYSTEMS INDIA PRIVATE LIMITED … DHARMA NAGAR B 27 SHIV SHRUSTI KURLA Maharashtra … 400024 … Private Limited Company … Others, Wholesale Business … 01/07/2017" | https://www.knowyourgst.com/gst-number-search/lab-systems-india-private-limited-27AAACL1178P1Z3/ | pages/knowyourgst_lab-systems-india-private-limited-27AAACL1178P1Z3.html | none |

Directors' other current directorships (FE):
- Venkatesan Subramanian (00591188): "GRAB DATA TECHNOLOGIES PRIVATE LIMITED ; U72900KA2013PTC068686 ; Director ; 22 nd April, 2013" and "FETCH DATA INDIA PRIVATE LIMITED ; U72900MH2021PTC363300 ; Director ; 5 th July, 2021" (pages/fe_dir_00591188.html, 04-03-2026).
- Yogendra Radheyshyam Yadav (06482092): Grab Data, Fetch Data, and "AITECHNOVERSE INFOTECH PRIVATE LIMITED ; U80200MR2026PTC477520 ; Director ; 16 th June, 2026" (pages/fe_dir_06482092.html, 29-11-2026).
- Fetch Data India (TF): "incorporated on 05 July, 2021", "registered address is at UNIT-16, BUILD-02, SEC-3, MBP, MAHAPE…", 5 directors (adds Girish Ramesh Firke 09227050, Sachin Janardan Bhuvad 09227051, Vikrant Mineshbhai Amin 09227052) (pages/tofler_fetchdata.html, 08 Dec 2026).
- Grab Data Technologies (TF): Bangalore, "incorporated on 22 April, 2013" (pages/tofler_grabdata.html, 26 Sep 2026).

---

## 4. Themis Forensics Private Limited (sole bidder / winner, FSL Rohini MSAB XRY Pro, ₹4,58,72,000)

Entity match:
- CD had no record (`pages/cd_search_themis_forensics.html`, `pages/cd_search_themis.html`).
- A web search restricted to aggregator domains gave CIN U72100DL2018PTC340428 (from a zaubacorp snippet that I could not open). FE and TF then confirmed the exact name at that CIN.

| Fact | Exact quote | Source | Saved file | Date shown |
|---|---|---|---|---|
| CIN | "THEMIS FORENSICS PRIVATE LIMITED HAVING CIN U72100DL2018PTC340428" | https://www.falconebiz.com/company/THEMIS-FORENSICS-PRIVATE-LIMITED-U72100DL2018PTC340428 | pages/falconebiz_themis.html | LAST UPDATED : 14-10-2026 |
| Incorporation / RoC | "Date of Incorporation 11 th October, 2018" ; "RoC RoC-Delhi II" | FE | same | 14-10-2026 |
| Status | "Company Status Active" | FE | same | 14-10-2026 |
| Registered office | "registered office address is 4th floor g-4, pushkar enclave paschim vihar, paschim vihar, new delhi, west delhi, delhi, india, 110063" | FE | same | 14-10-2026 |
| Capital | "Authorized Capital ₹1,00,000" ; "Paid-up capital ₹1,00,000" | FE | same | 14-10-2026 |
| Activity | "Hardware consultancy." | FE | same | 14-10-2026 |
| Directors | "06458549 ; DINESH GAUR ; Director ; 30 th September, 2023 ; 09307888 ; SHUBH GARG ; Director ; 30 th September, 2023 ; PAST DIRECTORS ; UNLOCK WITH GOLD" | FE | same | 14-10-2026 |
| AGM / BS | FE: "Date of Last Annual General Meeting 24 th September, 2026" ; "Date of Latest Balance Sheet 31 st March, 2026". TF: "was held on 15 September, 2022" (stale) | FE / TF | falconebiz_themis.html / tofler_themis.html | 14-10-2026 / 06 Oct 2026 |
| Charges | "As per information available, the company has no registered charges." ; FE "Charges 0 active" | TF / FE | pages/tofler_themis.html | 06 Oct 2026 |
| Revenue band | "Revenue Not Available" | TF | same | 06 Oct 2026 |
| Companies linked via directors (TF) | "BIT AND BYTE TECHNOLOGIES PRIVATE LIMITED ; Strike Off" ; "ALLIANZ CYBER SECURITY INDIA PRIVATE LIMITED ; Active" ; "VRINDA FERROUS PRIVATE LIMITED ; Active ; 36.9 L" ; "PARAMOUNT METALCRAAFTS PRIVATE LIMITED ; Active" ; "SHREE GOPALA SANWARIA CHEMICALS PRIVATE LIMITED ; Not available for efiling" | https://www.tofler.in/themis-forensics-private-limited/company/U72100DL2018PTC340428 | pages/tofler_themis.html | 06 Oct 2026 |

Directors' other current directorships (FE):
- Dinesh Gaur (06458549; "DIN of DINESH GAUR was allocated on 20-12-2012"): "ALLIANZ CYBER SECURITY INDIA PRIVATE LIMITED ; U74999DL2018PTC331155 ; Director ; 7 th May, 2018" and Themis Forensics. The page also says "DINESH GAUR is not the director of any ACTIVE non-compliant company." (pages/fe_dir_06458549.html, 14-10-2026).
- Shubh Garg (09307888): "VRINDA FERROUS PRIVATE LIMITED ; U27100DL2011PTC228381 ; Director ; 6 th September, 2021", "SHREE GOPALA SANWARIA CHEMICALS PRIVATE LIMITED ; U24203DL2023PTC412422 ; Managing Director ; 14 th April, 2023", "PARAMOUNT METALCRAAFTS PRIVATE LIMITED ; U36109UP2020PTC134905 ; Director ; 14 th October, 2023", Themis Forensics (pages/fe_dir_09307888.html, 02-12-2026).

Allianz Cyber Security India Pvt Ltd (sister company through Dinesh Gaur):
- Incorporated "19 th March, 2018"
- Capital "₹10,00,000" authorised / "₹1,00,000" paid-up
- Registered office "no-2 first floor west patel nagar main patel nagar road, patel nagar, new delhi, delhi, india, 110008"
- "Date of Last Annual General Meeting 30 th September, 2022" ; "Date of Latest Balance Sheet 31 st March, 2022"
- Directors Dinesh Gaur (since 7 May 2018) and "10645936 ; HARSH MATHUR ; Director ; 27 th May, 2024"

Source: pages/falconebiz_allianzcyber.html (14-10-2026). My note: Allianz Cyber Security India shows no AGM or balance sheet after FY2022 on FE (updated Oct 2026), so it may be a non-filer. This needs an MCA check. The name is not known to be connected to the German Allianz group; nothing on the page suggests it is.

My notes:
- Paid-up capital is ₹1 lakh, against a ₹4.59 crore contract.
- The company was incorporated in 2018, but both current directors were appointed on 30 Sep 2023. The earlier directors are behind FE's paywall, which points to a change of control about 2.5 years before the 2026 award.
- The NIC code is hardware consultancy.

---

## 5. Cyint Technologies (Kolkata Police cyber bidder)

Entity match:
- There is no MCA company or LLP named "Cyint Technologies". CD searches for "cyint", "cyint technologies" and "cy int" returned only Cyintegriti Solutions, Cyintelli, CY Inter-Trade and CY International (`pages/cd_search_cyint.html`, `pages/cd_search2_*.html`).
- The only match is a GST registration for a **partnership firm**, which is not on the MCA register.

| Fact | Exact quote | Source | Saved file | Date shown |
|---|---|---|---|---|
| GSTIN / legal form | "GST number of Cyint Technologies is 07AAGFC4701J1ZN. Cyint Technologies is registered as a Partnership. This business was registered under GST on 01/07/2017. This is GST number of Delhi state." | https://www.knowyourgst.com/gst-number-search/cyint-technologies-07AAGFC4701J1ZN/ | pages/knowyourgst_cyint.html | none |
| Business address | "Address B-108 First Floor DDA SHEDS OKHLA INDUSTRIAL AREA PHASE-1 Delhi Pincode 110020" | same | same | none |
| Nature | "Retail Business, Service Provision, Office / Sale Office, Export" | same | same | none |
| Other GSTINs under PAN | A search for PAN "AAGFC4701J" returned only "CYINT TECHNOLOGIES Delhi , 07AAGFC4701J1ZN" | KYG POST | pages/knowyourgst_pan_cyint.html | none |

My notes:
- In PAN AAGFC4701J, the 4th letter "F" means firm.
- No West Bengal GSTIN was found, even though the firm bids in Kolkata.
- Partners are not shown on any source I used, and were not sought.

---

## 6. 4N6 Care Technologies Private Limited

| Fact | Exact quote | Source | Saved file | Date shown |
|---|---|---|---|---|
| CIN | "4N6 CARE TECHNOLOGIES PRIVATE LIMITED HAVING CIN U72900DL2019PTC355644" | https://www.falconebiz.com/company/4N6-CARE-TECHNOLOGIES-PRIVATE-LIMITED-U72900DL2019PTC355644 | pages/falconebiz_4n6care.html | LAST UPDATED : 26-11-2026 |
| Incorporation / RoC | "Date of Incorporation 27 th September, 2019" ; "RoC-Delhi I" | FE | same | 26-11-2026 |
| Status | "Company Status Active" | FE | same | 26-11-2026 |
| Registered office | "registered office address is mayur vihar phase 1, 26a patpadganj, ananad lok gate no 2 opposit, east delhi, east delhi, delhi, india, 110091" (my note: may be a residential locality) | FE | same | 26-11-2026 |
| Capital | "Authorized Capital ₹5,00,000" ; "Paid-up capital ₹1,00,000" | FE | same | 26-11-2026 |
| Directors | "08574832 ; CHANDRA BHUSHAN KUMAR ; Director ; 27 th September, 2019 ; 10044744 ; ABHINAV SAURABH ; Director ; 21 st February, 2023 ; 11772633 ; VEENA KUMARI ; Additional Director ; 17 th June, 2026" | FE | same | 26-11-2026 |
| AGM / BS | "30 th September, 2025" / "31 st March, 2025" (TF: "held on 30 September, 2022", stale) | FE | same | 26-11-2026 |
| Charges | "HDFC Bank Limited ; No. of Loans: 1 ; Total Amount : 0.1 cr ; … 10 Dec, 2022" | https://www.tofler.in/4n6-care-technologies-private-limited/company/U72900DL2019PTC355644 | pages/tofler_4n6care.html | 12 Oct 2026 |
| Website / brand | "Email ID info@forensiccare.com" ; "Website www.forensiccare.com/" ; "Website Title forensic care" | https://www.instafinancials.com/company/4n6-care-technologies-private-limited-U72900DL2019PTC355644/contact-us.html | pages/instafin_4n6care_contact.html | "Last Updated: 02-December-2024" |

Directors' other current directorships (FE): both Chandra Bhushan Kumar (08574832) and Abhinav Saurabh (10044744) are directors of "FORENSICMIND TECHNOLOGIES PRIVATE LIMITED ; U62099UW2026PTC259135 ; Director ; 24 th September, 2026" (pages/fe_dir_08574832.html, fe_dir_10044744.html). Veena Kumari (11772633; DIN allocated 17 Jun 2026) holds 4N6 Care only. TF had no page for ForensicMind (HTTP 404, pages/tofler_forensicmind.html). My note: ForensicMind is a new company (Sept 2026; "UW" = Uttarakhand), set up by the same two directors.

## 9. Forensic Care Technologies (listed separately from 4N6 Care)

| Fact | Exact quote | Source | Saved file | Date shown |
|---|---|---|---|---|
| GSTIN / form | "Forensic Care Technologies is registered as a Partnership. This business was registered under GST on 2017-07-01T00:00:00. This is GST number of Delhi state." ; "07AAEFF5725F1ZL" | https://www.knowyourgst.com/gst-number-search/forensic-care-technologies-07AAEFF5725F1ZL/ | pages/knowyourgst_forensic-care-technologies-07AAEFF5725F1ZL.html | none |
| Business address | "Shop No. 07, Plot No. F-2 Basement Tajpur Road Mohan Baba Nagar, Badarpur Delhi Pincode 110044" | same | same | none |
| Nature | "Others" | same | same | none |

My notes:
- "Forensic Care Technologies" is a **separate partnership firm** (PAN AAEFF5725F; "F" = firm), registered for GST on 1 Jul 2017, which is before 4N6 Care was incorporated in 2019.
- 4N6 Care Technologies Pvt Ltd uses the domain forensiccare.com, so the two are very probably commercially related. No registry page I saw states who the partners are.
- No MCA entity is named "Forensic Care Technologies" (CD searches for "forensic care" and "forensiccare" were empty).

---

## 7. Pyramid Cyber Security & Forensic Private Limited

| Fact | Exact quote | Source | Saved file | Date shown |
|---|---|---|---|---|
| CIN | "PYRAMID CYBER SECURITY & FORENSIC PRIVATE LIMITED HAVING CIN U74120DL2008PTC174826" | https://www.falconebiz.com/company/PYRAMID-CYBER-SECURITY-FORENSIC-PRIVATE-LIMITED-U74120DL2008PTC174826 | pages/falconebiz_pyramid.html | LAST UPDATED : 07-09-2026 |
| Incorporation / RoC | "Date of Incorporation 28 th March, 2008" ; "RoC-Delhi I" | FE | same | 07-09-2026 |
| Status | "Company Status Active" | FE | same | 07-09-2026 |
| Registered office | "registered office address is 224, munirka vihar, new delhi, south delhi, delhi, india, 110067" | FE | same | 07-09-2026 |
| Capital | "Authorized Capital ₹3,00,00,000" ; "Paid-up capital ₹2,92,80,000" | FE | same | 07-09-2026 |
| Directors | "00323060 ; ALOK GUPTA ; Director ; 3 rd March, 2008 ; 00323015 ; SAMIR GUPTA ; Director ; 3 rd March, 2008" | FE | same | 07-09-2026 |
| AGM / BS | "30 th September, 2025" / "31 st March, 2025" | FE | same | 07-09-2026 |
| Revenue band | "operating revenue range is INR 1 cr - 100 cr for the financial year ending on 31 March, 2025. It's EBITDA has decreased by 55.82%" ; "Revenue ₹ 1-10 cr" | https://www.tofler.in/pyramid-cyber-security-forensic-private-limited/company/U74120DL2008PTC174826 | pages/tofler_pyramid.html | Updated: 11 Dec 2026 |
| Charges | "State Bank of India ; No. of Loans: 1 ; Total Amount : 3.4 cr ; … 27 Jan, 2022" | TF | same | 11 Dec 2026 |
| Foreign subsidiary | "Subsidiary Companies … PYRAMID CYBER SECURITY AMERICA INC" | TF | same | 11 Dec 2026 |

Directors' other current directorships (FE):
- Samir Gupta (00323015): Rajkul Chikitsa, Eden Retirement Living, Samtech Infonet Ltd, Pyramid, I-Novate Technologies Ltd (MP), Abraxas Infotech, EI Networks, I-Novate Digital Solutions, Samtech Innovations, Calmsphere Wellbeing (OPC), and three LLPs (CyberMetric Labs LLP ABC-2187, Natcause Online Services LLP, EDXSO LLP) (pages/fe_dir_00323015.html, 01-11-2026).
- Alok Gupta (00323060): Samtech Infonet, Pyramid, Rural Broadband, AirJaldi Rural Technologies, Samtech Innovations, ARA Engitech ("Additional Director ; 28 th May, 2009"), CyberMetric Labs LLP (pages/fe_dir_00323060.html, 19-11-2026).
- None of these is on the target list.

## 8. ESEC Forte Technologies Private Limited

| Fact | Exact quote | Source | Saved file | Date shown |
|---|---|---|---|---|
| CIN | "ESEC FORTE TECHNOLOGIES PRIVATE LIMITED HAVING CIN U72900DL2011PTC213201" | https://www.falconebiz.com/company/ESEC-FORTE-TECHNOLOGIES-PRIVATE-LIMITED-U72900DL2011PTC213201 | pages/falconebiz_esecforte.html | LAST UPDATED : 07-11-2026 |
| Incorporation | "Date of Incorporation 31 st January, 2011" ; "RoC-Delhi I" | FE | same | 07-11-2026 |
| Status | "Company Status Active" | FE | same | 07-11-2026 |
| Registered office | "registered office address is 109, first floor, rishabh ipex mall, opposite max hospital, i p extension, patpar ganj, shahdara … delhi, india, 110092" | FE | same | 07-11-2026 |
| Capital | "Authorized Capital ₹1,20,00,000" ; "Paid-up capital ₹1,10,00,000" | FE | same | 07-11-2026 |
| Directors | "03499753 ; SACHIN KUMAR ; Director ; 11 th April, 2011 ; 05275309 ; KUNAL BAJAJ ; Director ; 30 th August, 2013" | FE | same | 07-11-2026 |
| AGM / BS | "30 th September, 2025" / "31 st March, 2025" | FE | same | 07-11-2026 |
| Revenue band | "Esec Forte Technologies's operating revenue range is INR 100 cr - 500 cr for the financial year ending on 31 March, 2025." ; "Revenue ₹ 100-150 cr" | https://www.tofler.in/esec-forte-technologies-private-limited/company/U72900DL2011PTC213201 | pages/tofler_esecforte.html | Updated: 10 Dec 2026 |
| Charges | "CitiBank N.A. … 30.0 cr ; 21 Apr, 2026" ; "ICICI Bank Limited … 12.5 cr ; 06 May, 2026" ; "RBL Bank Limited … 4.0 cr ; 03 Jun, 2025" ; "HDFC Bank Limited … 1.2 cr ; 03 Jan, 2020" | TF | same | 10 Dec 2026 |
| Foreign subsidiaries | "Subsidiary Companies … ESEC FORTE TECHNOLOGIES SINGAPORE PTE LTD ; Singapore … ESEC FORTE TECHNOLOGIES LANKA PVT LTD ; Sri Lanka" | TF | same | 10 Dec 2026 |
| GST (FE) | "07AACCE******** … Pincode 110085 … Retail Business, Wholesale Business" | FE | pages/falconebiz_esecforte.html | 07-11-2026 |

Directors' other directorships (FE):
- Sachin Kumar (03499753): "KORVIDS CONSULTING PRIVATE LIMITED ; U72200DL2012PTC230829 ; Director ; 18 th October, 2013" (TF also lists Korvids Tech Services, "Strike Off").
- Kunal Bajaj (05275309): ESEC Forte only.

(pages/fe_dir_03499753.html, fe_dir_05275309.html)

## 10. TNS Networking Solutions Private Limited (SFIO Cellebrite supplier)

Entity match: CD lists two entries with the same registration number 163887 under two CINs (`companydetails_tns-*`). FE gives "PREVIOUS NAME/CIN … U72300DL2007PTC163887" and current "CIN U85100DL2007PTC163887". It is one company.

| Fact | Exact quote | Source | Saved file | Date shown |
|---|---|---|---|---|
| CIN | "CIN U85100DL2007PTC163887" (previous CIN "U72300DL2007PTC163887") | https://www.falconebiz.com/company/TNS-NETWORKING-SOLUTIONS-PRIVATE-LIMITED-U72300DL2007PTC163887 | pages/falconebiz_tns.html | LAST UPDATED : 03-10-2026 |
| Incorporation | "Date of Incorporation 24 th May, 2007" ; "RoC-Delhi I" | FE | same | 03-10-2026 |
| Status | "Company Status Active" | FE | same | 03-10-2026 |
| Activity (as filed) | "Human health activities" | FE | same | 03-10-2026 |
| Registered office | "registered office address is 293, dhanmills road, chhatarpu, chhatarpur, new delhi, delhi, india, 110030" | FE | same | 03-10-2026 |
| Capital | "Authorized Capital ₹1,50,00,000" ; "Paid-up capital ₹1,00,00,000" | FE | same | 03-10-2026 |
| Directors | "00002910 ; SANJEEV JAIN ; Director ; 24 th May, 2007 ; 03118560 ; EKTA JAIN ; Director ; 21 st June, 2010 ; 03488068 ; AMIT CHAHAL ; Director ; 15 th June, 2011" | FE | same | 03-10-2026 |
| AGM / BS | "30 th September, 2025" / "31 st March, 2025" | FE | same | 03-10-2026 |
| Revenue band | "operating revenue range is INR 100 cr - 500 cr for the financial year ending on 31 March, 2025. It's EBITDA has increased by 415.76%" ; "Revenue ₹ 100-150 cr" | https://www.tofler.in/tns-networking-solutions-private-limited/company/U72300DL2007PTC163887 | pages/tofler_tns.html | Updated: 11 Dec 2026 |
| Charges | "Yes Bank Limited … 31.2 cr ; 15 Feb, 2021" ; "HDFC Bank Limited … 6.0 cr ; 03 Jan, 2026" ; "Corporation Bank ; No. of Loans: 3 ; Total Amount : 1.2 cr" | TF | same | 11 Dec 2026 |

Directors' other current directorships (FE):
- Sanjeev Jain (00002910): BLM Software, TNS Infrastructure Technology (U72100DL2007PTC159973), CIT Neotel, Farnetic Technologies (2024), Grayleap (Haryana), Connect Netsecure, CEOITBOX Tech Services LLP.
- Ekta Jain (03118560): Haryana Milk Foods Ltd, TNS Infrastructure Technology, Farnetic, CEOITBOX LLP.
- Amit Chahal (03488068): Tenwave Infotech, CIT Neotel, Innovirtuz Technologies, Bloom Integrated Services.
- None of these is on the target list. TF marks Connect Netsecure and Bloom Integrated Services as "Strike Off", although FE still lists them as current directorships; the sources disagree.

(pages/fe_dir_00002910.html, fe_dir_03118560.html, fe_dir_03488068.html, all 12-11-2026)

## 11. Alibi Global Private Limited (Kerala police supplier)

| Fact | Exact quote | Source | Saved file | Date shown |
|---|---|---|---|---|
| CIN | "ALIBI GLOBAL PRIVATE LIMITED HAVING CIN U72900KL2020PTC064348" | https://www.falconebiz.com/company/ALIBI-GLOBAL-PRIVATE-LIMITED-U72900KL2020PTC064348 | pages/falconebiz_alibi.html | LAST UPDATED : 19-08-2026 |
| Incorporation / RoC | "Date of Incorporation 14 th September, 2020" ; "RoC-Ernakulam" | FE | same | 19-08-2026 |
| Status | "Company Status Active" | FE | same | 19-08-2026 |
| Registered office | "registered office address is tc 9/2519-3, sasthamangalam vellayambalam road, janvilla lane, sasthamangalam, thiruvananthapuram, kerala, india, 695010" | FE | same | 19-08-2026 |
| Capital | "Authorized Capital ₹50,00,000" ; "Paid-up capital ₹50,00,000" (CD, stale: "Rs. 1000000 … Rs. 100000") | FE | same | 19-08-2026 |
| Directors | "06823131 ; BALACHANDRAN CHANDRASEKHARANPILLAI ; Director ; 14 th September, 2020 ; 07539335 ; SOWMYA BALAN ; Director ; 1 st April, 2024 ; 10624205 ; ANITHA BALAKRISHNAN ; Director ; 30 th September, 2024 ; PAST DIRECTORS" | FE | same | 19-08-2026 |
| Directors (TF, conflicting) | "The company has two directors - Sowmya Balan and Anitha Balakrishnan." | https://www.tofler.in/alibi-global-private-limited/company/U72900KL2020PTC064348 | pages/tofler_alibi.html | Updated: 07 Dec 2026 |
| AGM / BS | "30 th September, 2025" / "31 st March, 2025" (TF: 30 Sep 2023) | FE | same | 19-08-2026 |
| Revenue band | "Revenue ₹ 1-10 cr" | TF | pages/tofler_alibi.html | 07 Dec 2026 |
| Charges | "Kerala Financial Corporation … 5.0 cr ; 14 Aug, 2024" ; "The Federal Bank Limited … 2.0 cr ; 29 Oct, 2022" ; "HDFC Bank Limited … 1.0 cr ; 16 Aug, 2022" ; FE "6 active" | TF / FE | as above | — |
| GST (FE) | "07AAUCA******** … State Delhi" (a Delhi GST registration) | FE | pages/falconebiz_alibi.html | 19-08-2026 |

Directors' other current directorships (FE):
- Balachandran Chandrasekharanpillai (06823131): "VIDYARUPA SCHOOL OF MANAGEMENT STUDIES PRIVATE LIMITED ; U80903KL2014PTC036802".
- Sowmya Balan (07539335): "GANDHIMATHI TRADING & EXIM PRIVATE LIMITED ; U51909KL2016PTC046931" and "ALIBI TECHNOLOGIES LLP ; AAZ-7695 ; Designated Partner ; 17 th June, 2024".
- Anitha Balakrishnan: Alibi only.

My note: TF's director list omits Balachandran. He may have ceased office, and FE could be stale on this.

## 12. 3rd Eye Techno Solutions Private Limited (Delhi Police Crime Branch, ₹4,98,04,850)

| Fact | Exact quote | Source | Saved file | Date shown |
|---|---|---|---|---|
| CIN | "3RD EYE TECHNO SOLUTIONS PRIVATE LIMITED HAVING CIN U72300DL2014PTC268459" | https://www.falconebiz.com/company/3RD-EYE-TECHNO-SOLUTIONS-PRIVATE-LIMITED-U72300DL2014PTC268459 | pages/falconebiz_3rdeye.html | LAST UPDATED : 06-08-2026 |
| Incorporation | "Date of Incorporation 30 th June, 2014" ; "RoC-Delhi I" | FE | same | 06-08-2026 |
| Status | "Company Status Active" | FE | same | 06-08-2026 |
| Registered office | "registered office address is first floor of property b-213 okhla industrial area , phase-1, delhi, south delhi, delhi, india, 110020" | FE | same | 06-08-2026 |
| Capital | "Authorized Capital ₹1,00,00,000" ; "Paid-up capital ₹18,50,000" | FE | same | 06-08-2026 |
| Directors (all appointed at incorporation) | "06830863 ; BHARAT MADHAVDAS BAJAJ ; … 06830878 ; KARISHMA SANJAY KHATRI ; … 06799129 ; NIRAJ KUMAR ; … 06830854 ; MANOJ SUMARMAL WADHWANI ; … 06802185 ; DARSHAN ARUN WADIKAR ; … 06830833 ; ANIL HUKUMATRAI BAJAJ ; Director ; 30 th June, 2014" | FE | same | 06-08-2026 |
| AGM / BS | "30 th September, 2025" / "31 st March, 2025" (TF: 30 Sep 2024) | FE | same | 06-08-2026 |
| Revenue band | "operating revenue range is INR 1 cr - 100 cr for the financial year ending on 31 March, 2024" ; "Revenue ₹ 50-75 cr" | https://www.tofler.in/3rd-eye-techno-solutions-private-limited/company/U72300DL2014PTC268459 | pages/tofler_3rdeye.html | Updated: 21 Sep 2026 |
| Charges | "ICICI Bank Limited … 27.8 cr ; 12 May, 2025" ; "Bank of Maharashtra … 8.0 cr ; 21 Oct, 2020" | TF | same | 21 Sep 2026 |
| GST (Delhi) | "07AAACZ7603B1ZM … B-2 2ND FLOOR 60 FOOT ROAD PUL PEHLADPUR Delhi … 110044 … Wholesale Business" | https://www.knowyourgst.com/gst-number-search/3rd-eye-techno-solutions-private-limited-07AAACZ7603B1ZM/ | pages/knowyourgst_3rdeye_07AAACZ7603B1ZM.html | none |
| GST (Maharashtra) | "3RD EYE TECHNO SOLUTIONS PRIVATE LIMITED Maharashtra , 27AAACZ7603B1ZK" | KYG search | pages/knowyourgst_name_3rdeye.html | none |
| Linked company | "FACT FINDING TECH PRIVATE LIMITED ; Active ; 1.0 Cr ; 5 ; Delhi" (5 common directors) | TF | pages/tofler_3rdeye.html | 21 Sep 2026 |

**Fact Finding Tech Pvt Ltd** (sister company):
- "HAVING CIN U62010DL2023PTC424290"
- "Date of Incorporation 26 th December, 2023"
- "Authorized Capital ₹1,00,00,000" ; "Paid-up capital ₹1,00,00,000"
- "registered office address is b-213, 2nd floor, okhla industrial area phase-i, new delhi … 110020"
- All directors appointed "26 th December, 2023": Sanjay Morumal Khatri (07887246), Anil Hukumatrai Bajaj (06830833), Shikhar Agarwal (09185434), Bharat Madhavdas Bajaj (06830863), Darshan Arun Wadikar (06802185), "06799129 ; NIRAJ KUMAR ; Managing Director", Manoj Sumarmal Wadhwani (06830854)

Source: pages/falconebiz_factfinding.html (LAST UPDATED : 06-08-2026). Shikhar Agarwal is also a director of "TECHNO FRIEND PRIVATE LIMITED ; U72900UP2021PTC146578" (pages/fe_dir_09185434.html).

## 13. Bhavi Commtech Private Limited

| Fact | Exact quote | Source | Saved file | Date shown |
|---|---|---|---|---|
| CIN | "BHAVI COMMTECH PRIVATE LIMITED HAVING CIN U72900DL2013PTC253840" | https://www.falconebiz.com/company/BHAVI-COMMTECH-PRIVATE-LIMITED-U72900DL2013PTC253840 | pages/falconebiz_bhavi.html | LAST UPDATED : 15-07-2026 |
| Incorporation | "Date of Incorporation 11 th June, 2013" ; "RoC-Delhi I" | FE | same | 15-07-2026 |
| Status | "Company Status Active" | FE | same | 15-07-2026 |
| Registered office | "registered office address is flat no. c-202, arvind apartments, plot no. 9, sector 19b, dwarka, new delhi, south west delhi, delhi, india, 110075" (my note: a residential flat used as registered office) | FE | same | 15-07-2026 |
| Capital | "Authorized Capital ₹2,00,000" ; "Paid-up capital ₹1,00,000" | FE | same | 15-07-2026 |
| Directors | "05336744 ; BINAY SHANKAR SAHAY ; Director ; 11 th June, 2013 ; 05336750 ; BHARTI SAHAY ; Director ; 11 th June, 2013 ; 05336823 ; VIPUL BHARTI SAHAY ; Director ; 11 th June, 2013" | FE | same | 15-07-2026 |
| AGM / BS | "30 th September, 2025" / "31 st March, 2025" | FE | same | 15-07-2026 |
| Revenue band | "operating revenue range is INR 1 cr - 100 cr for the financial year ending on 31 March, 2018" (latest TF band; current "Revenue Not Available") | https://www.tofler.in/bhavi-commtech-private-limited/company/U72900DL2013PTC253840 | pages/tofler_bhavi.html | Updated: 10 Oct 2026 |
| Charges | "Union Bank of India … 0.1 cr ; 21 Jan, 2025" | TF | same | 10 Oct 2026 |

All three directors are also directors of "SHIVI ENERGY SOLUTIONS PRIVATE LIMITED ; U40108DL2019PTC356558" (pages/fe_dir_05336744.html, fe_dir_05336750.html, fe_dir_05336823.html).

## 14. Pascal Computers Private Limited (Kolkata; GSTIN 19AADCP9769M1ZE)

| Fact | Exact quote | Source | Saved file | Date shown |
|---|---|---|---|---|
| CIN | "PASCAL COMPUTERS PRIVATE LIMITED HAVING CIN U72200WB1982PTC034713" | https://www.falconebiz.com/company/PASCAL-COMPUTERS-PRIVATE-LIMITED-U72200WB1982PTC034713 | pages/falconebiz_pascal.html | LAST UPDATED : 10-12-2026 |
| Incorporation | "Date of Incorporation 23 rd March, 1982" ; "RoC-Kolkata I" | FE | same | 10-12-2026 |
| Status | "Company Status Active" | FE | same | 10-12-2026 |
| Registered office | "registered office address is 3c sundaram building 46f rafi ahmed kidwai road ppark street, kolkata, west bengal, india, 700016" | FE | same | 10-12-2026 |
| Capital | "Authorized Capital ₹50,00,000" ; "Paid-up capital ₹30,00,000" | FE | same | 10-12-2026 |
| Directors | "00473106 ; MALAY GHOSH ; Whole-time director ; 22 nd September, 2000 ; 10594198 ; SHREYASI GHOSH ; Additional Director ; 19 th April, 2024" | FE | same | 10-12-2026 |
| AGM / BS | "25 th September, 2026" / "31 st March, 2026" | FE | same | 10-12-2026 |
| Charges | "Indian Bank … 0.1 cr ; 23 Mar, 2009" | https://www.tofler.in/pascal-computers-private-limited/company/U72200WB1982PTC034713 | pages/tofler_pascal.html | Updated: 12 Sep 2026 |
| GSTIN match | "PASCAL COUMPUTERS PVT. LTD. West Bengal , 19AADCP9769M1ZE" (sic, the GST record misspells "Computers"). FE GST: "19AADCP******** … West Bengal … Registration Date 1 st July, 2017" | KYG PAN search "AADCP9769M"; FE | pages/knowyourgst_pan_pascal.html; falconebiz_pascal.html | none / 10-12-2026 |

Neither director holds any other current directorship (pages/fe_dir_00473106.html, fe_dir_10594198.html). My note: the GSTIN in the tender records maps to this MCA company.

## 15a. HGM Technologies Private Limited (NIA bid)

| Fact | Exact quote | Source | Saved file | Date shown |
|---|---|---|---|---|
| CIN | "HGM TECHNOLOGIES PRIVATE LIMITED HAVING CIN U72900AS2021PTC021946" | https://www.falconebiz.com/company/HGM-TECHNOLOGIES-PRIVATE-LIMITED-U72900AS2021PTC021946 | pages/falconebiz_hgm.html | LAST UPDATED : 06-11-2026 |
| Incorporation | "Date of Incorporation 24 th September, 2021" ; "RoC-Guwahati" | FE | same | 06-11-2026 |
| Status | "Company Status Active" | FE | same | 06-11-2026 |
| Registered office | "registered office address is md tayebulla road, dighalipukhuri(east), guwahati, kamrup, assam, india, 781001" | FE | same | 06-11-2026 |
| Capital | "Authorized Capital ₹15,00,000" ; "Paid-up capital ₹1,00,000" (TF: "INR 1.00 lac … INR 1.00 lac") | FE / TF | as named | — |
| Directors (FE) | "09780654 ; SURAJ DEY ; Director ; 2 nd November, 2022 ; 10151069 ; PETER SMITH MOMIN ; Director ; 1 st April, 2026 ; PAST DIRECTORS" | FE | same | 06-11-2026 |
| Directors (TF, older) | "The company has three directors - Siddhartha Deka, Upakul Deka, and Suraj Dey." (DINs 09332228, 09332229, 09780654) | https://www.tofler.in/hgm-technologies-private-limited/company/U72900AS2021PTC021946 | pages/tofler_hgm.html | Updated: 26 Oct 2026 |
| AGM / BS | "30 th September, 2026" / "31 st March, 2026" | FE | same | 06-11-2026 |
| Charges | "0 active" | FE | same | 06-11-2026 |

FE director pages for Siddhartha Deka and Upakul Deka list no current directorships (pages/fe_dir_09332228.html, fe_dir_09332229.html), and both DINs were allocated on "24 th September, 2021", the incorporation day. My note: the founders appear to have left the board and Peter Smith Momin joined in April 2026, a change of control shortly before the 2026 NIA bid.

## 15b. Cyphy Tech Security Private Limited (NIA bid)

| Fact | Exact quote | Source | Saved file | Date shown |
|---|---|---|---|---|
| CIN | "CYPHY TECH SECURITY PRIVATE LIMITED HAVING CIN U80200MH2023PTC399729" | https://www.falconebiz.com/company/CYPHY-TECH-SECURITY-PRIVATE-LIMITED-U80200MH2023PTC399729 | pages/falconebiz_cyphy.html | LAST UPDATED : 27-07-2026 |
| Incorporation | "Date of Incorporation 27 th March, 2023" ; "RoC-Nagpur" | FE | same | 27-07-2026 |
| Status / activity | "Company Status Active" ; "Security systems service activities" | FE | same | 27-07-2026 |
| Registered office | "registered office address is flat no. 202, plot no. 28 & 29 a, arihant residency, near all india reporter, congress nagar … nagpur, maharashtra, india, 440012" (my note: residential flat) | FE | same | 27-07-2026 |
| Capital | "Authorized Capital ₹10,00,000" ; "Paid-up capital ₹1,00,000" | FE | same | 27-07-2026 |
| Directors | "07994416 ; SHANTIKUMAR SUBHASH DUGAD ; Director ; 27 th March, 2023 ; 10090854 ; DIPAK SUBHASH DUGAD ; Director ; 27 th March, 2023" | FE | same | 27-07-2026 |
| AGM / BS | "30 th September, 2025" / "31 st March, 2025" | FE | same | 27-07-2026 |
| GST (FE) | "22AAKCC******** … State Chhattisgarh … Registration Date 8 th November, 2024" | FE | same | 27-07-2026 |

Neither director holds another current directorship (pages/fe_dir_07994416.html, fe_dir_10090854.html).

## 15c. Reach Spire Private Limited (NIA bid)

| Fact | Exact quote | Source | Saved file | Date shown |
|---|---|---|---|---|
| CIN | "REACH SPIRE PRIVATE LIMITED HAVING CIN U47411UP2024PTC201690" | https://www.falconebiz.com/company/REACH-SPIRE-PRIVATE-LIMITED-U47411UP2024PTC201690 | pages/falconebiz_reachspire.html | LAST UPDATED : 17-03-2026 |
| Incorporation | "Date of Incorporation 26 th April, 2024" ; "RoC-Uttar Pradesh II" | FE | same | 17-03-2026 |
| Status / activity | "Company Status Active" ; "Retail sale of computers and computer peripherals" | FE | same | 17-03-2026 |
| Registered office | "registered office address is b-88,gf-3, ramprastha colony, chander nagar, ghaziabad … uttar pradesh, india, 201011" | FE | same | 17-03-2026 |
| Capital | "Authorized Capital ₹10,00,000" ; "Paid-up capital ₹1,00,000" | FE | same | 17-03-2026 |
| Directors | "10605456 ; ASHOK KUMAR AGGARWAL ; Director ; 26 th April, 2024 ; 10605457 ; MAMTA AGGARWAL ; Director ; 26 th April, 2024" | FE | same | 17-03-2026 |
| AGM / BS | "27 th September, 2025" / "31 st March, 2025" | FE | same | 17-03-2026 |
| Charges | "0 active" | FE | same | 17-03-2026 |

Both DINs were allocated on the incorporation day ("26 th April, 2024"), and neither director holds another directorship (pages/fe_dir_10605456.html, fe_dir_10605457.html).

## 16. Systech (Kolkata): low-confidence candidate only

- The CD search for "systech" lists one Kolkata company: "Systech Infosolutions Private Limited ACTIVE P-733, BLOCK A, LAKE TOWN KOLKATA WEST BENGAL INDIA 700089" (`pages/cd_search2_systech.html`; CD shows it as active, which is stale).
- FE shows:
  - "CIN U72200WB2012PTC171711"
  - "Company Status Strike Off"
  - "Date of Incorporation 6 th January, 2012"
  - "RoC-Kolkata II"
  - capital "₹5,00,000" / "₹1,00,000"
  - AGM "N/A"
  - (pages/falconebiz_systech.html, "LAST UPDATED : 04-08-2020")
- TF shows "Strike Off | Updated: 01 Dec 2026", with directors "Sandip Mitra ; 02774298" and "Soumya Shubhra Kundu ; 05287335" (pages/tofler_systech.html).
- FE director pages for these two DINs returned a generic page (fe_dir_02774298.html, fe_dir_05287335.html), so no directorship data was obtained.

My note: a struck-off company cannot be a current bidder, so the "Systech" in Kolkata tenders is probably an unregistered firm or proprietorship. The KYG "systech" search (`pages/knowyourgst_name_systech.html`) showed no West Bengal entity on its first page. **Not identified.**

## Not profiled (GST shows individuals): GSTIN structure only

The standard GSTIN layout is: 2-digit state code + 10-character PAN + entity number + "Z" + check digit. In a PAN, the 4th character is the holder type: P = individual, F = firm, C = company. This is my note from the published GSTIN/PAN format, not from a government page fetched here.

| Trade name (from tender records) | GSTIN | Structure (my note) |
|---|---|---|
| Krypton Systems | 19AEPPM0898H1ZT | State 19 = West Bengal; PAN 4th char "P" = individual (proprietorship); entity no. 1 |
| K.S. Enterprise | 19AFVPB8145D4Z5 | West Bengal; "P" = individual; entity no. 4 (the 4th registration under that PAN in WB) |
| TIHOTS | 19ACXPB9186H1ZT | West Bengal; "P" = individual; entity no. 1 |

For comparison: Cyint Technologies (07AAGFC4701J1ZN) and Forensic Care Technologies (07AAEFF5725F1ZL) are "F" (firms) in Delhi (07). Pascal Computers (19AADCP9769M1ZE) is "C" (company) in West Bengal.

No government source (the GST portal requires a captcha) was used. Trade-name facts for these three were **not obtained**, and they were deliberately not searched on aggregators.

---

## Cross-links

**A. Shared directors between companies on the target list: none found.**
- I collected current directorships for all 48 DINs on FE director pages and checked every CIN against the 16 target CINs (parsed list saved as `directors_current_falconebiz.txt`).
- No DIN holds a current directorship in two different target companies.
- FE hides past directorships behind a paywall, so links that have ended cannot be excluded.

**B. Shared directors with non-target companies (group structures):**
1. Pelorus Technologies ↔ Pelorus Forensic Services: shared director Charmaine Ramesh (01687815). Infovault Solutions, Infovault Systems, Finacus Solutions, USInteractive (India) and Datasequre Technologies form one director network. Rahul Ramashankar Dwivedi (Pelorus Forensic) and Manoj Ramashankar Dwivedi (Pelorus Tech) share a patronymic; a family link is my inference.
2. Pelorus Technologies ↔ Cyber Periscope Technologies Pvt Ltd (Delhi, IP Extension, Patparganj, 110092): Kaushal Manilal Bheda is "Additional Director" at both (Pelorus since 16 Feb 2026; Cyber Periscope since 5 Jun 2026). Source: fe_dir_10214435.html.
3. 3rd Eye Techno Solutions ↔ Fact Finding Tech: 5 common directors (Bajaj ×2, Wadhwani, Wadikar, Niraj Kumar). The registered offices are in the same building, "B-213 Okhla Industrial Area Phase-1" (3rd Eye: first floor; Fact Finding: 2nd floor). Fact Finding Tech was incorporated 26 Dec 2023 with ₹1 crore paid up. Sources: falconebiz_3rdeye.html, falconebiz_factfinding.html, tofler_3rdeye.html.
4. Themis Forensics ↔ Allianz Cyber Security India: common director Dinesh Gaur (06458549). Allianz Cyber's last AGM shown is 30 Sep 2022. Sources: fe_dir_06458549.html, falconebiz_allianzcyber.html.
5. Lab Systems (India) ↔ Grab Data Technologies ↔ Fetch Data India: the same two directors sit on all three boards. Source: fe_dir_00591188.html, fe_dir_06482092.html.
6. 4N6 Care Technologies ↔ ForensicMind Technologies Pvt Ltd (inc. 24 Sep 2026): the same two directors. 4N6 Care's website is forensiccare.com, and **Forensic Care Technologies** is a separate Delhi partnership (GSTIN 07AAEFF5725F1ZL). The brand link is shown by the domain (instafin_4n6care_contact.html); a partner link is not established.

**C. Shared registered addresses among target companies: none identical.** Proximity only (my note; not evidence of a link):
- Okhla Industrial Area Phase-1, Delhi 110020: 3rd Eye (B-213, 1st floor), Fact Finding Tech (B-213, 2nd floor), and Cyint Technologies' GST address (B-108, DDA Sheds).
- Patparganj / IP Extension, East Delhi 110091–92: Nextechno Gen (Plot 73, Patparganj Industrial Area), ESEC Forte (109 Rishabh IPEX Mall), 4N6 Care (Mayur Vihar Ph 1 / Patpadganj), Cyber Periscope (Sahyadri Apartment, IP Extension).
- PIN 110044 (Badarpur / Pul Pehladpur): 3rd Eye's Delhi GST address and Forensic Care Technologies' GST address. The street addresses differ.

**D. Foreign links:**
- No target company is shown as a subsidiary of a foreign company: every FE page gives "Company Sub-Category Non-govt company".
- TF lists **outbound** foreign subsidiaries only: ESEC Forte (Singapore Pte Ltd; Lanka Pvt Ltd) and Pyramid Cyber Security (Pyramid Cyber Security America Inc).
- No foreign-national director is identifiable from these sources. The aggregators do not show nationality, and all directors hold Indian DINs. No Israeli, Swedish, Russian or Cypriot link appeared.
- Shareholding detail is paywalled.

**E. Timing / thin capitalisation (my notes):**
- Reach Spire was incorporated 26 Apr 2024 with ₹1 lakh paid up, about 2 years before the 2026 NIA bid.
- Cyphy Tech Security was incorporated 27 Mar 2023 with ₹1 lakh.
- HGM changed directors in Nov 2022 and Apr 2026.
- Themis Forensics has ₹1 lakh paid up; its whole current board was appointed 30 Sep 2023.
- Nextechno Gen's capital figures differ across sources (possible recent increase).
- No target company was incorporated within months of the award dates given.

**F. Status flags:**
- Systech Infosolutions is "Strike Off".
- Allianz Cyber Security India (Themis sister company) shows no filing after FY2022.
- Tofler's network lists struck-off former affiliates for Pelorus (4), TNS (4), Pyramid (6), ESEC Forte (1), Themis (Bit and Byte Technologies) and Nextechno (Hilltop Debt Management).
- FE says Dinesh Gaur "is not the director of any ACTIVE non-compliant company".

## Not obtained / limits

- **zaubacorp.com and thecompanycheck.com:** blocked by a Cloudflare challenge (403), so not used. Themis Forensics' CIN was first seen in a zaubacorp search-result snippet, and an earlier director (Parag Gupta) and an earlier appointment date for Shubh Garg (15 Sep 2022) appeared only in snippets. Those are **unverified**; I could not open or save them.
- **Past directors and shareholding:** behind FE's "UNLOCK WITH GOLD" paywall and Tofler Pro. Shareholder names, any foreign shareholders, and financial statements were not obtained.
- **FE director pages:** they show current directorships only. Pages for DINs 02774298 and 05287335 (Systech) returned a generic page.
- **Cyint Technologies:** identified only as a Delhi GST partnership. Partners were not identified (not on MCA), and no WB registration was found.
- **"Systech (Kolkata)":** not identified; the only Kolkata MCA candidate is struck off.
- **Krypton Systems / K.S. Enterprise / TIHOTS:** no government-source trade-name data (the GST portal needs a captcha). GSTIN structure only.
- **ForensicMind Technologies (U62099UW2026PTC259135):** Tofler page 404; not further examined.
- **Conflicts between sources** are recorded inline (Nextechno capital; Alibi and HGM directors; AGM dates). FE pages updated more recently generally show later AGMs than TF.
- **Not done:** no MCA V3 direct check (requires login and captcha), and no ROC charge documents.
