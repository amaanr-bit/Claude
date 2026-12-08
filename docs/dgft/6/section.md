## Task 6: Israel's own import data for HS Chapter 93 from India, 2022-2025, with India's mirror data

**Method.** Searched on 8 Dec 2026. Fetches were spaced at least 4 seconds apart.
- **Israel CBS (cbs.gov.il):** tried four times: www.cbs.gov.il English home, the Foreign Trade subject page, apis.cbs.gov.il, and http://www.cbs.gov.il. Every attempt was unreachable (see Not obtained).
- **Israel Tax Authority (gov.il):** blocked by a Cloudflare challenge.
- **UN Comtrade:** the Israeli-reported data came from the public API at comtradeapi.un.org. It needs no key. Comtrade's metadata says it gets Israel's data from the Israel Central Bureau of Statistics. Endpoints used:
  - `/public/v1/preview/C/A/HS` for annual HS (H6) data by calendar year;
  - `/getMetadata` for reporter notes;
  - `/getDA` for data availability.
- **Queries run (2022-2025):**
  - (a) Israel imports from India (reporter 376, partner 699, flow M). Codes asked for: chapter 93 total and every HS 6-digit code 9301xx-9307xx.
  - (b) Mirror: India exports to Israel (reporter 699, partner 376, flow X), same codes.
  - (c) Israel imports of codes 93, 9305 and 9306 from all partners.
  - (d) Israel imports of 93 and 9301-9307 from World.
- **URL template for (a):** `https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=376&period=<YEAR>&partnerCode=699&flowCode=M&cmdCode=930100,930120,930190,930200,930310,930320,930330,930380,930400,930510,930520,930521,930529,930591,930599,930610,930621,930629,930630,930690,930700,93&includeDesc=true`
  - (b) is the same with `reporterCode=699&partnerCode=376&flowCode=X`.
- **Values** are US dollars. Comtrade field `primaryValue` is CIF for Israeli imports and FOB for Indian exports. Net weight is in kg. Comtrade years are calendar years, not Indian financial years.
- **WITS:** the "Israel Product Imports from India 2023" page was saved, but its table loads by JavaScript and the saved HTML contains no figures. ITC Trade Map was not used because it needs a login.
- **Quote format:** each quote below is the Comtrade data row as given, cut down to the named JSON fields and values.

### A. Israel-reported imports from India (source: Israel CBS via UN Comtrade)

