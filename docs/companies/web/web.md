# Forensic-tool vendors in India: open-web research

Retrieved 2026-12-11 (UTC). Every page relied on is saved under `pages/`: `.html` is the raw response, `.txt` is the extracted text, and the first two lines of each `.txt` give the source URL and fetch time. Quotes are copied exactly from those files. "My note" marks my own inference. A row marked "search snippet only" means the page could not be fetched and saved (blocked or 404), so the text comes from a search-engine result. Treat those rows as leads.

Scope rules applied:
- No company-registry aggregators were used.
- For proprietorships, only business-level facts are recorded.
- No personal phone numbers, emails or home addresses are reproduced. Company business addresses taken from company websites or official records are included where they help match companies to each other.

---

## 0. What the four brands publish about Indian partners

| Brand | Exact quote | URL | Saved file | Date |
|---|---|---|---|---|
| MSAB (XRY) | Partner list, "Asia" section: "Cyint Technologies – INDIA" … "Pelorus – INDIA" | https://www.msab.com/about-us/partners/ | pages/msab_partners.txt (lines 481, 495) | live page, fetched 2026-12-11 |
| MSAB | Page intro: "Looking to become an authorized partner?" and, in its own words, "serves customers in more than 100 countries worldwide, through its own sales offices and through distributors." | same | same | same |
| MSAB | Themis Forensics, the 2026 FSL Rohini XRY Pro seller, is **not** on MSAB's public partner list (my note: I checked the whole list). | same | same | same |
| Magnet Forensics (Axiom) | "Magnet Forensics channel partners … Asia Pacific … India / 3rd Eye Techno Solutions Pvt. Ltd. / India / eSec Forte Technologies" | https://www.magnetforensics.com/partners/ | pages/magnet_partners.txt (lines 281-330) | live page, fetched 2026-12-11 |
| Cellebrite | The public site has no partner locator. Its contact page lists its own Indian subsidiary: "India Cellebrite Digital Intelligence Solutions Pvt Ltd / E-48, Sector 63, Noida, District – Gautam / Budh Nagar, Uttar Pradesh 201301, India" | https://cellebrite.com/en/contact/ | pages/cellebrite_contact.txt (lines 379-381) | fetched 2026-12-11 |
| Cellebrite | "Join Cellebrite and our channel partner Pelorus Technologies at Milipol India 2025" (search snippet only). The live page now returns 404, and Wayback was unreachable from this session. The Wire (July 2025) quotes the same page; see the Pelorus section. | https://cellebrite.com/en/events/milipol-india-2025/ (Wayback snapshot 20260317102127 exists per archive.org availability API) | not saved | event 23-25 Apr 2025 |
| Cellebrite | The Raksha Expo page names no partner: "Meet Cellebrite at Raksha Expo / December 7-9, 2026 \| Bharat Future City, Hyderabad / Booth R102" | https://cellebrite.com/en/events/cellebrite-at-raksha-expo-2026/ | pages/cellebrite_raksha_expo_2026.txt | fetched 2026-12-11 |
| Oxygen Forensics | The domain is seized. Every URL tried returned the seizure image: "This domain has been seized by the Bureau of Industry and Security pursuant to 18 U.S.C. § 981(a)(1)(A) … in accordance with a warrant issued by the United States District Court for the Central District of California." | https://oxygenforensics.com/en/resources/resellers-cat/india/ | pages/oxygen_seizure_banner_2026-12-11.png | fetched 2026-12-11 |
| Oxygen Forensics | The India reseller page and the "Oxygen Forensics and mh Services" release are archived on Wayback (snapshots 20240616225258 and 20240616214332, per the archive.org API), but web.archive.org and archive.ph reset the connection from this session. Search snippet only: "Oxygen Forensics has significantly expanded its distribution rights to mh Service for the India region", with an executive describing mh Service as "the new distributor in India". | https://oxygenforensics.com/en/resources/oxygen-forensics-and-mh-services/ | not saved | undated |

---

## 1. Pelorus Technologies Private Limited (Mumbai)

