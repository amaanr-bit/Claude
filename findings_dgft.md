# Findings: India's arms and munitions exports to Israel and DGFT SCOMET/IMWG records

Compiled 8 Dec 2026 for The Reporters' Collective (India). All source files are saved under `docs/dgft/<task-number>/`.

**Rules for every section:**
- Figures appear only where a document states them, with the exact sentence, file and page.
- No estimates.
- Sites that blocked access, or required a login, CAPTCHA or payment, were not worked around. They are listed under "Not obtained".

The section text for each task is also kept in `docs/dgft/<n>/section*.md`.

## Task 1: Parliament — answers on arms/defence/SCOMET exports, Israel and Gaza (Oct 2023 onward)

**Method.** Searched on 8 Dec 2026, waiting 4 seconds between requests.

- **Lok Sabha:** the sansad.in question API (`api_ls/question/qetFilteredQuestionsAns`) for the 17th and 18th Lok Sabha.
  - Subject keywords: Israel, SCOMET, Defence Export(s), Export of Defence, Arms Export, Export of Arms, Ammunition, Gaza, Palestine, Export of Military, Munitions, Dual Use, Defence Production, Export(s), Arms, Weapon, Licence/License, Military.
  - Every Ministry of Defence question in the 17th Lok Sabha (855 records) and the 18th Lok Sabha (127 records).
- **Rajya Sabha:** the full-text question search (`rsdoc.nic.in/Question/Search_Questions`, which searches title, question and answer text) for sessions 262–275, i.e. December 2023 onward.
  - Terms: Israel, SCOMET, defence export(s), arms export, ammunition export, export authorisation/authorization, Gaza, military export, export defence, weapons/arms + Israel.
- **Rajya Sabha verbatim debate:** the official English verbatim for 5 Dec 2024, from the `api_rs/debate/date-wise-debate` route.
- **Files:** the Lok Sabha answers are saved in this folder. All 41 Rajya Sabha answers returned by the search are in `rs_answers/`. The raw search results (JSON) are in `search_logs/`.

**Coverage warning.** The Lok Sabha API returned only 127 Ministry of Defence questions for the whole 18th Lok Sabha (June 2024 onward) and only 42 for October 2023 to February 2024. Those numbers look far too low for a full record. Lok Sabha answers on defence exports may exist that this search did not return. See "Not obtained".

