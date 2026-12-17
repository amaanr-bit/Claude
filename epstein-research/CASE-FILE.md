# Jeffrey Epstein and Israel — working case file

**Hypothesis under test:** Epstein operated as an access agent / intelligence broker for Israel, and the trafficking network doubled as a leverage ("honeypot") operation.

**Status:** working draft, 17 December 2026. Built from the DOJ Epstein Files Transparency Act (EFTA) corpus (1.43M documents / 2.9M pages, re-OCR'd Nov 2026), the House Oversight estate release, court records, and press. Every claim carries an evidence grade. Document IDs link to the page images at `https://epstein-data.com/<ID>`.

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
3. Epstein held a 1980s Austrian passport carrying the real identity of a living Austrian citizen (Marius Robert Fortelni, b. 1954, "residence: Dammam, Saudi Arabia") with his own photo, stamped for France, Spain, the UK and Saudi Arabia.
4. Two FBI confidential-source reports (Oct 2020; Dec 2021, the latter marked SECRET//NOFORN) record sources alleging Epstein was a "co-opted Mossad agent" "trained as a spy" under Barak, and "running an Israeli state-sponsored technology collection and extortion operation." The FBI recorded these; it did not corroborate them.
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
| 1982 (defence's date) | Obtains Austrian passport. **Name on it: Marius Robert Fortelni, DOB 30 Jul 1954, Vienna, "Manager," residence Dammam, Saudi Arabia, passport N 0376775**, Epstein's photo. FBI 2019 check: "the same information… is attributed to an Austrian citizen in Sentinel and DIVS records"; a Marius Fortelni living in Southampton NY, who says on his website he once lived in Saudi Arabia, was identified. Stamps: France, Spain, UK, Saudi Arabia (1980s). Defence filing: "expired 32 years ago… acquired… when hijackings were prevalent, in connection to Middle East travel… only to be presented to potential kidnapers, hijackers or terrorists." | **A** | EFTA00021627, EFTA01656330, EFTA00021576, EFTA00014478 |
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
| 1999–2000 (claimed) | Flight index lists "Ehud Barak" with Epstein and Maxwell on N212JE/N908JE: 2 Oct 1999 TEB→PBI, 22 Oct 1999 PBI→STT, 28 Oct 1999 STT→PBI, 20 Nov 2000 PBI→TEB, plus 2002–05. **Barak was sitting prime minister in Oct 1999.** Single aggregator source (epsteinexposed f-201/202/203/047), no source image, not found in any primary log page in the corpus, and contradicted by Barak's and Peres's account of a 2003 introduction. **Treat as unverified; highest-value lead in this file to check against the original Visoski pilot logs.** | **C** | flights/flight endpoint |
| 2000 Feb 6 | `littlestjeff@yahoo.com` created (Yahoo subscriber record). | A | EFTA00152148 |
| 2000 | Giuffre (then 16) recruited by Maxwell from the Mar-a-Lago spa; Epstein's driver testified to seeing it. | A | EFTA02840124 p.163–165 |
| 2001 | Epstein transfers ~$9M to the Wexner Foundation (per Zadok, below). | C | EFTA01249854 |
| 2002 Apr | Maxwell forwards Epstein "situation in Israel…MUST READ". Oct 2002 Melania's "Love, Melania" note to Maxwell. | A | EFTA02334436; EFTA00579769 |
| 2002 Nov | Trump: "I've known Jeff for fifteen years. Terrific guy." | B | NY Mag |
| 2002 Dec | Nicholas Leese emailing Epstein/Maxwell; Julian Leese visits NY 2013; Leese granddaughter's godfather; Nick Leese letter in 2003 birthday book. | A | EFTA00580219, EFTA00388568; Drop Site |

**Assessment of the pre-2003 period.** The only hard artefact pointing to covert-capable tradecraft is the Fortelni passport: a genuine identity of a real Austrian with Gulf residence, carried by Epstein with Gulf and European entry stamps. That is consistent with the defence's "kidnap insurance" story and equally consistent with something else; it is not consistent with a man who merely bought a fake. Everything about arms, Iran, Al-Yamamah and Southern Air Transport is testimony from two men with records of fabrication (Hoffenberg: 20-year fraud sentence; Ben-Menashe: tried in 1990 for selling planes to Iran, rejected as unreliable by the House October Surprise task force), and the DOJ corpus does not contain a single supporting document (§9).

---

## 5. The Barak thread, 2003–2019 (the documented core)

| Date | Event | Grade | Source |
|---|---|---|---|
| 2003 | Shimon Peres introduces Barak to Epstein at a Washington event (Barak's account). | B | Barak statements; Al Jazeera |
| 2004–06 | Wexner Foundation pays Barak ≈$2.3M for two commissioned studies (Israeli-Palestinian conflict; leadership); foundation later said only one was delivered "but the work justified the payment." Epstein was a trustee and, per Zadok, "signed personally on few of the transfers' forms." | A/B | JPost; EFTA01249848 |
| 2004 Nov | Epstein's office FedExes a package to London signed for by "J. Hashemi." (Jalila Hashemi is in his contacts; no evident link to Cyrus Hashemi.) | A | EFTA01315592 |
| 2011 Apr 2 | Epstein to Maxwell: "that dog that hasn't barked is trump.. virginia spent hours at my house with him,, he has never once been mentioned. police chief. etc. im 75% there". | A | EFTA00907543 |
| 2012 Oct | Barak arranges medical appointment in NY for Yoni Koren through Epstein's assistant. | A | EFTA02316023 |
| 2013 Feb 7–22 | "Yoni Koren to stay in Apt. 10B" (Epstein calendar); Koren was then bureau chief at Israel's Ministry of Defense. Further stays Oct 2014, Sep 2015, Sep–Oct 2017, Oct 2018, Mar 2019. | A | EFTA00365307, EFTA02648350, EFTA01020716, EFTA02632898 |
| 2013 Sep | Calendar: lunch with Barak & Joel Klein; dinner "Terje [Rød-Larsen] and Ehud"; Epstein brokers Barak meetings with Mort Zuckerman, Larry Summers, Landon Thomas (NYT). | A | EFTA02128207, HOUSE_OVERSIGHT_001325 |
| 2013 Oct | Hoffenberg memo demands $50M from Epstein, says the "Leese Family" overseas contracts are "vital" to Epstein's fund and that "Hoffenberg not Epstein has the key relationship with the Leese Family." | A (that he wrote it) / C (content) | EFTA01106124 |
| 2014 Jan 26 | "Fly Ehud Barak from PB, Galaxy Aviation, to Tampa." | A | EFTA00375481 |
| 2014 Oct | Nili Priell Barak sends Epstein a draft op-ed; he edits it. | A | Al Jazeera |
| 2014 Dec–2015 Jan | Reporty Homeland Security (later Carbyne). Barak to Epstein and Darren Indyke: "I strongly recommend that we approve it… basically cover our needs for control of it." Lawyers: Udi Knaani (FWMK, Tel Aviv), Nicole Junkermann; option grant to Ergo (E.B. 2014) Ltd. Forbes (10 Feb 2026): Epstein's $1M was hidden behind a holding company Barak set up; Carbyne's CEO says he never knew. Carbyne later chaired by Barak with ex-Unit 8200 head Pinchas Buchris on the board. | **A** | EFTA00866069, EFTA01001753, EFTA01116578, EFTA02703451 |
| 2015 Feb 22 | Barak to Epstein, subject "Yoni acc. Info": "Citibank, Itzhak Koren, Routing… Account…" | **A** | EFTA00688357 |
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

## 10. Open leads, in order of value

1. **The 1999–2000 "Ehud Barak" flight entries.** Get the original Visoski/Rodgers pilot logs (Maxwell trial exhibits; in DS files and the 2024 Giuffre unsealing) for 2 Oct, 22 Oct, 28 Oct 1999 and 20 Nov 2000 and read the handwriting. If genuine, a sitting Israeli PM flew with Epstein and Maxwell to St Thomas, and the 2003 "Peres introduction" is false. If a transcription error, kill it.
2. **Marius Robert Fortelni.** A real Austrian, born 1954, who lived in Dammam and now Southampton NY; FBI located him in 2019 but the release has no interview. How did his identity end up on a passport with Epstein's photo in 1982, who issued it (prosecutors never determined genuine vs forged), and what was Epstein doing in Saudi Arabia in the 1980s?
3. **Koren's Citibank account.** What was wired after 22 Feb 2015, and for what. Ask Citibank SARs (the released SARs were re-released fully redacted).
4. **The Israeli Mission's role.** Rafi Shlomo and his successor cleared staff and controlled the alarm at a sex offender's building from 2016–19. FOIA/ask the Mission, the Israeli Foreign Ministry, and the NYPD (foreign-mission security liaison).
5. **Wexner Foundation 2004–06 payments.** The foundation's IRS 990s, the "research" deliverable, and the transfer forms Zadok says Epstein signed. Wexner's Feb 2026 deposition transcript if released.
6. **Carbyne cap table.** Barak's holding company for Epstein's $1M; Carbyne's sale to Axon (reported early 2026) — who got paid.
7. **Classified items.** The 25 Mar 2025 NSCOU email ("three documents… remain classified"; one "classified when see-through"). Push via the Phang litigation / Wyden.
8. **Towers Financial DOJ file (1990s)** — absent from the release; FOIA it; it's the only official record of Epstein's 1980s finances.
9. **jeeproject@yahoo.com** — DDoSecrets archive (~20,000 messages, 2003–2013); DOJ may never have obtained it. Search it for Barak, Koren, Leese, Peres.

---

## 11. Sources

Primary (all at `https://epstein-data.com/<ID>`): EFTA00090314 (FD-1023 Oct 2020); EFTA01683612 (FD-1023 Dec 2021); EFTA00021627, EFTA00014572, EFTA01656330, EFTA00021576, EFTA00014478 (passport); EFTA01106124 (Hoffenberg memo); EFTA01249848, EFTA01249854 (Zadok/Wexner Foundation); EFTA00866069, EFTA01001753, EFTA01116578 (Reporty); EFTA00688357 (Koren bank); EFTA00365307, EFTA01020716, EFTA02648350 (Koren stays); EFTA00331291, EFTA02265957, EFTA02284739 (alarm/consulate); EFTA02612116 ("dont work for mossad"); EFTA02846680 (Maxwell–Blanche transcript); EFTA00907543 (dog that hasn't barked); EFTA02840124 (driver on Mar-a-Lago); EFTA00152148 (Yahoo records); EFTA02822837 (JPM complaint).

Press and secondary: CBS News, "What's missing from the Epstein files" (upd. 19 Jun 2026) and "Classified material missing" (28 Oct 2026); Forbes, Brewster, 10 Feb 2026; Al Jazeera 9 Feb, 19 Feb (×2), 16 Jul 2026; Times of Israel 12 Feb 2026; The Week 15 Feb 2026; NBC 14 Feb 2026; Drop Site 19 Dec 2025, 18 Feb 2026; Iran International 4 Feb 2026; Time timeline (Nov 2025, upd. Mar 2026); NPR/NBC/CNBC 17 Dec 2026 (veto override); helloitsmia.substack.com 27 Feb 2026; rhowardstone/Epstein-research (GitHub) gap analyses; House Oversight, Acosta interview release 19 Sep 2025; JPost (Wexner Foundation statement).