| Fact | Exact quote | URL | Saved file | Date |
|---|---|---|---|---|
| Claims Cellebrite and MSAB as partners | "We have the world's best tools from partners like ADF Solutions, Atola Technology, Belkasoft, Cellebrite, MCMS, MSAB, and many others." (CEO Rahul Dwivedi) | https://theprint.in/ani-press-releases/pelorus-technologies-launches-its-intelligence-digital-forensics-excellence-center/925035 | pages/theprint_pelorus_excellence_center.txt | 2022-04-21 |
| Scale of law-enforcement customer base (self-described) | "Working with more than 40+ law enforcement agencies across India" | same | same | same |
| Listed by MSAB | "Pelorus – INDIA" | https://www.msab.com/about-us/partners/ | pages/msab_partners.txt | live 2026-12-11 |
| Maharashtra government order: 80 UFED licence renewals and 2 new UFEDs | The order (Marathi; English names and figures as printed) says 80 UFED licences for cyber police stations were renewed and 2 new UFEDs bought from "M/s Pelorus Technologies Pvt. Ltd, Mumbai" for "रु. १७,८६,३२,०००/-" (₹17,86,32,000). It approves ₹66,98,700 to Pelorus for comprehensive warranty and maintenance of "Mobile Device Forensic tools" for Dec 2023 to Aug 2024. Signed 24 June 2025, Home Dept, GR संकीर्ण-0525/प्र.क्र.150. | https://www.mahapolice.gov.in/uploads/ca0dc0fe0eb63237fc82fd717f80b60c.pdf | pages/mahapolice_order.pdf, pages/mahapolice_order.txt | 2025-06-24 |
| Customer types named by director | "He details Pelorus' work across cyber cells, ATS, CIDs, Enforcement Directorate, GST, Income Tax and other central agencies" (Kaushal Bheda, Director) | https://www.dqchannels.com/emerging-tech/pelorus-technologies-inside-indias-forensics-cybersecurity-engine-10789453 | pages/dqchannels_pelorus.txt | 2025-11-19 |
| Describes itself as distributor | Heading: "Dual Role: Vendor, Distributor & Integration Partner for Global OEMs" | same | same | same |
| OPSWAT reseller; government/LEA focus | "Pelorus Technologies will leverage its extensive network and expertise to focus on reselling OPSWAT's critical infrastructure protection solutions." | https://www.opswat.com/blog/pelorus-technologies-named-official-opswat-channel-partner | pages/opswat_pelorus.txt | 2024-06-07 |
| The Wire: MSAB national distributor and Cellebrite partner | "As its national distributor for India, Pelorus is responsible for delivering MSAB's advanced digital intelligence…"; "Pelorus Technologies is a key partner of Cellebrite's and was recently honoured with the "Outstanding Partner Excellence Award – APAC""; "Cellebrite's official website, which refers to Pelorus Technologies as their "channel partner" for Milipol India 2025" | https://m.thewire.in/article/government/delhi-police-ai-companies | pages/thewire_delhi_police_ai_companies_WEBFETCH_NOTES.md (page is JS-rendered; excerpts via WebFetch, max ~125 chars each) | 2025-07-03 |
| The Wire: import records | "Our investigation identified 118 shipments from Cellebrite Asia Pacific" (per WebFetch summary: shipments to Pelorus as of 9 June 2025, plus 23 from MSAB) | same | same | same |
| The Wire: supplied Innefu facial recognition to Delhi Police | "It supplies Delhi Police with the facial recognition system developed by Innefu Labs." | same | same | same |
| IFF on Themis vs Pelorus | "In July 2025, The Wire reported that another firm, Pelorus Technologies, had been described as MSAB's "national distributor for India". The bid papers do not explain the restriction to Themis." | https://internetfreedom.in/your-cloud-your-chats-even-your-tinder-what-the-home-minister-signed-off-on-before-cellebrite/ | pages/iff_your_cloud.txt (line 65) | 2026-11-11 |
| Court cases | Indian Kanoon, exact phrase "Pelorus Technologies": "No matching" results | https://indiankanoon.org/search/?formInput=%22Pelorus%20Technologies%22 | pages/ik_Pelorus_Technologies_.html | 2026-12-11 |

---

## 2. Nextechno Gen Private Limited (Delhi / Noida)

