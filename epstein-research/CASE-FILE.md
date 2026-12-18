# Jeffrey Epstein and Israel — working case file

**Hypothesis under test:** Epstein operated as an access agent / intelligence broker for Israel, and the trafficking network doubled as a leverage ("honeypot") operation.

**Status:** working draft v5, 18 December 2026 (adds §5b Jabor Y. identified). Built from the DOJ Epstein Files Transparency Act (EFTA) corpus (1.43M documents / 2.9M pages, re-OCR'd Nov 2026), the House Oversight estate release, court records, and press. Every claim carries an evidence grade. Document IDs link to the page images at `https://epstein-data.com/<ID>`.

**How to read the grades**

| Grade | Meaning |
|---|---|
| **A** | Primary document in the DOJ/House release or a court record, read directly. |
| **B** | Reporting by an outlet that cites documents, or an on-record admission by the person concerned. |
| **C** | A single interested witness (Hoffenberg, Ben-Menashe, an anonymous FBI source) with no documentary corroboration. |
| **D** | Circulating claim with no support found in the record. |

Only A and B items should run as fact. C items run as "X alleged, uncorroborated." D items are listed so you know they've been checked and should not be repeated.

---

## 1. Bottom line

What the record supports as **fact (A/B)**:

1. Epstein cultivated, housed, financed and did business with Ehud Barak for at least sixteen years (2003–2019): Wexner Foundation payments to Barak that Epstein signed off on (2004–06), Barak's repeated stays in Epstein-controlled apartments, a 2014–15 co-investment in the Israeli homeland-security startup Reporty/Carbyne, and Israeli government security staff controlling access to "Ehud's apartment" at Epstein's East 66th Street building from 2016 to 2019.
2. Barak's longtime aide Yoni Koren, a career Israeli defence-intelligence officer, lived in Epstein's apartments for weeks at a time from 2013 to 2019, and Barak sent Epstein wire details for a Citibank account in Koren's name in 2015.
3. An FBI-interviewed witness (James Hatt, Nov 2020) states that Robert Maxwell directed his son Kevin to Epstein in New York in 1988–90, that Epstein held and moved Maxwell family money after Robert's death, and that in 1993–94 Loutchansky/Nordex funds for a Latvian privatisation moved "through the EPSTEIN network" with Ghislaine as courier. Single witness, FBI-recorded, uncorroborated in the file, but specific and checkable (§4b).
4. Epstein held a 1980s Austrian passport carrying the real identity of a living Austrian citizen (Marius Robert Fortelni, b. 1954, "residence: Dammam, Saudi Arabia") with his own photo, stamped for France, Spain, the UK and Saudi Arabia.
5. Two FBI confidential-source reports (Oct 2020; Dec 2021, the latter marked SECRET//NOFORN) record sources alleging Epstein was a "co-opted Mossad agent" "trained as a spy" under Barak, and "running an Israeli state-sponsored technology collection and extortion operation." The FBI recorded these; it did not corroborate them.
5. Epstein trafficked girls to powerful men and traded on what he knew about them (his conviction, Maxwell's conviction, the Giuffre filings, his own 2011 "dog that hasn't barked" email about Trump).

What the record **does not** support as fact:

- That any Israeli service tasked, paid or directed Epstein. No document shows it. Every assertion of it is grade C.
- That the 1980s arms-trade story (Khashoggi, Leese, Al-Yamamah, Norinco, Iran-Contra) involved Epstein. It rests entirely on Steven Hoffenberg and Ari Ben-Menashe. The DOJ corpus contains **zero** primary documents connecting Epstein to any of it (see §9).
- That the files were purged of a 1980–2003 block. The viral chart was a Gemini hallucination that its own author retracted (see §3). Pre-2002 material is thin because Epstein's email accounts start in 2000–2002, not because a block was removed; separately, CBS has shown tens of thousands of *financial* pages and large runs of emails were removed, with no year pattern established.

The honest formulation the file supports: **"Epstein built a financial and personal patronage relationship with a former Israeli prime minister and an Israeli intelligence officer, housed them under Israeli government security, co-invested with them in Israeli defence technology, and was described by FBI sources as an Israeli asset. No document shows who, if anyone, he worked for."**

---

## 2. Searching the files yourself

The DOJ site (justice.gov/epstein) sits behind an Akamai bot-check, so scripts can't hit it; a browser can. For scripted or bulk work:

**Full-text search, no key, no download — epstein-data.com API** (what this file was built with):

```
GET https://epstein-data.com/api/corpus/search?q=Koren&limit=25     # keyword, boolean OK
GET https://epstein-data.com/api/corpus/count?q=Yamamah               # how many docs/pages
GET https://epstein-data.com/api/corpus/document/EFTA00090314         # full OCR text, all pages
GET https://epstein-data.com/api/corpus/emails?q=Barak&date_from=2014-01-01&date_to=2015-12-31
GET https://epstein-data.com/api/corpus/flights/person/Ehud%20Barak   # 15,264-flight index with provenance
GET https://epstein-data.com/api/corpus/semantic?q=...                # meaning search
```
`query.py` in this folder wraps these (`python3 -I query.py count Leese`, `search "Koren Barak" 25`, `doc EFTA00331291`). The site also exposes Datasette SQL over its tables (`/email_metadata.json?sql=...`), which is how the per-year counts in §3 were produced. Corpus is OCR text: always open the page image before quoting.

**Other searchable mirrors:** jmail.world (Gmail-style view of the emails), epstein-files.org (Sifter: semantic search over House docs), epsteinexposed.com (blocks scripts; fine in a browser).

**Bulk download (if you want local copies):** DOJ zips `https://www.justice.gov/epstein/files/DataSet%20N.zip` (N = 1–12; DS9 ~181 GB and incomplete at source, DS10 ~79 GB, DS11 ~26 GB); community torrents and Internet Archive mirrors indexed at `github.com/fesp21/epstein-files` (archive.org items: `jeffrey-epstein-files-archive` 147 GB, `epstein_library_transparency_act_hr_4405_dataset11_202602` 27 GB, `data-set-1` DS1–7 3.2 GB, `hr4405B` DS5–8 11 GB). Pre-OCR'd text as Parquet: `huggingface.co/datasets/kabasshouse/epstein-data` (1.43M docs, all 12 datasets). The full set is too large for most laptops; pull individual datasets or use the API.

---

## 3. The "1980–2003 gap" graphic — fact-check

**The claim.** A chart headed "25,000 Epstein Files Missing Serial Numbers from 1999–2001" circulated on X/Instagram/TikTok in Feb 2026 as a "forensic audit." Variants extend the gap to 1980–2003.

**Origin.** Reddit user u/4gnomad, ~14 Feb 2026, built with Google Gemini given a "forensic data auditor" prompt. Gemini claimed access to DOJ manifests it did not have. The author later edited the post: *"This information is like a stool with two imaginary legs… [Gemini] literally just made up this scenario and then defended it."* The only part the author stood by: *"that the emails begin in late 2001/2002."* (Fact-check: helloitsmia.substack.com, 27 Feb 2026.)

**Why the method fails.** EFTA numbers are page stamps, not file IDs. A 128-page PDF consumes 128 consecutive numbers, so gaps between *file* start-numbers are not missing files. The GitHub gap analysis that first flagged an 86% "empty" EFTA range later retracted it on page-level recount (rhowardstone/Epstein-research, 12 Feb 2026 correction).

**What the email record actually looks like** (grade A; computed from the corpus email-metadata table, 1.87M dated email records):

| Year | Dated emails | Year | Dated emails |
|---|---|---|---|
| 1995 | 1 | 2008 | 5,452 |
| 1996 | 7 | 2009 | 62,845 |
| 1997 | 7 | 2010 | 130,501 |
| 1998 | 4 | 2011 | 212,236 |
| 1999 | 11 | 2012 | 242,929 |
| 2000 | 13 | 2013 | 226,620 |
| 2001 | 890 | 2014 | 206,238 |
| 2002 | 2,060 | 2015 | 193,421 |
| 2003 | 1,451 | 2016 | 192,986 |
| 2004 | 1,788 | 2017 | 220,971 |
| 2005 | 211 | 2018 | 209,186 |
| 2006 | 369 | 2019 | 86,062 |
| 2007 | 2,218 | 2020–24 | 33,278 (FBI/DOJ internal) |

Reading: the series starts in March 2001 (58 emails), not 2002, and the early emails are overwhelmingly Ghislaine Maxwell's account and Epstein's `littlestjeff@yahoo.com` (account created 6 Feb 2000 per Yahoo subscriber records, EFTA00152148). The 2005–06 trough coincides with the Palm Beach investigation. The explosion from 2009 is `jeevacation@gmail.com`, created at the time of his jail term. There is no pre-2001 email because Epstein did not keep email the DOJ obtained before then; `jeeproject@yahoo.com` (~20,000 messages, leaked and archived by DDoSecrets) appears in the corpus only as headers in other people's mail.

**Gaps that are real** (grade B, CBS News analyses 19 Jun and 28 Oct 2026):
- Financial records: "in tens of thousands of instances the main EFTA number advances by one but the other Bates numbers advance by two or more," i.e. pages removed after DOJ obtained them; 66 of ~4,500 check images missing. Former US Attorney Barbara McQuade: "Financial records were not a permissible category for removal."
- Email series (R1 numbering): gaps summing to ~1.2M page numbers, whole threads removed, jumps "by days, months and years"; no year pattern.
- Entire categories absent: Towers Financial (1990s DOJ investigation naming Epstein), DEA money-laundering task-force supporting files (2015), Signal messages, MCC video, three FBI 302s of accusers about Trump; >70% of the Maxwell-case index could not be located.
- Three documents reference classified material held back ("Epstein Transparency Project – Classified Material"; "CDs with classified materials (x2)"), while DOJ states nothing is withheld on national-security grounds.

**Use this instead of the graphic:** "Epstein's email record in the files begins in 2001; the decades before exist only in third-party records, and the DOJ's own numbering shows tens of thousands of financial pages and large runs of email were removed, with no explanation per page as the Act requires."

---

## 4. Before 2003: what exists and what doesn't

| Date | Event | Grade | Source |
|---|---|---|---|
| 1974–76 | Teaches at Dalton School, NYC. Headmaster Donald Barr left in 1974; whether Barr hired him is unresolved (Blanche asked Maxwell about Barr in July 2025; she had never heard of him, EFTA02846680 p.191). | B | NPR 2019; DOJ transcript |
| 1976–81 | Bear Stearns via Alan Greenberg; limited partner by 1980; leaves 1981. | B | NY Mag 2002; Rockefeller Univ. release |
| c.1981 | Intercontinental Assets Group; later J. Epstein & Co. (1988). Pitches "tax avoidance" with John Stanley Pottinger (NYT). Pottinger had been attorney to Iranian banker Cyrus Hashemi, surveilled by FBI 1980 and named in Hashemi's 1984 arms-export indictment. | B | NYT; CIA reading-room file; WaPo 1984 |
| 1982 May 21 | Austrian passport **N 0376775 issued by the Bundespolizeidirektion Wien** in the name **Marius Robert Fortelni, b. 30 Jul 1954 Vienna, "Manager," residence Dammam, Saudi Arabia**, Epstein's photo; valid to 21 May 1987. **25 May 1982**: Royal Saudi Consulate Vienna stamps a single-entry business visa (one month, "employment not permitted") sponsored by a Saudi trading firm. Stamps run 27 May 1982–Oct 1983 (Dhahran entry c. 29 May, exit c. 16 Jun 1982; Paris ×15, Nice, Málaga, Heathrow); nothing after Oct 1983. FBI 2019: "the same information… is attributed to an Austrian citizen in Sentinel and DIVS records." AUSA, 15 Jul 2019: "a Marius Fortelni, originally from Austria, currently living in Southampton, NY… resided for a time in Saudi Arabia… try to contact him." Agent: "I will give him a call tomorrow." **No record of that call or any interview exists in the release.** Defence gave two accounts in 48 hours: "acquired… in the 1980s" for hijack protection (16 Jul), then "given… by a friend" and "never used" (18 Jul). Austria: Foreign Ministry (4377/AB, 10 Apr 2026) found "no indication" any Austrian embassy ever inquired, despite the SDNY email of 22 Jul 2019 saying "The Austrian Embassy has just contacted me"; no contact with Fortelni; Justice Ministry: prosecutors opened a forgery case, closed on Epstein's death. | **A** | EFTA00021627 (pp.1–8), EFTA00258505, EFTA01656330, EFTA00025539, EFTA00016759, EFTA00014478; parlament.gv.at 4877/J, 4377/AB |
| 1983–85 (claimed) | Hoffenberg: Epstein "trained" by Douglas Leese in arms smuggling, shell companies, money laundering; involved in Norinco sales to Iran "in parallel" with Iran-Contra; Leese introduced him to Adnan Khashoggi. Epstein denied knowing Leese (to Vicky Ward, 2002). | **C** | Hoffenberg statements; Iran Intl 4 Feb 2026 |
| 1985 Jul | Hamburg meeting (Hashemi, Khashoggi, Peres) that set up the Israel–Iran arms channel. Epstein is not placed there by any source. | A (meeting) / D (Epstein) | WaPo 1987 |
| 1986 | Meets Les Wexner (Wexner: "introduced in the mid-1980s"). | B | Wexner deposition Feb 2026; Al Jazeera |
| 1987–93 | Paid $25,000/month by Hoffenberg's Towers Financial; $2M loan; leaves before the $475M Ponzi collapse; never charged. Hoffenberg later alleged Epstein hid $100M offshore and cooperated against him. DOJ's Towers investigation file is **not** in the release. | B | Hoffenberg plea record; CBS Jun 2026 |
| 1988 (claimed) | Robert Maxwell introduces Ghislaine to Epstein and funds him. Ghislaine under oath (2016) and to DOJ (2025): met him in 1991 through a mutual friend; "My father never knew him." | **C** | Hoffenberg; Maxwell depositions |
| 1991 Jul | Wexner grants full power of attorney; Epstein trustee of Wexner Foundation (1992–2007) and president of Wexner Investment Co. Wexner and Charles Bronfman found the Mega Group ("Study Group"). | A/B | NYT 1991; Al Jazeera; Wikipedia |
| 1991 Nov | Robert Maxwell dies off his yacht. Ben-Menashe's 1992 memoir: Barak arranged for Maxwell to launder Iran arms profits. | C | Ben-Menashe |
| 1991–94 | Ghislaine Maxwell on ~200 Epstein flights incl. Columbus (Wexner). | B | Flight index (dleerdefi/epsteinexposed) |
| 1992 | Leases 34 E 69th St, the former residence of Iran's consul-general seized in 1980, from the State Dept; later sued for subletting it. | B | Iran Intl |
| 1992 Nov | Mar-a-Lago party with Trump (NBC footage). | B | Time timeline |
| 1993–98 | Trump on Epstein's plane 9 times (PBI↔TEB/DCA/EWR); once in 1993 the only two passengers. | B | Flight index; AP |
| 1996 | Moves firm to USVI. | B | |
| 1998 | Takes 9 E 71st St from Wexner via $10M note and guaranty. | A | DOJ records, Al Jazeera |
| 1999–2003 (claimed, **refuted**) | The epsteinexposed.com flight index lists "Ehud Barak" with Epstein and Maxwell on 2 Oct 1999 TEB→PBI, 22 Oct 1999 PBI→STT, 28 Oct 1999 STT→PBI, 20 Nov 2000 PBI→TEB, 8 May 2002, 8 Dec 2003. Checked against pilot David Rodgers' signed logbook for N908JE (Giuffre-case exhibit): **no flights exist on 2, 22 or 28 Oct 1999 or 20 Nov 2000**; the aircraft flew TEB→PBI 21 Oct, PBI→TEB 27 Oct, TEB→PBI 29 Oct 1999 ("JE, GM, ET, Claire Hazel") and PBI→BED→TEB 19 Nov 2000; no St Thomas leg between 18 Oct and 22 Nov 1999; "Barak" appears nowhere in the 100-page log. The aggregator's entries are phantom records. Do not use. | **D** | Rodgers logbook (archive.org EpsteinFlightLogsLolitaExpress), pp.30–31, 2000 section |
| 2000 Feb 6 | `littlestjeff@yahoo.com` created (Yahoo subscriber record). | A | EFTA00152148 |
| 2000 | Giuffre (then 16) recruited by Maxwell from the Mar-a-Lago spa; Epstein's driver testified to seeing it. | A | EFTA02840124 p.163–165 |
| 2001 | Epstein transfers ~$9M to the Wexner Foundation (per Zadok, below). | C | EFTA01249854 |
| 2002 Apr | Maxwell forwards Epstein "situation in Israel…MUST READ". Oct 2002 Melania's "Love, Melania" note to Maxwell. | A | EFTA02334436; EFTA00579769 |
| 2002 Nov | Trump: "I've known Jeff for fifteen years. Terrific guy." | B | NY Mag |
| 2002 Dec | Nicholas Leese emailing Epstein/Maxwell; Julian Leese visits NY 2013; Leese granddaughter's godfather; Nick Leese letter in 2003 birthday book. | A | EFTA00580219, EFTA00388568; Drop Site |

### 4a. The passport, page by page (FBI evidence photos EFTA00021627 pp.1–8 and EFTA00258505 pp.1–19)

**Data page (p.2–3).** Reisepass Republik Österreich **N 0376775**. FORTELNI, Marius Robert, born 30 Juli 1954 Wien, Beruf "Manager", Wohnort "Dammam / Saudi Arabien", 1.84 m, brown eyes. Epstein's photograph, bearer's signature. Page 4: valid for all countries, expires 21 Mai 1987; issued Bundespolizeidirektion Wien, 21 Mai 1982, signed Dr. Mikuskovics, Oberkommissär; 100-Schilling fee stamp. Renewal boxes blank.

**Inside front cover (EFTA00258506).** Boxed stamp: **"Gilt nur in Verbindung mit dem Reisepaß Serie R Nr. 073[3]849"** ("valid only in conjunction with passport series R no. 073x849"), round seal Bundespolizeidirektion Wien, dated **12 Jan 1987**, signed Dr. Nowak. This is the Austrian second-passport ("Zweitpass") endorsement: it is applied when a holder is issued a new passport and the old one is kept alive alongside it. So on 12 January 1987, five years after issue and four months before expiry, this document was physically presented to the Vienna police and linked to a new R-series Austrian passport. Only an Austrian citizen can hold the R-series passport, so R 073x849 is almost certainly Fortelni's own. Two readings, both bad for the "friend gave it to him" story: either the photo had already been swapped and a Vienna police officer endorsed a passport carrying Epstein's face in Fortelni's name, or the passport was still in Fortelni's custody in January 1987 and reached Epstein afterwards. The Austrian Interior Ministry holds the R 073x849 record and can say which. Epstein's lawyers' own word for it in July 2019 was "Zweitpass".

**Saudi visa (p.11, Vienna, No. 001974).** Royal Saudi Arabian Consulate Vienna, entry visa, dated **25 MAI 1982 / ٢/٨/١٤٠٢** (2 Sha'ban 1402). Handwritten Arabic lines, read from the 400-dpi scan:
- Sponsor/purpose line: **مؤسسة الحي للتجارة والاستيراد** — "Mu'assasat al-Hayy [second word could also be read al-Khay/al-Jay; no diacritics] lil-Tijāra wal-Istīrād": **"Al-Hayy Establishment for Trade and Import."** A Saudi *mu'assasa* is a sole-proprietorship trading house, the standard vehicle for a Saudi national to sponsor a foreign businessman's visa. Not found online under any spelling; it would be in the Eastern Province (Dammam) commercial register of 1982.
- Name: ماريوس [ادالبرت] فورتيلني — Marius … Fortelni (the clerk's rendering of the middle name is unclear).
- Validity: "2 month" / شهرين. Period of stay: "one month" / شهر واحد.
- Fifth line: طلب شركة غيرترودة فورتيلني — "request of the company [of] Gertrude Fortelni" is the most natural reading of the letters; i.e., the visa application may have been lodged in the name of a company associated with a Gertrude Fortelni (a wife or relative of the real Marius). Flagged as a reading, not a fact.
- **Religion: مسيحي — "Christian."** Whoever filled the form for the Saudi consulate declared the bearer Christian; Epstein's lawyers in 2019 said the passport was obtained because he was "an affluent member of the Jewish faith."
- "Non-Employment Visa"; 20-riyal fee stamp; Consul K. O. Abdraboh.

**Saudi border stamps (p.10).** Hexagonal entry: **جوازات مطار الظهران** (Dhahran airport passports), No. 107, **٦ شعبان ١٤٠٢ = 29 May 1982**. Round exit: خروج, **٢٤ شعبان ١٤٠٢ = 16 June 1982**. One trip, 18 days, Eastern Province.

**Full stamp sequence** (all pages): 27 May 1982 CDG-2 in → 28 May 1982 CDG-1 out → 28 May 1982 Heathrow in (faint, "leave to enter six months, employment prohibited") → 29 May Dhahran in → 16 Jun Dhahran out → 18 Jun 1982 Orly in → 20 Aug 1982 Nice in → 16 Sep 1982 CDG-2 in → 25 Sep 1982 Heathrow in → 28 Sep 1982 CDG-2 → 19 Oct 1982 Málaga in → 24 Oct 1982 Heathrow in → 26 Oct 1982 CDG-2 in → 4 Nov 1982 CDG-2 in → 9 Nov 1982 CDG-2 out → 19 Nov 1982 CDG-1 in → 5 Feb 1983 CDG-2 in → 30 Mar 1983 Orly out → 30 Apr 1983 CDG-1 in → [one illegible 1983 CDG-1] → 24 Oct 1983 Nice in → 26 Oct 1983 CDG-2 out → 27 Oct 1983 CDG-2 in. Then nothing until the Vienna endorsement of 12 Jan 1987. Pages 18–31 blank.

**What the passport can and cannot carry.** It documents: a Vienna-issued identity in a real Austrian's name, obtained four days before a Saudi consulate in Vienna issued a business visa; one 18-day trip to the Dhahran/Dammam oil belt in May–June 1982 sponsored by a Saudi trading house; and seventeen months of travel under that identity between Paris, London, the Riviera and Málaga, roughly monthly, ending October 1983. It does not document anything in 1984 or later. **Al-Yamamah** was negotiated in 1985 and signed on 26 September 1985; Leese's, Khashoggi's and Bandar's roles belong to 1985–86. There is no overlap. The passport is evidence that Epstein had a Saudi commercial sponsor and false-flag travel capability in 1982; it is not evidence of Al-Yamamah, and a piece that says otherwise will be taken apart on the dates. **Prince Andrew** is the same problem from the other side: the 2008 Bishkek cable (Ambassador Gfoeller) records Andrew calling the SFO's Al-Yamamah investigation "idiocy"; that links Andrew to BAE and the Saudis, and separately Andrew is linked to Epstein from 1999. Two edges, no triangle: nothing puts Epstein on the Al-Yamamah edge. The 17 corpus hits for "Yamamah" are all that cable and its press coverage.

### 4b. The Maxwell links, graded

**What is solid (A, in the DOJ file).** FBI FD-302, Serial 627, interview of **James Hatt** by an AUSA, an FBI agent and a detective on 30 Nov 2020, with his lawyers David Schertler and Paola Pinto present (EFTA01246381; attorney proffer note of 11 Nov 2020, EFTA01246379; both logged in the Maxwell-case 3501 production, EFTA00095751). Hatt, an English barrister and telecoms executive (Cable & Wireless, Alcatel in the USSR from 1988), was introduced to Kevin and Ghislaine Maxwell in London in 1993 by Alcatel agent John Manconi. What he told the FBI:

- "KEVIN met EPSTEIN when KEVIN lived in New York around 1988–1990. They had trusted EPSTEIN with money transactions… **KEVIN had been instructed to meet EPSTEIN by his father ROBERT MAXWELL. His father never met EPSTEIN. EPSTEIN was someone that KEVIN's father trusted in his realm.**"
- After Robert's death (Nov 1991): "KEVIN was responsible for placing MAXWELL's office near EPSTEIN… So much money with EPSTEIN came from the New York Daily News. Had to oversee it be managed and distribute to family members… KEVIN and IAN MAXWELL were declared bankrupt… Had to find ways to get money EPSTEIN had held." Proffer note: "In months after Robert Maxwell's death, Kevin Maxwell negotiated some kind of understanding with JE and GM in which JE would become involved in the Maxwell financial businesses."
- 1993–94, the **Grigori Loutchansky / Nordex ("Novex, Vienna")** Latvian telecom privatisation: Loutchansky "needed 2 money flows… They were to utilize the services of a man (JEFFREY EPSTEIN) out of New York who KEVIN had known for a number of years. The money would come back into Europe… It would move through the EPSTEIN network then back to New York then to the accounts in Latvia." Ghislaine was the courier: "MAXWELL's role was to be given instructions and return… a 30 min, 45 min or 1-hour meeting and then she would go back home in the same day." Proffer note: "JE, GM, Kevin Maxwell hiding and moving money for Loutchansky into accounts of various Latvian individuals and commissions paid to them."
- "According to KEVIN, KEVIN introduced MAXWELL to EPSTEIN."
- Sept 1995, Upper East Side: Ghislaine "says that she is willing to set HATT up with men, women, boys and girls. Whatever or however many he wanted… as though it was a menu." Proffer: she "would have young women entertain" a Russian general Kevin partnered with.
- "ROBERT MAXWELL's connections with Israel he knew from KEVIN."

Why it matters: Loutchansky's Nordex was described in a 1990s CIA assessment as linked to Russian organised crime and the former KGB, and was the subject of the 1995 Clinton-fundraiser scandal. If Hatt is right, Epstein's first documented covert money role was for the Maxwell family and a Russian-intelligence-linked network in 1992–94, not for Israel. The FBI took it seriously enough to run a Dec 2021 threat-intelligence workup on Malcolm Grumbridge, the Maxwell-family solicitor Hatt named (EFTA00174150 and related).

Caveats: a single witness, relaying what Kevin Maxwell told him, volunteered through counsel in the Maxwell prosecution. Hatt says he was present for money talk but was asked to leave the room for specifics. Nothing in the file shows the FBI corroborated the Latvia flows. Kevin Maxwell has not responded publicly. Grade for the document: A. Grade for the content: C+, the best-placed single witness in the record, and the only one who is not a convicted fraudster or a self-described handler.

**Follow-ups run on Hatt (Dec 2026).** Manconi, Anthony MacFarland, "General Ivanov," Ognyan Doynov and Telemund appear nowhere else in 2.9M pages; Gerald Ronson appears only in Epstein's address book (Mr & Mrs Gerald Ronson, Hampstead) and Dame Gail Ronson's 2015 denial of ever meeting him. Loutchansky appears only in the two Hatt documents. Malcolm Grumbridge got a full FBI New York threat-intelligence workup (TECS travel records, SRA strike-off, Hogarth Group companies "linked to Kevin and Ian Maxwell," 14 Dec 2021: EFTA00174150, EFTA01729963, EFTA00156247), i.e. the Bureau followed Hatt's lead thirteen months later, but no interview of Kevin Maxwell, Grumbridge or Loutchansky is in the release. The USVI v. JPMorgan "Project Jeep" summary is not in the corpus; the only "Jeep" hits are Maxwell-case depositions asking about Epstein's "jeep project" email address. The 1991 Ghislaine flights trace to two transcriptions of the Rodgers log pages (dleerdefi page_0001–0003 analyses; epsteinexposed f-1724/1753), not to a DOJ-released page image; the handwritten 1991 pages are in the Maxwell trial exhibit set and should be pulled from the DOJ library directly before quoting a date.

**Consistent with Hatt (B).** Ghislaine was on Epstein's plane from 26 July 1991, four months before her father's death, including TGB→Columbus (Wexner) on 12 Sept 1991 and Columbus trips with her sister Christine in Oct–Dec 1991 (flight index, two independent transcriptions of the Rodgers logs; the 1991 pages themselves are not in the archive.org PDF). Her own sworn account: met Epstein "in 1991 through a mutual friend." To Blanche, July 2025: "I had never heard of him… My father never knew him." Hatt's account splits that: Robert never *met* Epstein, but directed Kevin to him. Hoffenberg's claim (Robert introduced Ghislaine c.1988) and Ben-Menashe's (Robert brought Epstein into his London circle in the 1980s) are not corroborated by Hatt, who puts the first contact with *Kevin*, in New York, 1988–90.

**Robert Maxwell and Israeli intelligence (B, outside the Epstein file).** Documented: Maxwell's Israeli state-honours funeral on the Mount of Olives (Nov 1991) attended by the president, prime minister and the heads of the intelligence services; his role in Israeli Soviet-bloc trade and his closeness to Shamir; Hersh's 1991 *The Samson Option* allegations (Mossad links, PROMIS, the Vanunu tip-off) which rest heavily on Ben-Menashe and which the Mirror Group settled in Hersh's favour in 1994. Not documented: any Israeli archive or declassified record. Inside the Epstein file, the only "Maxwell = Mossad" statements are a Dec 2021 FBI source's opinion (EFTA01683612), a 2021 email from a member of the public (Iverson), and a March 2018 email in which **Epstein himself forwarded** a tabloid passage: "Robert Maxwell 'threatened Mossad'… unless they gave him £400million… he would expose all he had done for them… He told his controllers who they should target" (EFTA02507843). That shows what Epstein was reading and circulating about his partner's father in 2018; nothing more.

**Ben-Menashe (C, and weakening).** His 1992 book *Profits of War* is about Iran-Contra and his own Israeli-intelligence career; nothing found shows it mentions Epstein, and his Epstein claims surface only from 2019 (the *Chasing Ghislaine* podcast, RT, the Dylan Howard book), i.e. after the arrest. Asked on air for evidence: "At this point, this is all I can say." His record: acquitted in 1990 of trying to sell C-130s to Iran, with the jury accepting he acted for Israel; Israel's defence establishment said it "never had any contacts" with him; Congress called his testimony "not credible"; a Zimbabwean judge in 2004 called him "rude, unreliable, and contemptuous" after his evidence sent Morgan Tsvangirai to a treason trial that collapsed. John Sweeney (*Hunting Ghislaine*): "a proven fantasist." Use him only as "has claimed," and note that the one FBI-recorded witness who actually knew the Maxwells (Hatt) contradicts his version of how Epstein and the Maxwells met.

**Assessment of the pre-2003 period.** The only hard artefact pointing to covert-capable tradecraft is the Fortelni passport: a genuine identity of a real Austrian with Gulf residence, carried by Epstein with Gulf and European entry stamps. That is consistent with the defence's "kidnap insurance" story and equally consistent with something else; it is not consistent with a man who merely bought a fake. Everything about arms, Iran, Al-Yamamah and Southern Air Transport is testimony from two men with records of fabrication (Hoffenberg: 20-year fraud sentence; Ben-Menashe: tried in 1990 for selling planes to Iran, rejected as unreliable by the House October Surprise task force), and the DOJ corpus does not contain a single supporting document (§9).

---

## 5. The Barak thread, 2003–2019 (the documented core)

| Date | Event | Grade | Source |
|---|---|---|---|
| 2003 | Shimon Peres introduces Barak to Epstein at a Washington event (Barak's account). | B | Barak statements; Al Jazeera |
| 2004–06 | Wexner Foundation pays Barak ≈$2.3M for two commissioned studies (Israeli-Palestinian conflict; leadership); foundation later said only one was delivered "but the work justified the payment." Epstein was a trustee (1992–Sep 2007 per the foundation's own Feb 2020 review) and, per Zadok, "signed personally on few of the transfers' forms." **Wexner under oath, 18 Feb 2026:** met Barak "a couple or three times in my life"; asked whether the foundation ever donated to a former PM: "No"; told an FBI report says it transferred at least $2.3M to Barak: "Shocked." Shown a 2006 email chain (Ugland–Indyke–Epstein) deciding which Wexner entity a grant would come from: "He would never have done that. He does appear to have done it here… without my knowledge." The foundation's 990s for 2004–06 should show the Barak line; ProPublica blocks scripted fetches, pull them in a browser. | A/B | JPost; EFTA01249848; Wexner deposition transcript (carstensen mirror) 1:20–1:28, 3:29–3:32 |
| 2004 Nov | Epstein's office FedExes a package to London signed for by "J. Hashemi." (Jalila Hashemi is in his contacts; no evident link to Cyrus Hashemi.) | A | EFTA01315592 |
| 2011 Apr 2 | Epstein to Maxwell: "that dog that hasn't barked is trump.. virginia spent hours at my house with him,, he has never once been mentioned. police chief. etc. im 75% there". | A | EFTA00907543 |
| 2012 Oct | Barak arranges medical appointment in NY for Yoni Koren through Epstein's assistant. | A | EFTA02316023 |
| 2013 Feb 7–22 | "Yoni Koren to stay in Apt. 10B" (Epstein calendar); Koren was then bureau chief at Israel's Ministry of Defense. Further stays Oct 2014, Sep 2015, Sep–Oct 2017, Oct 2018, Mar 2019. | A | EFTA00365307, EFTA02648350, EFTA01020716, EFTA02632898 |
| 2013 Sep | Calendar: lunch with Barak & Joel Klein; dinner "Terje [Rød-Larsen] and Ehud"; Epstein brokers Barak meetings with Mort Zuckerman, Larry Summers, Landon Thomas (NYT). | A | EFTA02128207, HOUSE_OVERSIGHT_001325 |
| 2013 Oct | Hoffenberg memo demands $50M from Epstein, says the "Leese Family" overseas contracts are "vital" to Epstein's fund and that "Hoffenberg not Epstein has the key relationship with the Leese Family." | A (that he wrote it) / C (content) | EFTA01106124 |
| 2014 Jan 26 | "Fly Ehud Barak from PB, Galaxy Aviation, to Tampa." | A | EFTA00375481 |
| 2014 Oct | Nili Priell Barak sends Epstein a draft op-ed; he edits it. | A | Al Jazeera |
| 2014 Dec–2019 | Reporty Homeland Security (Carbyne from 2018). Barak to Epstein and Darren Indyke, 20 Jan 2015: "I strongly recommend that we approve it… basically cover our needs for control of it." **Structure (A):** Israeli LP "Sum (E.B.) 2015"; general partner Ergo (E.B. 2014) Ltd (Barak, 0.01%); limited partners Cogito (E.B.) 2015 Ltd (Barak, 49.99% interest, 0% preferred rights), **Southern Trust Company Inc. (Epstein's USVI company, 33.33% interest, 66.67% preferred rights)**, Montilla International Corp (16.67% / 33.33%). Sole purpose "to hold equity interests in Reporty." **16 Mar 2015: Southern Trust wires $1,000,000 to Ergo at Bank Leumi, Tel Aviv, reference "Reporty investment"**, papered as a non-recourse promissory note (23 Mar 2015). Lawyers: Furth Wilensky Mizrachi Knaani (Tel Aviv); Nicole Junkermann on Epstein's side. 28 Feb 2019: Sum held "about 13%" of Carbyne fully diluted with warrants to reach 26.33% for $3.5M, of which Southern Trust's share $2,333,333 plus $66,667 expenses. Carbyne's board included ex-Unit 8200 commander Pinchas Buchris; Barak chaired. Axon bought Carbyne for $625M (announced Nov 2025, closed Q1 2026). Carbyne's CEO: Epstein's estate kept no stock; Barak: no longer a holder. Who was paid out at the sale is not public. | **A** | EFTA00866069, EFTA00810711, EFTA01121405, EFTA01360536, EFTA01172818, EFTA02632339, EFTA02703451; Forbes 10 Feb 2026 |
| 2015 Feb 22–23 | Barak to Epstein, subject "Yoni acc. Info": "Citibank, Itzhak Koren, Routing… Account…" Epstein forwards to accountant Richard Kahn; Kahn: "Please advise amount to wire and from what entity"; Epstein, 00:44 on 23 Feb: **"10k personal."** Deutsche Bank "Authorization for Asset Movement" from Epstein's personal DBAB account: "Wire federal funds in the amount of $10,000.00… Citibank, NA… Beneficiary Name: Itzhak Koren." Barak then bought headphones on 24 Feb, had Koren collect a package with "a bank card" at a Midtown hotel on 2 Mar; Koren reported the card "credited with the funds"; Barak: "Keep the card." (Drop Site, from Barak's hacked emails.) So the sum was $10,000, labelled personal, paid from Epstein's own account to a serving reserve intelligence officer's US bank account at a former PM's request. | **A** | EFTA00688357, EFTA02511087, EFTA01401501, EFTA01358291; Drop Site 11 Nov 2025 |
| 2015 Sep | Epstein flies Barak and Nili on N212JE to Boston (Harvard, Martin Nowak's office) and back. | A | EFTA00340323, EFTA00319228 |
| 2016 Jan 15 | Nili Barak to Epstein's assistant, subject "alarm": technician installs alarm at the 66th St apartment; "the only thing to do is call Rafi from the consulate and let him know who and when is entering, and he will neutralize it." Groff: "Jeffrey says he does not mind holes in the walls." Rafi Shlomo = director of protective service, Israeli Mission to the UN. Through 2017–19 Epstein's staff clear maids and exterminators with Israeli security; "Reminder to disarm the alarm" exchanges continue to May 2019. | **A** | EFTA00331291, EFTA00442482, EFTA02205266, EFTA02265957, EFTA02284739 |
| 2016 Aug–Sep | Tom Barrack emails about meals possibly with Barak and Russian UN ambassador Vitaly Churkin. | B | NBC 14 Feb 2026 |
| 2016 Nov | Forwarded rumour to Epstein: "Ehud calls Clinton and says please pardon Marc Rich he has done work for Mossad." ("No idea if this is accurate story.") | A (email) / D (content) | EFTA01742102 |
| 2017–18 | Epstein advises Barak on Palantir; asks Barak to place Peter Mandelson at an energy company; discusses consultancy fees for Tony Blair. | B | The Week 15 Feb 2026 |
| 2018 Oct 5 | Groff: "Yoni called to thank you so very much for the apartment. He also said the cancer is back." | A | EFTA01020716 |
| 2018 Dec 17 | Epstein to Barak, arranging a London meeting with a Qatari ("Jabor Y."): "you should make clear that i dont work for mossad. :)" | **A** | EFTA02612116 |
| 2019 Jul 6 | Arrest. Safe at 9 E 71st: cash, diamonds, the Fortelni passport. Barak and Nili had been planning a visit. | A | FBI inventory; The Week |
| 2019 Aug 26 | Erez Zadok (Israel) emails FBI Cleveland: Wexner Foundation→Barak payments "look like a forbidden political contribution" and "a suspicion for money laundering… when Mr. Epstein uses the Wexner Foundation to wire millions to Mr. Barak." Logged as FD-71A, "Closed, Information Only." | A | EFTA01249848, EFTA01249854 |
| 2023 | Koren dies of cancer. | B | |
| 2025 Jul | Maxwell to Blanche: contact with Mossad? "Not deliberately." Epstein paid by any intelligence agency? "I would be very surprised if he did." Foreign politicians close to Epstein? "Off the top of my head, I can think of Ehud Barak." | **A** | EFTA02846680 p.189–190 |
| 2026 Feb | Netanyahu: Barak link "proves the opposite." Bennett, ex-Mossad chief Yossi Cohen deny. Barak (N12): "I regret meeting him"; says he visited the island once with his wife and three bodyguards. Vance (Rogan, Jul 2026): Epstein "clearly had connections to the highest levels of Israeli intelligence," but "no documents" link him to any agency. | B | ToI; Al Jazeera |

### 5a. The Drop Site "Epstein and Israel" series, piece by piece

Sources: Barak's Gmail (hacked by "Handala", published by DDoSecrets; Drop Site says it verified non-public material against House Oversight releases), the DDoSecrets jeeproject@yahoo cache, House calendars, and the DOJ files. Barak has never responded. What each piece documents, with the grade I would give the core claim:

| Date | Piece | Core documented finding | Grade |
|---|---|---|---|
| 28 Sep 2025 | Mongolia security agreement | Apr 2013, a month out of office, Barak tours Mongolian special-forces facilities and meets the president; Epstein and Terje Rød-Larsen (IPI) build a paid "Mongolia Presidential Advisory Board" (Summers, Rudd, Bondevik; $100k each per DN); Barak's memo carries the Emblem of Israel; Israel Weapon Industries CEO delivers a Jericho pistol to Mongolia's NSC secretary at Barak's request; Israel–Mongolia emergency-services cooperation agreed 2017. Epstein's own role: convening and money (IPI received $650k from Epstein entities 2010–19). | B |
| 30 Oct 2025 | Israel–Russia backchannel on Syria | May–June 2013: Epstein advises Barak to seek "private time" with Putin; Barak drafts a Syria op-ed edited by **Ron Dermer** (Netanyahu's confidant, incoming ambassador) and rewritten by Epstein; Barak secures a meeting via Putin aide Yuri Ushakov at SPIEF, 20–21 June 2013; 24 June Barak to Ushakov: "the two messages were conveyed yesterday night fully and accurately to the top players." 2015: Epstein connects Barak to Sergey Belyakov. The Mossad framing ("number 1") is the article's reading of a euphemism; no email names the service. | B for the channel; C for "with the support of Israeli intelligence" |
| 11 Nov 2025 | Koren | See §5. | A |
| 10 Dec 2025 | "Ask Jeffrey" | Wexner Foundation and family-office transfers 2005–08 routed through Indyke "to ask Jeffrey"; Epstein approves which entity pays the Abba Eban grant; Barak's $100,000-per-chapter book deal raised with Indyke in Dec 2005; Abigail Wexner's $20M stock trade on Epstein's advice (Nov 2007); $46M C.O.U.Q.→YLK transfer. Contradicts the foundation's 2020 review. No Bates numbers given. | B |
| 19 Dec 2025 | Iran-Contra planes at Rickenbacker | Rests on Bob Fitrakis relaying unnamed Ohio officials; no document names Epstein. | C |
| 29 Dec 2025 | Leviathan | 23 Mar 2011: JPMorgan's Israel head to Staley: "Against all odds, we have been granted a meeting with Prime Minister Netanyahu"; Staley forwards to Epstein with "Thanks"; Epstein: "surprisee suprise" (USVI v. JPMorgan exhibits). 2014: Barak shops a Leviathan stake to Vekselberg's Renova and TPG with Epstein's help; Barak to Epstein: "Thx for the time and energy you invest in supporting my efforts to bring home more bread." | A for the JPM email; B for the rest |
| 14 Jan 2026 | UAE / Sultan bin Sulayem | Epstein nurtures Israel–Emirates ties pre-Abraham Accords. (Not re-read here.) | — |
| 16 Feb 2026 | FST Biometrics / Nigeria | May 2015 Barak and Gary Fegel invest $15M in FST Biometrics (founded by ex-AMAN chief Aharon Ze'evi Farkash); pilot at Babcock University, Nigeria; 2018 Epstein brokers DP World–Nigeria port talks via Jide Zeitlin. No Epstein fee documented. | B |
| 18 Feb 2026 | Israeli mission security at 66th St | See §5; confirmed in the DOJ file (23 documents). | A |
| 27 Feb 2026 | Pakistan "military intelligence" | IPI adviser Nasra Hassan's confidential Pakistan field reports (incl. NATO use of Zhob airport) forwarded to Epstein 2013–18 by IPI staff. No state source identified; the headline overreaches. | B for the forwarding; C for "military intelligence" |
| 24 Jun 2026 | Congo | Ex-Mossad chief Danny Yatom's GSG trained a Congolese strike force (2013); Yatom sent Barak sales material (2014); Sulayem opened a Kabila channel for Epstein (2013); Epstein's 2018 Rusal sanctions work. The article itself: apart from Barak, "no public information connects Yatom to Epstein." | B for Barak; C for Epstein–Congo |

Read together the series proves a pattern, not a tasking: from the month Barak left the defence ministry in March 2013, Epstein financed, scheduled, edited and introduced for a former prime minister's private diplomacy and defence-tech business, in Russia, Mongolia, Nigeria, the Gulf and Congo, while Israeli government security ran his building. Nothing in it is an instruction from a service to Epstein.

### 5b. "Jabor Y." identified

**Who.** "Jabor Y." / "Jabor Al Thani" in Epstein's correspondence is **Sheikh Jabor bin Yousef bin Jassim Al Thani** of Doha. Established from his own documents in the file (grade A): his contact card in Epstein's address book, "This is my full address: Jabor Yousuf Jasssim Al Thani, Doha, Qatar… P.O. Box 8019" (EFTA00304682); his 22 Jan 2018 email, "Jabor Yousuf Jasssim Al Thani, United Group for Projects, 2nd Floor, UG Building, Airport Road (Beside DHL), Doha… Tel: 00974 6699688[x]" (EFTA02640711, EFTA00468269); a FedEx to "Jabor Yousuf Al Thani, United Group, Airport Road" in May 2015 (EFTA00311403); and a letter on United Group letterhead to Qatar's Civil Aviation Authority, 4 Nov 2016, "Request for Landing Permit… Gulfstream IV N212JE… the passenger, Mr. Jeffrey Epstein, is arriving Doha for a meeting with our company," signed "Jabor Yousef Jassim Al Thani, Chairman" (EFTA00283067). His email is jby.qatar@gmail.com (EFTA02613029); his London number is a vanity number ending 6000 6000 (EFTA02610104). Outside the file, corporate registries and his insurer's board page list him as chairman of United Group for Projects (since 2005), Energy and Environment Holding, Doha Properties, Grey Group Doha, Qatar Expo and SEIB Insurance, and on the advisory board of Georgetown University in Qatar. He appears with Epstein in the House Oversight photo set (HOUSE_OVERSIGHT_065769). He has not responded to Reason, Reuters or MEE; Qatar's International Media Office declined to comment.

**Relationship to HBJ.** HBJ is Hamad bin Jassim bin Jaber Al Thani. Jabor's four-part registry name is "Jabor Yousef Jassim Jabor Al Thani," i.e. son of Yousef, son of Jassim, son of Jabor, which makes him, on the names, a grandson of HBJ's father and HBJ's nephew. Epstein wrote to him on 9 Jul 2017: "I understand the delay response from **uncle**" (EFTA01041105). Treat "nephew" as highly likely, not confirmed by a genealogical source. In his own emails Jabor refers to "HE Sheikh Hamad" and "HH HBJ" and writes in the first-person plural ("We will be returning back to Qatar"), i.e. he travels as part of HBJ's party. His role throughout is HBJ's gatekeeper and fixer.

**What he did for Epstein, in order (A unless marked).**

| Date | Event | Doc |
|---|---|---|
| 20 May 2015 | First contact in the file: Epstein FedExes a package to "Jabor Yousuf Al Thani, United Group, Doha." | EFTA00856510, EFTA00311403 |
| 18–21 Mar 2016 | Epstein: "jabor, my assistant from belarus has a 3 month visa to morroco that expires… do you have friend or someone at the airport that would let her in." Jabor: "Please send me your assistant's passport copy and the page containing the Moroccan visa." | EFTA02468358 |
| 12–15 May 2016 | Jabor: "It will be at Shk. Hamad's residence at 2pm. I can send a car to pick you up." Epstein: "Where is his house?… I had planned to land at 1230 nice." (HBJ's Riviera residence.) | EFTA02462462 |
| 28 Jul 2016 | Epstein's calendar: "4:30pm Appt w/Vitaly Churkin and Jabor Y" (Russia's UN ambassador and Jabor in the same slot), then "Jabor's Italian Designer." Jabor in NY 27 Jul–3 Aug. | EFTA02375065, EFTA02046482 |
| 3 Oct 2016 | Jabor at 9 E 71st, 3:15pm. | EFTA00317886 |
| 4–5 Nov 2016 | Jabor's company sponsors the Doha landing permit for N212JE (arrive 6 Nov, depart 7 Nov; Four Seasons "per your suggestion"); Epstein's pilot Dave Rodgers chases the CAA invitation. 5 Nov, three days before the US election, Epstein cancels: "too much work around the election. I will need to cancel doha before the 9th, it is soooo crazy. many stories to tell when i see you." | EFTA00283067, EFTA02195003, EFTA00812948 |
| 16–17 Dec 2016 | Jabor arranges a Moroccan visa for Epstein's assistant "through my contact in Morocco"; Epstein: "when can we get photos of villa? did hamad agree." (A Marrakesh villa; "jabor marrakesh" recurs in Epstein's Oct 2018 reminders.) | EFTA02666738, EFTA02618146 |
| 6–9 Jul 2017 | The blockade advice (§8a): "qatar should stop kicking and arguing… the current qatar team is very weak… I think early next year they will attack the world cup venue… modi took advice. and danced and sang in israel… IT WORKED." Jabor: "I agree with you totally." Epstein: "if the people would allow your country to recognize israel, could be interesting to discuss. If not maybe consider putting 1 billion into a fund to benefit the victims of terrorist acts… our first gift will be to pay for the electric for gaza… I understand the delay response from uncle." Same week Epstein tells Kuwaiti ex-minister Anas al-Rasheed "HBJ would like to sit with MBS in a face to face." | EFTA01041105, EFTA01041630 |
| 7 Sep 2017 | Reminder "jabor shaher" (Shaher Abdulhak, Yemeni-Saudi billionaire). | EFTA02633260 |
| 10–22 Jan 2018 | Jabor at 9 E 71st and the InterContinental (48th & Lex); Epstein sends him a book. | EFTA02235053, EFTA02234607, EFTA00468260 |
| 26 Apr 2018 | Epstein introduces Jabor to Steve Bannon ("Jabor Steve – Steve Jabor"). Jabor: "Understood. When?" | EFTA00826133 |
| 29 Sep 2018 | Reminder "gromov jabor" (Mikhail Gromov, mathematician). | EFTA02622213 |
| 10–15 Nov 2018 | Epstein to Barak: "just left hbj. He would like to sit with you." 12 Nov: second Bannon introduction ("Steve jabor – jabor – steve"); Jabor: "Can you suggest any place and time for us to meet?" 13 Nov, Epstein to Bannon: "Thurs lunch – HBJ house Paris… When you see Jabor you can tell him, I told you he is my arab brother. And tell HBJ that I told you that he and Ehud Barak are head and shoulders above the rest. They will then know you are family." Epstein charters Bannon a jet from Scotland to Paris for the lunch: "Send your preferred times directly to jabor… email Jabor. Passports. For jet co." | EFTA01017030, EFTA01016926, EFTA01615422 |
| 20 Nov–22 Dec 2018 | Epstein e-introduces Barak and Jabor ("Ehud – jabor, jabor ehud"). Barak: "Glad to be e-introduced to you by JE. A great friend… Vividly remember my past meetings with HE HBJ." Jabor: "We shall be in London from 22 till 30 November, and it will be a great opportunity for HBJ to meet you again." 17 Dec, Epstein to Barak: "you should make clear that i dont work for mossad. :)" 19 Dec, Jabor: "The meeting will be at 100 Knightsbridge, London SW1X [One Hyde Park], at 6.30 pm. I'll be waiting for you at the lobby." 20 Dec: Barak meets HBJ. 21 Dec, Jabor: "HE Sheikh Hamad was extremely pleased to meet you again after a long time… please email me more specific details about the security company we discussed." Epstein forwards to Barak: ";)". Barak: "Thx Jeff. Well done." | EFTA02612143, EFTA02612116, EFTA01010686, EFTA02610104 |
| 29 Nov 2018 | Jabor at 9 E 71st, 6:30pm. | EFTA00485635 |
| 1 Jan–4 Feb 2019 | Barak to Jabor, cc Epstein: "Happy New Year to you, Qatar and the whole Al Thani family. Please find attached short presentation of Carbyne. Public safety company of which I am the chairman and leading investor. We are interested in participating in the security effort for the 2022 Games. **We can work through a European company of your choice and minimize Israeli profile.** Best to HH HBJ." 3 Feb: "We will be glad to explore with your services company the possibility of cooperation re the 2022 Games. My CEO, Amir Elichai (cc'd) will be the contact… I'll relate to the anti-drone issue in a separate email." Elichai: "Nice to be introduced to you." | EFTA02626244, EFTA02627830, EFTA02628761 |
| 19 Mar 2019 | Epstein to Darren Indyke, subject "Numbers in case of trouble": "Miro [Lajčák]. Terje [Rød-Larsen], lang, ruemmler, rothschild, Jagland, jabor." Indyke's office pulls "Jabor Yousuf.vcf." | EFTA02279966, EFTA02280199 |

**What it adds to the case.** Jabor is the channel through which Epstein reached a former Qatari prime minister (HBJ's Riviera house May 2016, a Doha trip planned for election week 2016, Paris Nov 2018), ran Bannon into HBJ's house, and put Barak in a room with HBJ five months before his arrest. The Carbyne follow-up is the clearest statement in the whole file of what Epstein's Israeli network was selling and how: an ex-PM's surveillance firm pitching World Cup security to Qatar through a European front "to minimize Israeli profile." And Jabor is one of seven people Epstein told his lawyer to be able to reach "in case of trouble" in March 2019. His contact card's note, "Jabor's friends: Ravi S Trehan, Reza Raein, Jabor23andme," suggests Epstein held a 23andMe profile for him, which fits the genome-collection pattern Drop Site reported (Feb 2026) and is worth a question to 23andMe's successor.

**Scale of contact (grade A/B):** 116 corpus documents pair "Ehud Barak" with an apartment; 5,227 documents mention him. DOJ-file reporting counts ~30 visits 2013–17. Barak's "Barak & Associates" contact card is in Epstein's address book with his US and Israeli cells.

---

## 6. The intelligence allegations, itemised

| Item | What it says | What it is | Grade |
|---|---|---|---|
| **FBI FD-1023, 19 Oct 2020, LA field office** (EFTA00090314) | Source "remembered Dershowitz tell Alex [Acosta]… that Epstein belonged to both U.S. and allied intelligence services"; Epstein "was close to… Ehud Barak and trained as a spy under him"; source "became convinced that Epstein was a co-opted Mossad Agent." | Raw CHS report, uncorroborated. Same source, same report: Chabad is Putin's instrument for watching oligarchs; Kushner "the real brains"; Leon Black "owns… Blackwater"; "Trump has been compromised by Israel." Dershowitz on it: "No intelligence agency would really trust him." | C |
| **FBI FD-1023, 23 Dec 2021, LA, SECRET//NOFORN** (EFTA01683612) | A "USPER" who "had been to Epstein's residence" believed he "was a 'construct'… running an Israeli state-sponsored technology collection and extortion operation," evidenced by "who his benefactors and assistants were" (Maxwell's father "a very wealthy Israeli Intelligence (Mossad) Agent"; Wexner; Dershowitz "with suspected connections with Mossad") and by his Harvard/MIT access. Visitors' sex with girls "would have been recorded in some way, which could be used to control and extort." | Opinion of one source, relayed. Classification refers to the source relationship, not the content. | C |
| **Acosta "belonged to intelligence"** | Vicky Ward (Daily Beast, 2019), anonymous transition-team sources. Acosta to House Oversight, Sep 2025, asked if he said it: "I have not"; said no agency ever contacted his office. | Hearsay, denied by the speaker. | C |
| **Ben-Menashe** | Maxwell and Epstein ran a Mossad honeytrap from the 1980s; Barak laundered Iran profits via Maxwell. | Appears in the corpus only in a 2023 JPMorgan shareholder complaint (EFTA02822837) and FBI-collected press clippings. | C |
| **Hoffenberg** | See §4. | | C |
| **"i dont work for mossad :)"** (EFTA02612116) | Epstein joking to Barak while brokering a Qatari meeting. | Proves the subject was live between them; proves nothing else. | A (text) |
| **Official denials** | Netanyahu, Bennett, Yossi Cohen (ex-Mossad), Barak. | Interested parties. | B |

No document in 2.9M pages shows tasking, payment or reporting between Epstein and any Israeli service. Absence here is weak evidence either way: the Act covers only DOJ holdings, not CIA/NSA/State, and DOJ withheld classified items.

**What is still classified (A, FBI Information Management Division memo, "Epstein Transparency Project – Classified Material"):** three serials remain withheld: (1) 31E-MM-108062-1A Box 611 Folder 002, SECRET//ORCON/NOFORN, "an OGA [other government agency] document… until referral to the OGA for a classification review"; (2) 50D-NY-3027571 Serial 178 1A, SECRET//REL TO USA [partner redacted under b7D], also "an OGA document"; (3) 50D-NY-3027571 Serial 539, SECRET//NOFORN, FBI, "classified… in its see-through form." Three others were declassified and released: Serials 407, 538 and **684, which is the Dec 2021 FD-1023 quoted above.** So two documents originating with another agency, one of them shared with a redacted foreign partner, sit in the Epstein case file and have not been released. That is the single most concrete thing a FOIA or the Phang litigation can target.

---

## 7. The "honeypot" hypothesis — split it in two

**Half 1 — Epstein trafficked minors to powerful men and used the knowledge as leverage.** Established (A): his 2008 plea; Maxwell's 2021 conviction; Giuffre's sworn accounts naming Prince Andrew, Dershowitz, and (in a filing the released records include) Wexner and Barak, which the filing does not evidence and both deny; the 2011 "dog that hasn't barked" email, which is Epstein himself itemising which powerful man has not been named; the Dec 2021 FBI source's "would have been recorded" is inference, but the camera testimony in civil cases is record. Run this as fact.

**Half 2 — the leverage was collected for a state.** Not established. What would establish it: a handler, a payment trail from a government, a product (recordings, reports) in a government's hands, or a witness with first-hand knowledge. None is in the public record. The House Oversight majority staff report (pp. 103–105) states no witness interviewed had direct knowledge establishing Epstein worked with intelligence. Run this as the question the file is trying to answer, not as its premise. If you merge the halves, a lawyer or a hostile reader detaches the unproven half and uses it to discredit the proven one.

---

## 8. Trump and his circle

| Date | Event | Grade | Source |
|---|---|---|---|
| late 1980s | Meet (Trump 2002: "known Jeff for fifteen years"). | B | NY Mag |
| 1992 Nov | Mar-a-Lago "calendar girl" party; NBC footage with Maxwell. | B | Time |
| 1993–98 | 9 flights on Epstein's jets (index); 1993 flight with only the two aboard. | B | Flight index; AP Dec 2025 |
| 1997, 2000 | Photographed together at Mar-a-Lago (12 Feb 2000 with Melania, Maxwell). | B | |
| 2000 | Maxwell recruits Giuffre from Mar-a-Lago spa. Trump 2025: Epstein "stole" spa staff "including Virginia." | A | EFTA02840124; PBS |
| 2002 Oct | "Love, Melania" to Maxwell (names redacted in release; Melania: "casual correspondence"). | A | EFTA00579769 |
| 2003 | 50th birthday book; page with lewd sketch and "may every day be another wonderful secret" over Trump's name; Trump denies, sues WSJ. | A (page) / disputed (authorship) | House Oversight Sep 2025 |
| 2004 | Falling out over Maison de l'Amitié bid (Trump wins). | B | WaPo |
| 2007 | Trump bans Epstein from Mar-a-Lago (harassing a member's daughter per reporting; "creep" per White House). | B | |
| 2008 | Acosta (later Trump's Labor Secretary) approves the non-prosecution agreement. | A | |
| 2011 Apr | "dog that hasn't barked is trump." | A | EFTA00907543 |
| 2015 Dec | Michael Wolff advises Epstein on how Trump should be handled on CNN ("let him hang himself"). | A | House release |
| 2019 Jan | Epstein to Wolff: "of course he knew about the girls, as he asked Ghislaine to stop." | A | House release |
| 2019 Jul | Trump: "I had a falling out with him a long time ago… I wasn't a fan." | B | |
| 2025 Feb | Bondi releases flight logs/black book (already public). | B | |
| 2025 Jul | DOJ/FBI memo: no "client list," no basis for further charges. Blanche interviews Maxwell (transcript in files). | A | EFTA02846680 |
| 2025 Sep | Acosta House interview; birthday book released. | A | |
| 2025 Nov | Epstein Files Transparency Act signed; House releases ~20,000 estate pages. | A | |
| 2025 Dec 19 / 2026 Jan 30 | DOJ releases; "over 3 million" pages; ~3M withheld as duplicative/privileged/unrelated. | A | |
| 2026 Feb | Wexner deposed in Ohio by House Oversight; FBI had labelled him an "unindicted co-conspirator" with "limited evidence"; files show Epstein paid Wexner $100M in 2008 settlement. | B | ToI; Axios |
| 2026 Apr | Bondi fired. | B | Al Jazeera |
| 2026 Jul | Vance on Rogan: Israeli "deep state" ties; "we absolutely screwed up the comms." | B | |
| 2026 Dec 16–17 | Trump vetoes Epstein Files Transparency Act II (lets survivors sue DOJ for non-compliance); House overrides 415–5, Senate same day; Blanche says DOJ will sue. | B | NPR, NBC, CNBC |

**Associates in the files** (NBC, 14 Feb 2026; CBS; Fortune), none accused by law enforcement:
- **Les Wexner** — see above; Trump donor, Columbus network.
- **Howard Lutnick** (Commerce) — 2012 emails about a boat trip; admitted lunch on the island after saying he was "never in the room" with Epstein; >250 documents; photo of him on the island was redacted then restored by DOJ.
- **Steve Bannon** — hundreds of friendly texts Jan 2018–Jun 2019; offered to "rebuild your image"; Epstein to Bannon, Jun 2019: "Now you can understand why Trump wakes up in the middle of the night sweating." DOJ blacked out an already-public photo of Bannon; unredacted after CBS asked.
- **Tom Barrack** (Syria envoy) — warm emails 2009–11 ("I am coming. Promise."); 2016 meal plans with Barak and Churkin.
- **Elon Musk** — 2012: "Probably just Talulah and me" re island helicopter; denies visiting.
- **RFK Jr.** — flight logs 1990s; fossil hunting with Epstein and Maxwell.
- **Stephen Feinberg, Mehmet Oz, John Phelan, Kevin Warsh** — single documents each.
- **Peter Thiel** — Brexit email exchange; 2018 invitation.
- **Alan Dershowitz** — Epstein's lawyer; named by Giuffre (settled); the FD-1023s' pivot figure.
- **Alex Acosta** — the 2008 deal; the "intelligence" remark he denies.

---

## 8a. The Indian connection

Searched the full corpus for Modi, BJP, RSS/Rashtriya Swayamsevak Sangh, VHP, Hindutva, Congress (Rahul/Sonia Gandhi, Tharoor), Jaishankar, Doval, Jaitley, Kejriwal, Ambani (all), Adani, Hinduja, Mittal, Tata, Mallya, Wadia, Birla, Jindal, Piramal, Vedanta, Kotak, Chandra, Goyal and others. Hits that are press digests (Bulletin Intelligence FBI news summaries, Project Syndicate, Economist clippings Epstein forwarded) are excluded. What remains:

**Anil Ambani (Reliance ADA Group): a sustained 2017–19 relationship, primary documents (A).** Source: iMessage extractions from Epstein's devices (DataSet 10, EFTA016187xx series; DataSet 9 phone dumps EFTA012090xx, EFTA007845xx) and Reliance's own emails.

| Date | What the record shows | Doc |
|---|---|---|
| 22 Feb 2017 | Sultan Ahmed bin Sulayem (DP World chairman) emails Epstein "Anil Ambani contact details" (vCard). The introduction came from the Gulf, not India. | EFTA02360354 |
| 23 Feb 2017 | Epstein to Ambani: "in the email I sent you Ehud Baraks contact details. In my experience, a level above the rest. I personally don't get near defense business in any form." | EFTA01618741 |
| 2 Mar 2017 | Ambani: "Will need ur guidance on dealing wth white house for india relationship ad defense cooperation." Epstein: "remember, what are you willing to GIVE. ? no ideology needed. tit for tat." Ambani: "Indian market whatever works!" Epstein: "i will get some inside baseball for you… Do you use signal messenger." | EFTA01618741 |
| 4 Mar 2017 | Epstein: "Likely to be third economy in 2030. Trust issues - blue water navy - Russia? - next admin - corruption- more only on signal." Ambani: "In delhi wth........ nxt ambassador to india." Epstein: "I've gotten full download. Your focus is perfect. Defense etc. nationalism Hollywood not viewed positive." Ambani: "Blue water will email u paper soon. Defense is key. Mtngs to be in nyc preferred and not dc as advised." | EFTA01618741 |
| 5–8 Mar 2017 | Epstein offers Barak in Paris on the 23rd and a seat at his 5 May UN foreign-ministers dinner ("you can get quality time with your choice"); Ambani: "Our pm goin to telaviv in july first ever by indian pm in our history. April mtngs in usa?" Dinner set at 22 avenue Foch; Epstein: "Are you sure your father was not part Jewish? ;)" Ambani: "I went to a jewish school." | EFTA01618747 |
| 9 Mar 2017 | Ambani: "Can david petreaus be amb to india?… Amb to India is key." Epstein: "I'll ask… If you want a private dinner with head of NATO I will organize, but not attend." Epstein: "Woody Johnson ambassador to London… most russia will be done backchannel." | EFTA01618751, EFTA01209003 |
| 11–12 Mar 2017 | Ambani cancels the Barak dinner for Hollande ("Cancel him."). Epstein: "Told your ambassador, not front burner. Visit this week with Saudi." | EFTA01618757 |
| 16 Mar 2017 | **Ambani: "Hello. Was in delhi. Leadership wld like ur help for me to meet jared and bannon asap. Pl advise. Likely visit to dc by pm in may to meet donald. Also assitance on that."** Epstein: "steve and jared are meeting 15 people a day… state dept is way understaffed. MBS s meeting took time to set and basically a waste of time.. though photo op was what they wanted.. you should meet with tom barrack… wash more formal and under heavy watch. new york more relaxed… do you have an ask?" Epstein then emails Barrack about Ambani "coming to new york first week april." | EFTA01618757 pp.3–5; EFTA01052246 |
| 29 Mar 2017 | Ambani: "The white hse announced yday pm modis trip to dc. Can u tell me whn and the dates?" Epstein: "Im told it is a part of israel strategy… buy india in reality is limited… IT- yes, jet engines no." Ambani: "Pm visiting israel on 5 6 jul then 78 in hamburg for g20 whr he will meet donald." Epstein: "discussions re israel strategy were dominating modi dates." Epstein routes him to Tom Pritzker (CSIS chairman) and Bill Burns (Carnegie). | EFTA01618764 |
| 12 Apr 2017 | Ambani: "the first hi ranking official from trump admin is visiting delhi. Nsa mcmaster… Pm to visit dc in june." Epstein: "He is currently focused on Isis terror, nuclear North Korea and Iran. Concerned about paki. What is your focus?" Ambani: "India pakistan defense." Epstein: "Do you have a wash lawyer?… They are conduits and required." | EFTA01618777 |
| 7 May 2017 | Epstein, after "white house yesterday": "trip will discuss moving the qatari base to saudi. saudi buying equipment. helping with jordan and egypt re israel./palestinians… russia seen as major provocateur." | EFTA01618777 p.2 |
| 7 Jun 2017 | Epstein: "Qatar complicating Israel deal. Gets punished. It's easy once you understand his priorities." Ambani: "Modi did well in St. Petersburg. Could play a giant role." | EFTA01618783 |
| 4–6 Jul 2017 | Epstein, as Modi lands in Israel: "Many finance people at my house. You would enjoy. If my google is a concern a large group of ministers blunts it." 6 Jul: **"Your guys performance was both clever and executed well. Good work."** Same day to "Jabor Y." (Qatar): "The Indian Prime minisiter modi took advice. and danced and sang in israel for the benefit of the US president. they had met a few weeks ago.. IT WORKED. !" | EFTA01618783 p.3; EFTA01041630 |
| 8 Jul 2017 | Larry Summers: would you still say Trump is better than Hillary? Epstein: "yes, defintley india israel. for example great and all his doing." Summers: "Ur nuts. India he hasn't done anything important. Israel, he has accelerated lurch to unsustainable policy." | EFTA01041067 |
| 25 Jul 2017 | Epstein: "in sept you can help choose what country heads you would like to have" (UNGA week at his house). | EFTA01618783 p.4 |
| Jan 2018 | Epstein sends Ambani a signed copy of *Fire and Fury* "by both bannon and Wolfe… There are only 5." | EFTA01618790 |
| **20 Apr 2019** | Ambani, four months before Epstein's arrest and during Reliance ADA's default crisis: **"How can u help to arrange financing at corporate level?… Workin on arranging upto 750 mill usd at personal level against listed shares as security and pic structure 5 yr money. How can u help."** Epstein: "Value of listed shares? Loans are difficult. Other structures should be considered.. I assume listed share history is not pretty.. more like guarantees. Sale buybacks. Options in stead of pic… Pic structures are also complex for tax purposes." | EFTA00784521 pp.10–13 |
| 20–24 May 2019 | Reliance Group "Chairman Secretariat" (relianceada.com) confirms "Mr. Anil Ambani will come see Jeffrey today at 4:30pm, 9 East 71st." 20 May, Epstein to Bannon: "modi sending someone to see me on thurs." 24 May (the day after Modi's landslide): Epstein to Bannon: "really interesting modi meeting, he won with HUGE mandate. his guy said that no one in wash speaks to him however his main enemy is CHINA! and their proxy in the region pakistan. they will host the g20 in 22.. totally buys into your vision"; "you should meet with modi. when can you do it?"; "modi on board"; "my guy said to tell you that you are missing a great opportunity, look at your underwear. it either says made in china or made in india." Bannon: "I'm doing a one hour show for India on Modi while here-- bringing American Hindu guys with us." To Ambani: "i think mr modi might enjoy meeting steve bannon, you all share the china problem." Ambani: "Sure." | EFTA02285287, EFTA00495653, EFTA02286090, EFTA01616098, EFTA01615873 pp.1–3, EFTA01616610 |

Reading: Ambani used Epstein as a Washington fixer for Modi-era defence and diplomatic access (ambassador choice, NSA, Kushner/Bannon, Trump visit) and, by 2019, as a source of personal financing. Epstein's own words were "Defense is key" and "what are you willing to GIVE." Nothing shows Modi or the Indian government dealing with Epstein directly; "Leadership" is Ambani's word and he does not say whose. The Ministry of External Affairs (31 Jan 2026): "trashy ruminations by a convicted criminal." Ambani and Reliance have not responded. Context the file doesn't contain but matters: Reliance Defence's 2016 Rafael (Israel) missile joint venture and the 2016 Dassault Rafale offset, which is what "India relationship and defense cooperation" and the Israel-strategy chatter sit on top of.

**Hardeep Singh Puri (BJP; minister from 2017) (A).** 7 Jun 2014, Epstein to Summers: "in ny sunday at house, Ehud,, hardeep puri,,former head of counter terrorism u.n., Kevin Rudd, Woody, joi ito." 13 Nov 2014, Puri to Epstein and Reid Hoffman, "Greetings from a friend in New Delhi": a three-page pitch on "Digital India," "Make in India," LinkedIn's Indian market and Modi's rural broadband plan, "in order to endorse Jeff's view that the visit to India be undertaken earlier rather than later." Oct 2014 Epstein: "did reid meeting happen?" Dec 2014 Puri: "let me know when you are back from your exotic island." (EFTA00990920, EFTA00688056, EFTA00997875, EFTA02599500). Puri joined the BJP in 2014 and entered Modi's cabinet in 2017; the contact predates both.

**Modi/Jaitley as a target (A).** 5 Jun 2014, Epstein to Tom Pritzker: "should we do india together, jaitley and modi." Pritzker: "You will HATE India. I will be amused by your reaction." (EFTA01749742.)

**Mukesh Ambani (B-).** Oct 2010 Epstein forwards the Antilia story ("now that's a freaking HOUSE"). Dec 2015 Summers: "Been in Mukesh Ambani s house. Yours looks like slum in comparison." Feb 2017 Epstein asks Deepak Chopra "do you know anil ambani?"; Chopra: "Yes and his wife Tina. Also Mukesh Ambani. Why?"; Epstein to another contact: "Are you friendlier with Mukesh or Anil ambani." No direct Mukesh contact found. (EFTA02417793, EFTA00636107, EFTA00677730, EFTA02658010.)

**Hinduja (A, one item).** 6 Mar 2015, David Stern to Epstein: "Can I talk to Sanjay Hinduja, owner of Gulf Oil Limited, about API? If yes: what are the deal parameters? Acquire 100%." Epstein: "Yes talk." (EFTA02510122, EFTA02510187.)

**Deepak Chopra (A).** Regular contact 2017–18: dinners at 9 E 71st, a Saudi trip debrief (May 2017, "Princess Ameera"), "Connected Car/Health Sensors" synergy (Jun 2018), Chopra arranging meetings for Epstein (Jan 2018). Chopra was the person Epstein first asked about Anil Ambani.

**Nothing found (checked):** Adani (only a 2024 SEC-indictment news clip and an Economist piece); Tharoor, Jaishankar, Kejriwal, Rahul and Sonia Gandhi, Jaitley (press clippings and UN panel programmes only); Doval (all hits are a "Mariana Doval"); RSS, VHP, Hindutva (press clippings on Modi's RSS background; "VHP" is an aviation waypoint); Mallya (a Gates Foundation polio officer, Apoorva Mallya, and one conference list); Mittal, Tata, Wadia, Birla, Jindal, Piramal, Kotak, Chandra, Goyal, Ratan Tata, Nilekani (lists, press, or false positives). The Indian National Congress, as a party, does not appear in any correspondence. Bannon's "bringing American Hindu guys with us" (May 2019) is the only RSS-adjacent operational line, and it is Bannon's, not Epstein's.

## 9. Negative findings (checked, not found)

Searched across all 2.9M pages:

| Term | Docs | What the hits are |
|---|---|---|
| Al-Yamamah | 17 | Press clippings about Prince Andrew; none mention Epstein's role |
| Norinco | 4 | Press clippings |
| Rickenbacker / Southern Air Transport | 23 / 0 | An MCC guard named Rickenbacker; a Miami causeway; "Southern Trust" entities. **No** SAT/Columbus material |
| Hashemi (Cyrus) | 0 of 58 | All Iranian politicians, a contact Jalila Hashemi, a FedEx signature |
| Iran-Contra | 36 | Press clippings; a Wikipedia printout FBI collected; the 2023 JPMorgan complaint |
| Ben-Menashe | 3 | Same complaint; press |
| Khashoggi (Adnan) | 1 of 115 | One Wikipedia printout; the rest are Jamal Khashoggi (2018) |
| "belonged to intelligence" | 75 | All quoting the 2019 Daily Beast story, plus FD-1023 |

Drop Site's Dec 2025 piece on Iran-Contra planes at Wexner's Rickenbacker base rests on journalist Bob Fitrakis relaying what unnamed Franklin County and Ohio IG officials told him in the 1990s; the article itself cites no document naming Epstein in connection with the planes. Grade C.

---

## 10. Leads worked — results

| # | Lead | Result | Status |
|---|---|---|---|
| 1 | "Ehud Barak" on Epstein's plane 1999–2003 | **Refuted.** Rodgers' signed logbook has no flights on the claimed dates and no Barak anywhere. The aggregator entries are phantoms. | Closed |
| 2 | Marius Robert Fortelni | See §4a. Passport is a genuine 21 May 1982 Vienna-issued document with Epstein's photo in place of a real man's; Saudi business visa 25 May 1982; Dhahran trip 29 May–16 Jun 1982; last stamp Oct 1983. FBI planned to call Fortelni 16 Jul 2019; no interview in the release. Austrian Foreign Ministry says no embassy ever inquired (contradicting the SDNY email); Austrian prosecutors opened a forgery case and closed it on his death. Fortelni himself has never been interviewed on record. | Open: interview Fortelni; FOIA FBI 302 for July 2019; ask Austrian Interior Ministry (4387/AB said "Ja" to US contact) what the contact was |
| 3 | Koren wire | **$10,000**, "10k personal," from Epstein's own Deutsche Bank account to Koren's Citibank account, Feb 2015; collected as a bank card via a hotel-package errand Barak arranged. | Closed on amount; open on purpose |
| 4 | Israeli Mission security at 301 E 66th | 23 documents: Rafi Shlomo signs as "Director of Protective Service, Permanent Mission of Israel to the U.N. & Consulate General of Israel in New York" (dps@newyork.mfa.gov.il), runs background checks on Epstein's maids and staff Jan 2017–Aug 2017 ("Jeffrey Epstein hired a new maid who will also help clean Ehud's apartment… so you may do a background check"); alarm arm/disarm exchanges with Nili Barak continue to May 2019. Neither Barak nor the Mission has responded to any outlet; no Israeli government statement exists. | Open: formal request to Israeli MFA and the Mission; NYPD foreign-mission liaison records |
| 5 | Wexner Foundation → Barak | Wexner under oath: "Shocked," "No" to any payment to a former PM, and conceded the 2006 chain shows Epstein deciding a grant "without my knowledge." 990s not pulled (ProPublica blocks scripts). | Open: 990s 2004–06 in a browser; foundation's Feb 2020 "independent review" |
| 6 | Carbyne cap table | Documented: Sum (E.B.) 2015 LP; Southern Trust $1M wire 16 Mar 2015; 66.67% preferred rights; ~13% of Carbyne in 2019 with warrants to 26%. Axon paid $625M (closed Q1 2026). Who received Southern Trust's share is not public; CEO says estate held no stock. | Open: estate's 2019–21 accounts; Israeli Registrar of Partnerships filing for Sum (E.B.) 2015 |
| 7 | Classified items | Three serials still withheld, two from "another government agency," one shared with a redacted foreign partner (b7D). Serial 684 (declassified) = the "Israeli state-sponsored… extortion operation" FD-1023. Phang v. Blanche (D.D.C. 26-cv-01417, Sullivan J.): PI granted 25 Jun 2026; motion to compel granted 16 Sep 2026; in-camera review ordered 25 Jul; DOJ appeals pending (D.C. Cir. 26-5299, 26-5334); no special master appointed as of the docket read (last entry 19 Sep 2026; page 2 of docket unread). | Open: target the two OGA serials by number |
| 8 | Towers Financial DOJ file | Not in release; nothing further obtainable without FOIA (SDNY/EDNY 1993–96, US v. Hoffenberg). | FOIA |
| 9 | jeeproject@yahoo.com | DDoSecrets: ~18,700 emails + 2,200 attachments, 2002–2019, distributed by torrent only (torrents.ddosecrets.org); direct listing returns 404. Not pulled here. | Open: torrent it, grep Barak/Koren/Leese/Peres/Fortelni |

**New lead surfaced by this pass:** the May–June 1982 Saudi trip. Epstein, 29, one year out of Bear Stearns, travels to Dhahran on a Saudi business visa sponsored by a Saudi trading firm, under a borrowed Austrian identity listing a Dammam residence. That is the only documented Gulf activity in the entire 1980s record and it predates every date Hoffenberg gives. Identify the sponsor firm from the visa page image (EFTA00021627 p.5, Arabic), and ask Fortelni whether he, or his Saudi employer, knew Epstein.

---

## 11. Sources

Primary (all at `https://epstein-data.com/<ID>`): EFTA00090314 (FD-1023 Oct 2020); EFTA01683612 (FD-1023 Dec 2021); EFTA00021627, EFTA00014572, EFTA01656330, EFTA00021576, EFTA00014478 (passport); EFTA01106124 (Hoffenberg memo); EFTA01249848, EFTA01249854 (Zadok/Wexner Foundation); EFTA00866069, EFTA01001753, EFTA01116578 (Reporty); EFTA00688357 (Koren bank); EFTA00365307, EFTA01020716, EFTA02648350 (Koren stays); EFTA00331291, EFTA02265957, EFTA02284739 (alarm/consulate); EFTA02612116 ("dont work for mossad"); EFTA02846680 (Maxwell–Blanche transcript); EFTA00907543 (dog that hasn't barked); EFTA02840124 (driver on Mar-a-Lago); EFTA00152148 (Yahoo records); EFTA02822837 (JPM complaint).

Press and secondary: CBS News, "What's missing from the Epstein files" (upd. 19 Jun 2026) and "Classified material missing" (28 Oct 2026); Forbes, Brewster, 10 Feb 2026; Al Jazeera 9 Feb, 19 Feb (×2), 16 Jul 2026; Times of Israel 12 Feb 2026; The Week 15 Feb 2026; NBC 14 Feb 2026; Drop Site 19 Dec 2025, 18 Feb 2026; Iran International 4 Feb 2026; Time timeline (Nov 2025, upd. Mar 2026); NPR/NBC/CNBC 17 Dec 2026 (veto override); helloitsmia.substack.com 27 Feb 2026; rhowardstone/Epstein-research (GitHub) gap analyses; House Oversight, Acosta interview release 19 Sep 2025; JPost (Wexner Foundation statement).