| Fact | Exact quote | File | Page | Link |
|---|---|---|---|---|
| EAM declined to give export figures to Israel for munitions-related items (Rajya Sabha Question Hour, 5 Dec 2024, supplementary to Starred Q 108, asked by Shri P.P. Suneer) | Question: "Sir, what is the amount of exports to Israel, since the beginning of the conflict, including equipments that aid in manufacturing weapons." Answer (Dr S. Jaishankar): "With regard to our exports to Israel, in particular, any export which is related, directly or indirectly, to munitions or militarisation is not the information that is in the public domain." | docs/dgft/1/RS266_Debate_English_Verbatim_05-12-2024.pdf | PDF p.38 (printed p.35) | https://cms.rajyasabha.nic.in/UploadedFiles/Debates/OfficialDebatesDatewise/English/266/5122024/EV%20%2005122024.pdf |
| Supplementary from Dr John Brittas on a Palestinian request to reconsider arms sales to Israel (same Question Hour) | "Is it a fact that Palestinian Authority's Minister of State on Foreign Affairs met our Ambassador, Ms. Renu Yadav, requesting to reconsider arms sales to Israel due to their usage against Palestinian civilians and also the need for international pressure on Israel to stop their violence on Gaza? If so, what has been the response of the Ministry?" | same | PDF p.41 (printed p.38) | same |
| EAM's reply: exports with military implications are decided on "national interest"; he cites the licensing process, Wassenaar, and Israel's national-security record (same Question Hour) | "Sir, the issue of India's exports, including India's exports of anything, which directly or indirectly has any military implications, is guided by our national interest and by our commitments to various regimes. So we are very responsible members of various international regimes, including the Wassenaar Arrangement. We have an export control and licensing process and we take decisions regarding any exports which is based on what we consider to be our national interest. Where Israel is concerned, it is a country with which we have a strong record of cooperation in national security. It is also a country that has stood by us at different moments when our national security was under threat. So, when we take any decision, we will bear in mind, obviously, the larger circumstances but we will, definitely, be driven by our national interest in this matter." | same | PDF p.42 (printed p.39) | same |
| Written statement to RS Starred Q 108: India's UNGA votes on Palestine | "Since the beginning of Israel- Hamas conflict, 13 resolutions concerning Palestine were brought in UNGA out of which India voted in favour in 10 resolutions and abstained on 3 resolutions." | same; also rs_answers/RS266_SQ108_2024-12-05.pdf | PDF p.33 (printed p.30) | same |
| Commerce Ministry states that defence goods exports are not in India's merchandise trade statistics (RS Starred Q 67, 8 Dec 2023, Piyush Goyal) | "Export of Defence Goods is not included in the Merchandise Trade Statistics of India." | docs/dgft/1/rs_answers/RS262_SQ67_2023-12-08.pdf | p.2 | https://sansad.in/getFile/annex/262/AS67.pdf?source=pqars |
| India-Israel defence cooperation named among the outcomes of the PM's Feb 2026 visit (LS UQ 4669, 20 Mar 2026) | "During the visit, the two leaders agreed to further strengthen cooperation, including in science and technology, innovation, research, critical and emerging technology, cyber security, agriculture, water management, entrepreneurship, defence, trade, economy and people-to-people exchanges." | docs/dgft/1/LS18_UQ4669_20-03-2026.pdf | p.2 | https://sansad.in/getFile/lsapps/loksabhaquestions/annex/187/AU4669_13UHSU.pdf?source=lsapps |
| Same answer: 16 agreements; relationship elevated | "The leaders decided to elevate the bilateral relationship to a "Special Strategic Partnership for Peace, Innovation & Prosperity". During the visit, 16 Agreements/Memoranda of Understanding/Protocols were also exchanged." | same | p.2 | same |
| India-Israel FTA terms of reference signed in Nov 2025 (LS UQ 2558, 16 Dec 2025) | "During the visit of Hon'ble Commerce and Industry Minister to Israel in November 2025, both sides signed the terms of reference (ToR) which shall guide the negotiations for the FTA between India and Israel." | docs/dgft/1/LS18_UQ2558_16-12-2025.pdf | p.1 | https://sansad.in/getFile/lsapps/loksabhaquestions/annex/186/AU2558_WKvQoc.pdf?source=lsapps |
| MoD says the DPEPP 2020 was never finalised (LS UQ 1070, 5 Dec 2025); this is the only Defence-ministry "export" answer the API returned since Oct 2023 | "Defence Production & Export Promotion Policy (DPEPP) 2020 was only at the draft stage and not finalised." | docs/dgft/1/LS18_UQ1070_05-12-2025.pdf | p.2 | https://sansad.in/getFile/lsapps/loksabhaquestions/annex/186/AU1070_TpHAgG.pdf?source=lsapps |
| MEA statement on Gaza (LS UQ 3610 "Foreign Policy towards Israel", 13 Mar 2026). This answer does not mention arms | "India's policy towards Palestine and Israel has been long-standing." … "India condemned the loss of civilian lives and called for a ceasefire, release of all hostages and peaceful resolution of conflict through dialogue and diplomacy and welcomed the Gaza Peace Plan." | docs/dgft/1/LS18_UQ3610_13-03-2026.pdf | pp.1–2 | https://sansad.in/getFile/lsapps/loksabhaquestions/annex/187/AU3610_3IBedS.pdf?source=lsapps |
| MEA answer to "aggression of Israel" question (LS UQ 3200, 13 Dec 2024). The answer does not address parts (d)–(e) separately | Question (d): "the decision of the Government of India on the aggression of Israel which has resulted in the killing of thousands of innocent people including children in Palestine". Answer: "India has strongly condemned the terror attacks on Israel on 7 October 2023 and also the loss of civilian lives in the ongoing Israel-Hamas conflict. India has called for a ceasefire, release of all hostages and peaceful resolution of conflict through dialogue and diplomacy." | docs/dgft/1/LS18_UQ3200_13-12-2024.pdf | pp.1–3 | https://sansad.in/getFile/lsapps/loksabhaquestions/annex/183/AU3200_0fI3Ra.pdf?source=lsapps |
| MEA answer, 2 Feb 2024 (LS UQ 48, "Indian Stand on Palestine"), asked whether India "extended its support to Israel" | "India has strongly condemned the terror attacks on Israel on 07 October 2023 and the loss of civilian lives in the ongoing Israel-Hamas conflict. We have called for restraint and de-escalation and emphasized peaceful resolution of the conflict through dialogue and diplomacy." | docs/dgft/1/LS17_UQ48_02-02-2024.pdf | p.1 | https://sansad.in/getFile/lsapps/loksabhaquestions/annex/1715/AU48.pdf?source=lsapps |