| Fact | Exact quote | URL | Saved file | Date |
|---|---|---|---|---|
| NIA award | "Five bidders participated, and GeM now shows the contract awarded to Nextechno Gen Private Limited for ₹4,97,99,515, which is ₹15,485 below the estimate." | https://internetfreedom.in/the-home-minister-signed-off-on-it-who-is-cracking-indias-phones-and-whose-phones-have-they-cracked/ | pages/iff_who_is_cracking.txt | 2026-11-07 |
| Claims Cellebrite (and mh Service, the reported Oxygen India distributor) as partners | "We partner with leading security and forensic product and solution providers to enable Security as a Service (SECaaS) & Digital Forensics Services (DFS) / Cellebrite / mh Service GmbH / Zimperium" | https://www.nextechnogen.com/ | pages/nextechnogen_home.txt | fetched 2026-12-11 |
| Products listed | Menu lists "Cellebrite Premium", "Cellebrite UFED", "Cellebrite Responder", "Cellebrite Pathfinder", "Magnet Axiom", "Magnet DVR Examiner", "Cellebrite Digital Collector", "Cellebrite Inspector", "Cellebrite Cloud Analyzer" | same | same | same |
| Unlock capability marketed | "lawful methods such as passcode brute-force, After-First-Unlock (AFU], and passcode bypass." | https://nextechnogen.com/digital-forensics-mobile-forensics.php | pages/nextechnogen_mobile_forensics.txt | fetched 2026-12-11 |
| Named government customers (logo file names under the heading "Our Clients via Direct Relationship and Partnership") | Logo files include: "Enforcement-directorate.jpg", "Indian Army.png", "Indian Air Force.png", "Defence Research and Development Organisation.png", "Directorate of revenue Intelligence.png", "Income Tax Department.png", "FSL Delhi.jpg", "Kolkata Police Force.png", "West Bengal Police.png", "Criminal_Investigation_Department,_West_Bengal_Logo.jpg", "Kerala Police.png", "Bihar Police.png", "Bihar State Forensic Science.png", "Gujarat Police.png", "Punjab Police.png", "J&K Police.png", "Assam Police C.I.D..png", "Uttarakhand Police.png", "rpf-logo.jpg", "National Forensic  sciences University.png", "Nepal Police.png", "Maldives Police Service.png", "Anti-Corruption  commission of bhutan.png" | https://www.nextechnogen.com/ | pages/nextechnogen_home.html (img src) | fetched 2026-12-11 |
| Corporate history | "Nextech is a group of companies established in 2013 in North America Under the name Nextech Gen Limited. Expanded its services and operations under Nextechno Gen Private Limited in India in the year 2016." | same | pages/nextechnogen_home.txt | same |
| Tools supplied to LEAs | "value-added services to the law enforcement agencies and other government departments … Cellebrite UFED 4PC, Touch 2, Forensic Falcon, Cellebrite Digital Collector, Cellebrite Inspector, TD2U/Tx1, Exterro FTK…" | https://nextechnogen.com/aboutus.php | pages/nextechnogen_aboutus.txt | same |
| Business addresses | "Registered Office / Plot No 73 First Floor / Patparganj Industrial Area, Delhi, / New Delhi 110092 … Corporate Office / Plot No 48, Block - E / Sector 63, Noida / Uttar Pradesh 201301"; also "915-7805 Bayview Ave, Thornhill, Ontario … CANADA" | https://www.nextechnogen.com/ | pages/nextechnogen_home.txt (lines ~640-660) | same |
| The Hindu (2024): ED listed as client; Cellebrite on its site | Search snippet only (PressReader returned 403): headline "Digital forensics firm with iPhone-cracking technology lists ED as one of its clients". The snippet says the firm lists the ED, Indian Army, Bihar/Kerala/Kolkata police and Delhi FSL as clients, and that Nextechno Gen and the ED did not respond. | https://www.pressreader.com/india/the-hindu-international-9BN2/20240410/281904483206798 | not saved | 2024-04-10 |
| Court cases | Indian Kanoon "Nextechno Gen": "No matching" | indiankanoon.org | pages/ik_Nextechno_Gen_.html | 2026-12-11 |

---

## 3. Lab Systems (India) Pvt Ltd (Mumbai)