| Fact | Exact quote | File | Page | Link |
|---|---|---|---|---|
| 2022 Israel imports from India, HS 93 total: US$2,128,000 | `"refYear":2022, "reporterDesc":"Israel", "flowDesc":"Import", "partnerDesc":"India", "cmdCode":"93", "cmdDesc":"Arms and ammunition; parts and accessories thereof", "primaryValue":2128000.0, "netWgt":0.0, "qtyUnitAbbr":"N/A", "qty":0.0, "isReported":false` | docs/dgft/6/comtrade_preview_Israel_imports_from_India_HS93_AG6_2022.json | n/a (JSON) | comtradeapi.un.org URL (a), period=2022 |
| 2022 HS 930510: US$1,956,000; 11,220.094 kg | `"refYear":2022, "reporterDesc":"Israel", "flowDesc":"Import", "partnerDesc":"India", "cmdCode":"930510", "cmdDesc":"Firearms; parts and accessories, of revolvers or pistols", "primaryValue":1956000.0, "netWgt":11220.094, "qtyUnitAbbr":"kg", "qty":11220.094, "isReported":true` | same file | n/a | same |
| 2022 HS 930599: US$167,000; 1,651.963 kg (the only year Israel reports 930599 from India) | `"refYear":2022, "reporterDesc":"Israel", "flowDesc":"Import", "partnerDesc":"India", "cmdCode":"930599", "cmdDesc":"Firearms; parts and accessories, of firearms other than the military weapons of heading 9301", "primaryValue":167000.0, "netWgt":1651.963, "qtyUnitAbbr":"kg", "qty":1651.963, "isReported":true` | same file | n/a | same |
| 2022 HS 930700: US$5,000; 124.471 kg | `"refYear":2022, ... "cmdCode":"930700", "cmdDesc":"Arms; swords, cutlasses, bayonets, lances and the like, parts thereof and scabbards and sheaths therefor", "primaryValue":5000.0, "netWgt":124.471, "qtyUnitAbbr":"kg", "qty":124.471, "isReported":true` | same file | n/a | same |
| 2023 HS 93 total: US$2,060,000 | `"refYear":2023, "reporterDesc":"Israel", "flowDesc":"Import", "partnerDesc":"India", "cmdCode":"93", ..., "primaryValue":2060000.0, "netWgt":0.0, "qtyUnitAbbr":"N/A", "qty":0.0, "isReported":false` | docs/dgft/6/comtrade_preview_Israel_imports_from_India_HS93_AG6_2023.json | n/a | URL (a), period=2023 |
| 2023 HS 930510: US$2,036,000; 10,999.544 kg | `"refYear":2023, "reporterDesc":"Israel", "flowDesc":"Import", "partnerDesc":"India", "cmdCode":"930510", "cmdDesc":"Firearms; parts and accessories, of revolvers or pistols", "primaryValue":2036000.0, "netWgt":10999.544, "qtyUnitAbbr":"kg", "qty":10999.544, "isReported":true` | same file | n/a | same |
| 2023 HS 930700: US$24,000; 608.496 kg | `"refYear":2023, ... "cmdCode":"930700", ..., "primaryValue":24000.0, "netWgt":608.496, "qtyUnitAbbr":"kg", "qty":608.496, "isReported":true` | same file | n/a | same |
| 2024 HS 93 total: US$2,782,000 | `"refYear":2024, "reporterDesc":"Israel", "flowDesc":"Import", "partnerDesc":"India", "cmdCode":"93", ..., "primaryValue":2782000.0, "netWgt":0.0, "qtyUnitAbbr":"N/A", "qty":0.0, "isReported":false` | docs/dgft/6/comtrade_preview_Israel_imports_from_India_HS93_AG6_2024.json | n/a | URL (a), period=2024 |
| 2024 HS 930510: US$2,777,000; 14,038.538 kg | `"refYear":2024, "reporterDesc":"Israel", "flowDesc":"Import", "partnerDesc":"India", "cmdCode":"930510", "cmdDesc":"Firearms; parts and accessories, of revolvers or pistols", "primaryValue":2777000.0, "netWgt":14038.538, "qtyUnitAbbr":"kg", "qty":14038.538, "isReported":true` | same file | n/a | same |
| 2024 HS 930700: US$5,000 (no weight) | `"refYear":2024, ... "cmdCode":"930700", ..., "primaryValue":5000.0, "netWgt":null, "qtyUnitAbbr":"N/A", "qty":0.0, "isReported":true` | same file | n/a | same |
| 2025 HS 93 total: US$1,241,000 | `"refYear":2025, "reporterDesc":"Israel", "flowDesc":"Import", "partnerDesc":"India", "cmdCode":"93", ..., "primaryValue":1241000.0, "netWgt":0.0, "qtyUnitAbbr":"N/A", "qty":0.0, "isReported":false` | docs/dgft/6/comtrade_preview_Israel_imports_from_India_HS93_AG6_2025.json | n/a | URL (a), period=2025 |
| 2025 HS 930510: US$1,228,000; 6,578.656 kg | `"refYear":2025, "reporterDesc":"Israel", "flowDesc":"Import", "partnerDesc":"India", "cmdCode":"930510", "cmdDesc":"Firearms; parts and accessories, of revolvers or pistols", "primaryValue":1228000.0, "netWgt":6578.656, "qtyUnitAbbr":"kg", "qty":6578.656, "isReported":true` | same file | n/a | same |
| 2025 HS 930700: US$13,000 (no weight) | `"refYear":2025, ... "cmdCode":"930700", ..., "primaryValue":13000.0, "netWgt":null, "qtyUnitAbbr":"N/A", "qty":0.0, "isReported":true` | same file | n/a | same |
| Israel reported no 9301, 9306 or 930599 imports from India in 2023-2025 | All codes 9301xx-9307xx were requested. The API returned only the rows above: count 3 for each of 2023, 2024 and 2025, and count 4 for 2022. | the four files above | n/a | URL (a) |

### B. Israel-reported Chapter 93 imports from all partners and from World (context for possible suppression)