**Secondary source (located the exchange; not used for quotes):** The Wire, 6 Dec 2024, "Citing National Security, Jaishankar Declines to Provide Direct Answer on Arms Export to Israel", saved as docs/dgft/1/TheWire_Jaishankar_arms_export_Israel_RS.html. The quotes above come from the official verbatim. The Wire's wording ("munitions or military sense") differs from the official verbatim ("munitions or militarisation").

**Other answers saved and read, with no arms, export or licence content:**
- Lok Sabha: UQ 807 (7 Feb 2024, Red Sea and exports); UQ 102 (2 Feb 2024, defence ecosystem); UQ 742, 3128, 3423, 4749; SQ 81.
- Rajya Sabha: the 41 answers in `rs_answers/`, which cover Israel, Gaza, Palestine, Indian workers in Israel, and the trade impact of the Iran-Israel war. A grep found no arms, munitions or licence content in them beyond the rows above.

**Refusal wording.** The searches found no answer using the phrase "not in the interest of national security". The refusal found was "not the information that is in the public domain", given orally on 5 Dec 2024.

### Not obtained
- **Any Lok Sabha or Rajya Sabha answer giving SCOMET licence numbers (total, by year or by country) since Oct 2023.**
  - The Rajya Sabha full-text search for "SCOMET" over sessions 262–275 returned 0 records.
  - The Lok Sabha subject search for "SCOMET" returned 0 records in both the 17th and 18th Lok Sabha.
- **Any answer since Oct 2023 giving defence exports by country or naming destinations.**
  - None was returned by the APIs.
  - Ministerial statements reported in the press (about 90–92 countries; Rs 23,622 crore in 2024-25) are not parliamentary answers and were not used. Task 2 covers the official figures.
- **Possible gap in Lok Sabha coverage.** The Lok Sabha search API appears to return an incomplete set of Ministry of Defence questions for the 18th Lok Sabha (127 records).
  - A complete manual check, session by session, of the Defence Ministry answer lists for the 2024–2026 sessions was not done.
  - eparlib.sansad.in, the Lok Sabha digital library, did not respond to a connection test from this environment.
- **Lok Sabha verbatim debates (oral supplementaries) for Oct 2023 onward:** not searched. Only the Rajya Sabha verbatim for 5 Dec 2024 was retrieved.

### Contradictions with "already held" figures
- RS Starred Q 67 (8 Dec 2023) states: "Export of Defence Goods is not included in the Merchandise Trade Statistics of India."
- The TradeStat HS 93 figures already held come from the Commerce Ministry's merchandise trade data.
- So, on the ministry's own statement, the HS 93 series may not capture all defence-goods exports (for example, exports authorised by the Department of Defence Production). This is not a numerical contradiction. It is a caveat on what the HS 93 series covers.