| Fact | Exact quote | URL | Saved file | Date |
|---|---|---|---|---|
| Claims Magnet distributorship | "Authorized distributors of EnCase, Magnet, and other global tools." | https://labsystems.co.in/about.html | pages/labsystems_about.txt | fetched 2026-12-11 |
| History | "Became the authorized distributors for Guidance Software (EnCase)…"; "Since 1989 · Digital Forensics & Cybersecurity Experts" | same | same | same |
| Cellebrite product used | "At Lab Systems, we empower investigations with the industry-leading UFED 4PC technology." / "Powered by UFED 4PC" | https://labsystems.co.in/product-mobile-forensic.html | pages/labsystems_mobile_forensic.txt | same |
| Other lines (surveillance) | Menu: "Telecom Solution (Signum)", "Social Media (Penlink)", "Surveillance Tool", "Facial Recognition", "IPSOTEK" | https://labsystems.co.in/ | pages/labsystems_home.txt | same |
| Business addresses | "328, Mastermind IV, Royal Palms, Survey No.169, Aarey Milk Colony, Goregaon (East), Mumbai 400065"; "Unit no 16, Building No 2, Sector III, Millennium Business Park (MBP) Mahape, Navi Mumbai 400710" | https://labsystems.co.in/contact.html | pages/labsystems_contact.txt | same |
| Controversy: Dileep phones (Kerala actor-assault case) | Kerala HC: "the circumstances by which the aforesaid phones were entrusted to M/s. Lab Systems India Pvt. Ltd. for restoration of certain data was also explained." | https://indiankanoon.org/docfragment/138869485/ (P. Gopalakrishnan @ Dileep vs State of Kerala, 19 Apr 2022) | pages/ik_frag/138869485.txt | 2022-04-19 |
| 2022 police allegation | "The Crime Branch on Wednesday collected the statement of Yogendra Yadav, the head of the private lab in Mumbai which was engaged for removing data from Dileep's cellphones." | https://www.onmanorama.com/news/kerala/2022/03/09/dileep-lab-owner-remove-data-files-from-phones--payment.html | pages/onmanorama_dileep_lab_2022-03-09.txt | 2022-03-09 |
| 2025 trial verdict rejects the allegation | "The prosecution had argued that Dileep's lawyers travelled to Lab Systems India Pvt Ltd in Mumbai to destroy evidence on the phones. The court found that the evidence proved the exact opposite." / "The Lab Director testified that the lawyers never requested any data deletion and that no manipulation took place." | https://www.onmanorama.com/news/kerala/2025/12/13/actress-assault-case-how-court-acquitted-dileep-judgement-reveals-what-happened.amp.html | pages/onmanorama_dileep_verdict_2025-12-13.txt | 2025-12-13 |

---

## 4. Themis Forensics Private Limited (Delhi)

| Fact | Exact quote | URL | Saved file | Date |
|---|---|---|---|---|
| Single-vendor MSAB XRY Pro bid, FSL Rohini | "Themis Forensics Private Limited was the only seller permitted to participate." | https://internetfreedom.in/your-cloud-…-before-cellebrite/ | pages/iff_your_cloud.txt (line 59) | 2026-11-11 |
| MSAB authorisation letter | "MSAB's letter of 28 July 2026, states that Themis Forensics "is authorized to sell our software license for all our products including XRY Pro". It does not say that Themis is the only authorised seller." | same | line 65 | same |
| Thin track record | "Its website names no products, partners or clients, and its "Products" and "Services" pages have no listings. The procurement portal records its registration as a seller in 2023. We could find no other award to the company on that portal." | same | line 60 | same |
| Website: Products/Services pages are empty (confirmed) | Products page text consists only of "ACTION / IT'S TIME FOR"; Services page only "BE SECURE / IT'S TIME TO" | https://www.themisforensics.com/products, /services | pages/themis_products.txt, pages/themis_services.txt | fetched 2026-12-11 |
| Business address | "HEADQUARTERS / G-4, Pushkar Enclave Paschim Vihar New Delhi-110087 India" | https://www.themisforensics.com/contact | pages/themis_contact.txt | same |
| Names on About page (no roles given) | "Shubh Garg" … "Dinesh Gaur" | https://www.themisforensics.com/about-us | pages/themis_about-us.txt | same |
| Not on MSAB public partner list | (see §0) | | pages/msab_partners.txt | |
| Court cases | Indian Kanoon "Themis Forensics": "No matching" | | pages/ik_Themis_Forensics_.html | 2026-12-11 |

---

## 5. Cyint Technologies (Raipur; partnership firm)

| Fact | Exact quote | URL | Saved file | Date |
|---|---|---|---|---|
| Listed by MSAB | "Cyint Technologies – INDIA" | https://www.msab.com/about-us/partners/ | pages/msab_partners.txt | live 2026-12-11 |
| Sells Cellebrite, MSAB and Magnet products | "Our product range includes a wide range of Cellebrite UFED, Compelson MobilEdit, Passware Kit Mobile and MSAB XRY."; categories also list "Magnet Witness", "Magnet Forensic" | https://m.indiamart.com/cyint-technologies/mobile-forensics.html | pages/cyint_indiamart_mobile_forensics.txt | fetched 2026-12-11 |
| Interception products and government customers (self-described) | "We provide Global Digital Forensic, Cell Phone/ Mobile device Data Extraction, Communication Intelligence, Signal Intelligence, Voice & Data Interception…" / "providing Products, Services and Training to various Government Organisations, which includes few DOEACC Centres, C-DAC centres and other Organisations, like Law Enforcement & Intelligence Organisation" | https://m.indiamart.com/cyint-technologies/aboutus.html | pages/cyint_indiamart_aboutus.txt | same |
| Business form | "Company CEO V Anand" / "Legal Status of Firm Partnership" | same | same | same |
| DGGI used "Cyint Technology, Delhi" for device forensics | "The electronic devices recovered were sent for forensic analysis by M/s Cyint Technology , Delhi on 1st and 2nd February, 2024" (Sh Shah Mohammad Rana vs Union of India, 2 Apr 2025). My note: the spelling is "Technology" and the city is Delhi, so this may or may not be the Raipur firm. | https://indiankanoon.org/docfragment/76577861/ | pages/ik_frag/76577861.txt | 2025-04-02 |