| Fact | Exact quote | File | Page | Link |
|---|---|---|---|---|
| Israel HS 93 imports from World, 2022: US$30,307,000 | `refYear 2022, cmdCode "93", partnerDesc "World", primaryValue 30307000.0` | docs/dgft/6/comtrade_preview_Israel_imports_HS93_all_partners_2022.json | n/a | `.../preview/C/A/HS?reporterCode=376&period=2022&flowCode=M&cmdCode=93,9305,9306&includeDesc=true` |
| 2023 from World: US$50,491,000 (India US$2,060,000; USA US$23,736,000) | `refYear 2023, cmdCode "93", partnerDesc "World", primaryValue 50491000.0` / `partnerDesc "USA", primaryValue 23736000.0` / `partnerDesc "India", primaryValue 2060000.0` | ..._all_partners_2023.json | n/a | same, period=2023 |
| 2024 from World: US$67,881,000 (USA US$37,098,000; Panama US$19,021,000; India US$2,782,000) | `refYear 2024, cmdCode "93", partnerDesc "World", primaryValue 67881000.0` | ..._all_partners_2024.json | n/a | same, period=2024 |
| 2025 from World: US$28,581,000 (USA US$14,646,000; India US$1,241,000) | `refYear 2025, cmdCode "93", partnerDesc "World", primaryValue 28581000.0` | ..._all_partners_2025.json | n/a | same, period=2025 |
| Israel reports no 9301 (military weapons) or 9306 (ammunition) imports from any partner, 2022-2025. World rows exist only for 9302, 9303, 9304, 9305 and 9307. | 2023 example: `9302 World 33646000; 9303 World 251000; 9304 World 1264000; 9305 World 14736000; 9307 World 594000`. No row for 9301 or 9306 in any year, and no 9306 row for any partner in queries (c). | docs/dgft/6/comtrade_preview_Israel_imports_HS9301-9307_4digit_World_2022.json ... _2025.json | n/a | `.../preview/C/A/HS?reporterCode=376&period=<Y>&partnerCode=0&flowCode=M&cmdCode=93,9301,9302,9303,9304,9305,9306,9307&includeDesc=true` |
| Israel's Comtrade data come from the Israel CBS, under the "Special" trade system, with imports valued CIF and partner recorded as origin | `"reporterDescription":"Israel", ... "tradeSystem":"Special", ... "importValuation":"CIF", ... "importPartnerCountry":"Origin", ... "publicationNote":"Revised Data: Data for this period was published before; the revised data was collected from Israel Central Bureau of Statistics on 27 Aug 24."` | docs/dgft/6/comtrade_metadata_Israel_2023.json (also _2022, _2024, _2025) | n/a | `https://comtradeapi.un.org/public/v1/getMetadata/C/A/HS?reporterCode=376&period=2023` |
| A secondary aggregator carries an IMF IFS series for Israeli imports labelled "excluding Military Goods". This is a lead only. It is not a CBS document and does not mention HS 93. | `"name":"Israel IL: Imports: cif: excluding Military Goods", "description":"IL: Imports: cif: excluding Military Goods data was reported at 65.805 USD bn in 2016. ... IL: Imports: cif: excluding Military Goods data remains active status in CEIC and is reported by International Monetary Fund.` | docs/dgft/6/ceic_israel_trade_statistics_annual.html | n/a | https://ceicdata.com/en/israel/trade-statistics-annual |

No Comtrade metadata note for Israel mentions confidential or suppressed Chapter 93 data. None of the downloaded files contains an explicit official statement that Israel suppresses Chapter 93 data.

### C. MIRROR (for comparison): India-reported exports to Israel, as shown in UN Comtrade (source: India Ministry of Commerce and Industry via Comtrade). These are calendar years, valued FOB.

| Fact | Exact quote | File | Page | Link |
|---|---|---|---|---|
| MIRROR 2022 India to Israel, HS 93 total: US$93,729,515 | `"refYear":2022, "reporterDesc":"India", "flowDesc":"Export", "partnerDesc":"Israel", "cmdCode":"93", ..., "primaryValue":93729515.359` | docs/dgft/6/comtrade_preview_India_exports_to_Israel_HS93_AG6_2022_MIRROR.json | n/a | URL (b), period=2022 |
| MIRROR 2022 930599: US$79,214,110.613; 46,210 kg | `"cmdCode":"930599", "cmdDesc":"Firearms; parts and accessories, of firearms other than the military weapons of heading 9301", "primaryValue":79214110.613, "netWgt":46210.0, "qtyUnitAbbr":"kg"` | same | n/a | same |
| MIRROR 2022 930510: US$10,199,033.274; 65,750 kg | `"cmdCode":"930510", ..., "primaryValue":10199033.274, "netWgt":65750.0` | same | n/a | same |
| MIRROR 2022, other codes | `930690 "Ammunition; n.e.c. in chapter 93" primaryValue 3684146.877`; `930591 primaryValue 354634.709, netWgt 2018.0`; `930700 primaryValue 47086.389`; `930520 primaryValue 28919.616, netWgt 316.0` | same | n/a | same |
| MIRROR 2023 HS 93 total: US$130,159,979 | `"refYear":2023, "reporterDesc":"India", "flowDesc":"Export", "partnerDesc":"Israel", "cmdCode":"93", ..., "primaryValue":130159979.299` | ..._2023_MIRROR.json | n/a | URL (b), period=2023 |
| MIRROR 2023 930599: US$110,825,948.345; 59,623 kg | `"cmdCode":"930599", ..., "primaryValue":110825948.345, "netWgt":59623.0, "qtyUnitAbbr":"kg"` | same | n/a | same |
| MIRROR 2023, other codes | `930510 primaryValue 10313643.021, netWgt 78579.0`; `930690 primaryValue 6628819.014`; `930629 "Ammunition; parts of shotgun cartridges" primaryValue 2391276.368, netWgt 19556.0` | same | n/a | same |
| MIRROR 2024 HS 93 total: US$56,538,204 | `"refYear":2024, ... "cmdCode":"93", ..., "primaryValue":56538204.216` | ..._2024_MIRROR.json | n/a | URL (b), period=2024 |
| MIRROR 2024, codes | `930599 primaryValue 25449024.576, netWgt 24859.0`; `930690 primaryValue 14976008.91`; `930510 primaryValue 10239981.649, netWgt 56703.0`; `930629 primaryValue 5059648.16, netWgt 47377.0`; `930591 primaryValue 741023.715, netWgt 766.0`; `930520 primaryValue 64865.979, netWgt 60.0`; `930700 primaryValue 7651.226` | same | n/a | same |
| MIRROR 2025 HS 93 total: US$48,451,872 | `"refYear":2025, ... "cmdCode":"93", ..., "primaryValue":48451872.015` | ..._2025_MIRROR.json | n/a | URL (b), period=2025 |
| MIRROR 2025, codes | `930690 primaryValue 20426238.847`; `930599 primaryValue 12562330.38, netWgt 220439.0`; `930510 primaryValue 5840789.649, netWgt 36233.0`; `930629 primaryValue 5567319.605, netWgt 49363.0`; `930630 "Ammunition; cartridges and parts thereof n.e.c. in heading no. 9306" primaryValue 4055193.534, netWgt 100252.006` | same | n/a | same |
| India's Comtrade source and trade system | `"tradeSystem":"General" ... "exportValuation":"FOB" ... "exportPartnerCountry":"Last Known Destination" ... "the new data was collected from Ministry of Commerce and Industry on 29 May 24."` (2023) | docs/dgft/6/comtrade_metadata_India_2023.json (also 2022, 2024, 2025) | n/a | `https://comtradeapi.un.org/public/v1/getMetadata/C/A/HS?reporterCode=699&period=2023` |