---

## 6. 4N6 Care Technologies Pvt Ltd

Nothing found. Web searches returned only unrelated "4N6" firms (Italy, Susteen). Indian Kanoon "4N6 Care": no results (pages/ik_4N6_Care_.html). ADF Solutions has a page at adfsolutions.com/partner/4n6, but it could not be fetched (403) and I could not confirm it is the same firm.

## 7. Pyramid Cyber Security & Forensic Pvt Ltd (New Delhi)

| Fact | Exact quote | URL | Saved file | Date |
|---|---|---|---|---|
| Uses Magnet tools (as a user, not a reseller) | "Tools we are using are Forensic Falcon, Access Data FTK, Magnet IEF, WestoneStegohunt etc." | https://pyramidcyber.com (WP REST: /wp/v2/pages) | pages/pyramid_wp_pages.txt | fetched 2026-12-11 |
| Customers (self-described) | "Pyramid helps customers in Government, Law Enforcement, and Enterprises…" | same | same | same |
| Officers listed on site | "Meet the Founders  Alok Gupta  Founder & CEO  Samir Gupta  Co-founder & Director  Arjun Malhotra  Chairman …" | same (About Us, page_id=718) | same | same |
| Ahmedabad Crime Branch forensic workstation | "the DCP, Ahmedabad City Crime Branch has intimated, the Pyramid Cyber Security and Forensic Pvt. Ltd., New Delhi to installation of Forensic Work Station vide letter dated 3rd May, 2018." | https://indiankanoon.org/docfragment/169905884/ (Jaydeep Vrujlal Depani vs State of Gujarat, 27 Jul 2018) | pages/ik_frag/169905884.txt | 2018-07-27 |
| Employee testified for Delhi Police (2012 CCTV imaging) | "PW-12 Sh. Dinesh Gaur deposed that in the year 2012, he was working in Pyramid Cyber Security and Forensic Pvt. Ltd as Forensic Investigator and that his company was helping in forensic investigation in the corporate sector and in the Government agencies like police etc." | https://indiankanoon.org/docfragment/48967291/ (State vs Manoj, 18 Sep 2017) | pages/ik_frag/48967291.txt | 2017-09-18 |
| Corporate forensic audit cited in Bombay HC | "the first forensic audit report by Pyramid Cyber Security was submitted on 16 th December, 2019" | https://indiankanoon.org/docfragment/64484479/ | pages/ik_frag/64484479.txt | 2023-11-01 |
| Note on site | Several pages carry template filler ("This is Photoshop's version of Lorem Ipsum"; testimonials referring to "the Firewl solution"). My note: the site's testimonials should not be treated as real customer statements. | | pages/pyramid_wp_pages.txt | |

## 8. eSec Forte Technologies

| Fact | Exact quote | URL | Saved file | Date |
|---|---|---|---|---|
| Magnet channel partner, India | "India / eSec Forte Technologies" | https://www.magnetforensics.com/partners/ | pages/magnet_partners.txt | live 2026-12-11 |
| Own website | esecforte.com served a Cloudflare challenge ("Just a moment..."). I stopped there and saved nothing. | | | 2026-12-11 |
| Court cases | Indian Kanoon "eSec Forte": "No matching" | | pages/ik_eSec_Forte_.html | |

## 9. Forensic Care Technologies (Delhi)

| Fact | Exact quote | URL | Saved file | Date |
|---|---|---|---|---|
| Named as examining lab in a UP police report (Allahabad HC bail order) | "FORENSIC CARE TECHNOLOG IES A-26, Opp. AnandLok Society Gate No2 Patparganj, MayurVihar Phase-1 Delhi-110091" (Gurdeep Singh vs State of UP, 23 Feb 2024). Individual analysts' names and phone number in the order are deliberately omitted here. | https://indiankanoon.org/docfragment/116632788/ | pages/ik_frag/116632788.txt | 2024-02-23 |
| Website / brands | No website or brand claims were found. | | | |

## 10. TNS Networking Solutions Pvt Ltd

| Fact | Exact quote | URL | Saved file | Date |
|---|---|---|---|---|
| SFIO Cellebrite contract | "Awarded to TNS Networking Solutions Pvt Ltd, contract dated 25 Mar 2026 / ₹21,98,350 in all, of which ₹11,99,780 for Cellebrite" | IFF (who-is-cracking) | pages/iff_who_is_cracking.txt | 2026-11-07 |
| Contract dispute with Delhi Technological University (GeM contract) | "the parties have entered into a Contract dated 25.01.2021 for supply of goods and services for total consideration of Rs. 2.52 Crores. … a sum of Rs. 63,02,500/- is outstanding" (ARB.P. 389/2025, Delhi HC, 21 Jul 2025) | https://indiankanoon.org/doc/44076335/ | pages/ik_frag/doc_44076335.txt | 2025-07-21 |
| Commercial suit against Check Point Software | "CS(COMM) 451/2023 … M/S TNS NETWORKING SOLUTIONS PVT. LTD .....Plaintiff … versus M/S CHECK POINT SOFTWARE TECHNOLOGIES LTD & ORS." (order 19 Nov 2026; listed 05.02.2027) | https://indiankanoon.org/doc/134581962/ | pages/ik_frag/doc_134581962.txt | 2026-11-19 |
| Other litigation | MP HC writ over an NIT (WP 3077/2015, TNS vs Union of India), and a civil suit TNS v. Healthfore Technologies (CS SCJ 669/18) | https://indiankanoon.org/docfragment/195978245/, /102998038/ | pages/ik_frag/195978245.txt, 102998038.txt | 2015; 2022 |
| Website / brand claims | Not found | | | |

## 11. Alibi Global Pvt Ltd (Thiruvananthapuram)

| Fact | Exact quote | URL | Saved file | Date |
|---|---|---|---|---|
| Kerala Cellebrite facility-management award | "Home Department, Kerala / Facility management service with Cellebrite Inseyets mobile extraction / 16 Jul 2026 / Awarded to Alibi Global Pvt Ltd / ₹99,99,910" | IFF | pages/iff_who_is_cracking.txt | 2026-11-07 |
| IFF inference | "Kerala's purchase is framed as a facility management service, which suggests that the extractions there may be carried out by a private contractor's staff rather than by police officers." | same | line 107 | same |
| Government customers (as reported) | "providing training and support to the law enforcement agencies, including Kerala police, Tamil Nadu police, National Crime Records Bureau, Indian Computer Emergency Response Team, Andaman & Nicobar police, Centre for Development of Advanced Computing" | https://www.siliconindia.com/news/startups/startup-gains-nabl-accreditation-nid-219654-cid-19.html | pages/siliconindia_alibi_nabl.txt | c. Aug 2022 (undated page; YourStory URL for the same news is 2022/08) |
| Officers | "Alibi's chairman and MD Gandhimathi Balan…"; "Alibi founder director Sowmya Balan…" | same | same | same |
| Ex-FSL official on team | Search snippet only (YourStory company page 403): "Dr. Sunil SP (Director Operations) … formerly a Joint Director of the Kerala State Forensic Science Lab". Unverified; worth checking. | https://yourstory.com/companies/alibi | not saved | |
| Own website | alibiglobal.com served a Cloudflare challenge. Stopped there. | | | |

## 12. 3rd Eye Techno Solutions Pvt Ltd (New Delhi)

| Fact | Exact quote | URL | Saved file | Date |
|---|---|---|---|---|
| Delhi Police Crime Branch award | "GeM now shows that tender awarded to 3rd Eye Techno Solutions Private Limited for ₹4,98,04,850, although the award record does not list the brands supplied." | IFF | pages/iff_who_is_cracking.txt (line 108); also iff_your_cloud.txt line 31 ("about nineteen per cent above the estimate") | 2026-11 |
| Magnet channel partner, India | "India / 3rd Eye Techno Solutions Pvt. Ltd." | https://www.magnetforensics.com/partners/ | pages/magnet_partners.txt | live 2026-12-11 |
| Sold MSAB, Cellebrite and Oxygen tools to NCFL (The Wire, citing NCFL equipment compendium) | "sold to the National Cyber Forensic Lab by a third-party distributor named 3rd Eye Techno Solutions." | https://m.thewire.in/article/government/delhi-police-ai-companies | pages/thewire_delhi_police_ai_companies_WEBFETCH_NOTES.md | 2025-07-03 |
| Sells Oxygen | IndiaMART category "Spy Software / 1 product available Oxygen Forensic Detective" | https://m.indiamart.com/3rd-eye-technosolution/profile.html | pages/3rdeye_indiamart_profile.txt | fetched 2026-12-11 |
| Named clients (self-described) | "Our Clientele / CBI / Delhi Police / Odisha police / Mahrashtra police / Madhaya pardesh police / Deloitte / Infosys / Pwc / Kpmg" | same | same | same |
| MoU with NIELIT; MD named | "The MoU was signed and exchanged on January 29, 2026, between Dr. Madan Mohan Tripathi, Director General of NIELIT, and Neeraj Kumar, Managing Director of 3rd Eye Techno Solutions." | https://theprint.in/ani-press-releases/3rd-eye-techno-solutions-partners-with-nielit-to-advance-digital-forensics-and-technology-innovation/2854775 | pages/theprint_3rdeye_nielit.txt | 2026-02-14 |
| Court cases | Indian Kanoon: "No matching" | | pages/ik_3rd_Eye_Techno_Solutions_.html | |