Note: in the India mirror files for 2023-2025, every row is flagged `"isReported":false, "isAggregate":true`. In the 2022 file, the 6-digit rows are `"isReported":true`.

### Not obtained
- **Israel CBS (cbs.gov.il) foreign trade tables, "Imports by country and commodity":**
  - The site was unreachable from this environment. https://www.cbs.gov.il/en/Pages/default.aspx and .../subjects/Pages/Foreign-Trade.aspx gave curl exit 52 (empty reply) on two attempts.
  - https://apis.cbs.gov.il gave exit 52.
  - http://www.cbs.gov.il/ gave HTTP 503.
  - No CBS document was obtained, so there is no CBS statement on confidentiality or exclusion of Chapter 93 or military imports.
- **Israel Tax Authority (gov.il):** HTTP 403, a Cloudflare "Attention Required!" challenge. I stopped there, per the rules.
- **The customs tariff site** (shaarolami-query.customs.mof.gov.il) was reachable but holds tariff rates only, not trade values. It was not pursued.
- **WITS:** the page loaded, but the HS-level table is rendered by JavaScript and the saved HTML has no figures. WITS draws on Comtrade data in any case.
- **ITC Trade Map:** needs a login, so it was not used.
- **Israel's national 8-digit detail and monthly 2025 data:** not obtained. The Comtrade preview returns HS 6-digit only.
- **Any official statement that Israel suppresses or confidentialises Chapter 93:** not found in any document obtained. The only related item is the secondary CEIC/IMF "excluding Military Goods" series label above.

### Contradictions with "already held" figures
- **Israel's own figures fit the journalist's US$1.2-2.8m under one code.** Israel's reported imports from India under 930510 ("parts and accessories, of revolvers or pistols") were US$1,956,000 (2022), US$2,036,000 (2023), US$2,777,000 (2024) and US$1,228,000 (2025). Israel reported 930599 from India only in 2022 (US$167,000) and nothing under 9306 in any year. So the large 9305.99 flow India reports is absent from Israel's reported data.
- **Comtrade mirror vs TradeStat.** These are not true contradictions: Comtrade uses calendar years and TradeStat uses April-March financial years.
  - HS 93: Comtrade CY2022 US$93.73m and CY2023 US$130.16m, against TradeStat FY2022-23 US$100.61m and FY2023-24 US$122.97m.
  - HS 9305.10: Comtrade 10.20, 10.31, 10.24 and 5.84 (US$m, CY2022-2025), against TradeStat 11.39, 11.12 and 7.88 (FY2022-23 to 2024-25).
  - Comtrade CY2025 HS 93 (`48451872.015`) equals, to two decimals in US$m, the journalist's TradeStat FY2025-26 figure of 48.45. This is recorded as given, with no interpretation.
- None found that directly conflicts.