## 13. Bhavi Commtech

Search snippet only. ADF Solutions partner page https://www.adfsolutions.com/partner/bhavi-commtech-cyber-forensics returned 403, so nothing was saved. The snippet describes a digital forensics and training firm with operations in "New Delhi, Noida, Mumbai, and Kolkata", offering computer forensic, mobile forensic, e-discovery, audio-video forensics and CDR solutions. No Cellebrite, MSAB, Oxygen or Magnet claim was found. Indian Kanoon: no matches (pages/ik_Bhavi_Commtech_.html).

## 14. HGM Technologies, Cyphy Tech Security, Reach Spire

- **HGM Technologies and Reach Spire:** nothing found on the open web. Indian Kanoon returned no matches.
- **Cyphy Tech Security:** search snippet only. Binalyze announced a DFIR partnership with "Cyphy Tech Security", naming "Dipak Dugad" as CEO and Director and describing work for "government bodies and private agencies". The Binalyze URL now redirects to binalyze.ai, so nothing was saved. No Cellebrite, MSAB, Oxygen or Magnet claim was found. Indian Kanoon: no matches.

## 15. Krypton Systems (Kolkata; proprietorship; business-level only)

| Fact | Exact quote | URL | Saved file | Date |
|---|---|---|---|---|
| What it sells | "Formed in 1995, Krypton Systems is one of the leading houses dealing in Desktop Computers, Servers, Laptops, and Computer Peripherals… Apart from Computer items, we are also dealing with Forensic Software & Hardware , Training Simulators , and Equipments for the Law & Enforcement department." | https://m.indiamart.com/krypton-systems-kolkata/ | pages/krypton_indiamart.txt | fetched 2026-12-11 |
| Form | "Legal Status of Firm Proprietorship" | same | same | same |
| Brands / court cases | No brand claims. Indian Kanoon: no matches. | | pages/ik_Krypton_Systems_.html | |

---

## Brand partnerships summary

| Company | Cellebrite | MSAB (XRY) | Oxygen | Magnet (Axiom) |
|---|---|---|---|---|
| Pelorus | **Claimed by company** (2022 release); **Cellebrite named it "channel partner"** (Milipol India 2025 page, now 404; snippet and The Wire quote); Maharashtra GR shows 80+2 UFED supply (₹17.86 cr) | **Listed on MSAB partner page**; called MSAB "national distributor" (The Wire) | – | – |
| Nextechno Gen | **Claimed partner** on own site; NIA Cellebrite Premium award; corporate office at the same Noida plot as Cellebrite India (see Connections) | – | Lists "mh Service GmbH" as partner. My note: mh Service was announced as Oxygen's India distributor; this is not a direct Oxygen claim. | Lists Magnet Axiom and DVR Examiner as products (no partner claim) |
| Lab Systems (India) | Uses "UFED 4PC" in its services | – | – | **Claims "Authorized distributors of … Magnet"** (own site; not on Magnet's public list) |
| Themis Forensics | – | **MSAB authorisation letter 28 Jul 2026** (per IFF); not on MSAB public list | – | – |
| Cyint Technologies | Sells "Cellebrite UFED" (IndiaMART) | **Listed on MSAB partner page**; sells "MSAB XRY" | – | Sells "Magnet Witness/Magnet Forensic" |
| 3rd Eye Techno | Sold Cellebrite to NCFL (The Wire, 2019-20) | Sold MSAB to NCFL (The Wire) | Sold Oxygen to NCFL (The Wire); sells Oxygen Forensic Detective (IndiaMART) | **Listed on Magnet channel-partner page** |
| eSec Forte | – | – | – | **Listed on Magnet channel-partner page** |
| Pyramid | – | – | – | Uses Magnet IEF (user) |
| TNS Networking | Supplied Cellebrite to SFIO (contract) | – | – | – |
| Alibi Global | Kerala Cellebrite Inseyets facility management (award) | – | – | – |
| Others (4N6 Care, Forensic Care, Bhavi, HGM, Cyphy, Reach Spire, Krypton) | none found | none found | none found | none found |

---

## Connections

1. **Nextechno Gen and Cellebrite India share an address.**
   - Nextechno Gen's website gives its "Corporate Office" as "Plot No 48, Block - E / Sector 63, Noida / Uttar Pradesh 201301" (pages/nextechnogen_home.txt).
   - Cellebrite's contact page gives "Cellebrite Digital Intelligence Solutions Pvt Ltd / E-48, Sector 63, Noida … 201301" (pages/cellebrite_contact.txt).
   - My note: "Plot No 48, Block E, Sector 63" and "E-48, Sector 63" appear to be the same plot. This could be a shared or co-located building, or one firm renting from the other. It needs checking against registry and GST records, which the other agent covers.
   - It matters because Nextechno Gen won the ₹4.98 crore NIA Cellebrite Premium contract.
2. **Pelorus vs Themis on MSAB.** Pelorus is on MSAB's public partner list and was called MSAB's "national distributor" by The Wire. Yet the FSL Rohini XRY Pro single-vendor bid admitted only Themis, which MSAB does not list publicly. IFF notes the bid papers "do not explain the restriction to Themis."
3. **"Dinesh Gaur" appears at both Pyramid and Themis.**
   - A 2017 Delhi court judgment records "Sh. Dinesh Gaur" as a Pyramid Cyber Security "Forensic Investigator" in 2012 (pages/ik_frag/48967291.txt).
   - Themis Forensics' About page shows the name "Dinesh Gaur" (pages/themis_about-us.txt).
   - My note: same name only. Nothing shows it is the same person or what his role at Themis is. Verify before use.
4. **Magnet's Indian channel partners** are 3rd Eye and eSec Forte, both Kolkata/NIA-round bidders on the tender list given to me. Lab Systems claims to be an authorised Magnet distributor but is not on Magnet's public list.
5. **Oxygen chain.**
   - mh Service GmbH was reportedly made Oxygen's India distributor (snippet only).
   - Nextechno Gen lists mh Service GmbH as a partner.
   - MSAB's partner list also includes "MH Service" (no country given; pages/msab_partners.txt).
   - The Wire says 3rd Eye supplied Oxygen to NCFL.
6. **Patparganj, Delhi (my note: probably not a link).** Forensic Care Technologies' address in the UP police report is "Patparganj, MayurVihar Phase-1 Delhi-110091". Nextechno Gen's registered office is "Patparganj Industrial Area … 110092". These are different addresses and PIN codes; I found nothing that links the two firms.
7. **Phone numbers.** No shared business phone numbers were found across the company websites I saved.

---

## Not obtained / limits

- **Blocked sites (stopped there, nothing saved):** web.archive.org and archive.ph (connection reset, so no archived Oxygen reseller pages or Cellebrite Milipol page); adfsolutions.com (403; partner pages for Pelorus, Bhavi, 3rd Eye, 4n6); esecforte.com and alibiglobal.com (Cloudflare "Just a moment..."); yourstory.com and easternherald.com (Cloudflare); cybersectools.com (Vercel checkpoint); pressreader.com (403; The Hindu 10 Apr 2024 Nextechno article); business-standard.com (403).
- **Unreachable:** pelorusindia.com (proxy 502), so no Pelorus own-site page was saved. Pelorus facts come from press releases, MSAB, a Maharashtra GR and The Wire.
- **The Wire (July 2025)** is JS-rendered. Quotes come via WebFetch, which limits each excerpt to about 125 characters. A fuller copy should be saved manually.
- **Debarment:** No GeM, CPPP or state debarment list was successfully checked. The MoD debarred-firms PDF downloaded empty. One web search for "debarred/blacklisted" with the main names found nothing, which is not proof of absence.
- **Kerala Police order PDFs** (keralapolice.gov.in/storage/orders/iaps/…) returned 404.
- **Not found at all:** 4N6 Care Technologies, HGM Technologies and Reach Spire have no identifiable web presence. Forensic Care Technologies, TNS Networking and Krypton Systems have no website or brand claims.
- **Not researched (not in assigned list):** K.S. Enterprise and TIHOTS.
- **Indian Kanoon:** phrase search is fuzzy, so many hits for "Lab Systems (India)" and "Cyint Technologies" were unrelated and are ignored. Only the fragments cited above were checked.
- **Kolkata tenders:** No public news or award notice for Kolkata NIT-150/2023 or NIT-413/2025 was found on the open web. The figures in the task brief remain unverified by this agent.
