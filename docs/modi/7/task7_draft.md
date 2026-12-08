# Task 7 – Commerce Ministry (TradeStat / DGCI&S) import data: India's imports from Israel, HS 93, HS 8802, HS 8806

Draft compiled 8 Dec 2026. Source: TradeStat (Export Import Data Bank), Department of Commerce, data source DGCI&S Kolkata.

**Query used:** "Import :: Commodity wise all Countries", https://tradestat.commerce.gov.in/eidb/commodity_wise_all_countries_import (POST form: HS Code, Year, "Values in" = US $ Million or ₹ Crore). Each result page shows two FYs side by side (the selected FY and the one before it). For FY 2017-18, the figure comes from the "previous year" column of the 2018-2019 query. All other FYs use the "current year" column of that FY's own query. Where a FY shows up in two files (as current year in one and previous year in the next), the values in the two files match.

**Units:** the site offers only **US $ Million** and **₹ Crore**, not Rs lakh. Both are recorded below exactly as shown.

**"Total" column:** this is the "Total" row at the bottom of the country table, i.e. India's imports of that HS code from all countries. The page also has an "India's Total" row (all commodities) and a "%Share" row (the commodity's share of India's total imports). These are NOT Israel's share.

**Israel share column:** a DERIVED figure, computed by me as Israel value ÷ Total × 100 from the two numbers shown. It is not published by the site.

Link for every row: https://tradestat.commerce.gov.in/eidb/commodity_wise_all_countries_import (POST query; parameters are HS code, year and unit, as encoded in the file name). The site has no stable per-result URL. Files are saved in /home/user/Claude/docs/modi/7/.

Example of an exact source row (tradestat_import_HS93_allcountries_2019-20_USDmn.html, "Commodity:93 ARMS AND AMMUNITION; PARTS AND ACCESSORIES THEREOF.", Values in US $ Million, columns 2018-2019 | 2019-2020 | %Growth):
`19 | ISRAEL | 2.99 | 18.72 | 526.81` and `Total | 65.52 | 61.58 | -6.02`

## 1. Table by financial year

"blank cell" means the Israel row is present but the cell for that year is empty (no recorded value shown). "Israel not listed" means Israel does not appear among the countries for that HS code/year.

| FY | HS code | Imports from Israel (as shown) | Imports from all countries ("Total" row) | Israel share (DERIVED) | File |
|---|---|---|---|---|---|
| 2017-2018 | 93 | 0.15 US $ Million | 35.41 US $ Million | 0.4236% (0.15 / 35.41) | tradestat_import_HS93_allcountries_2018-19_USDmn.html |
| 2017-2018 | 93 | 0.95 ₹ Crore | 228.38 ₹ Crore | 0.4160% (0.95 / 228.38) | tradestat_import_HS93_allcountries_2018-19_RsCrore.html |
| 2018-2019 | 93 | 2.99 US $ Million | 65.52 US $ Million | 4.5635% (2.99 / 65.52) | tradestat_import_HS93_allcountries_2018-19_USDmn.html |
| 2018-2019 | 93 | 21.28 ₹ Crore | 457.15 ₹ Crore | 4.6549% (21.28 / 457.15) | tradestat_import_HS93_allcountries_2018-19_RsCrore.html |
| 2019-2020 | 93 | 18.72 US $ Million | 61.58 US $ Million | 30.3995% (18.72 / 61.58) | tradestat_import_HS93_allcountries_2019-20_USDmn.html |
| 2019-2020 | 93 | 133.52 ₹ Crore | 435.61 ₹ Crore | 30.6513% (133.52 / 435.61) | tradestat_import_HS93_allcountries_2019-20_RsCrore.html |
| 2020-2021 | 93 | 44.29 US $ Million | 69.10 US $ Million | 64.0955% (44.29 / 69.10) | tradestat_import_HS93_allcountries_2020-21_USDmn.html |
| 2020-2021 | 93 | 326.67 ₹ Crore | 508.96 ₹ Crore | 64.1838% (326.67 / 508.96) | tradestat_import_HS93_allcountries_2020-21_RsCrore.html |
| 2021-2022 | 93 | 99.94 US $ Million | 130.43 US $ Million | 76.6235% (99.94 / 130.43) | tradestat_import_HS93_allcountries_2021-22_USDmn.html |
| 2021-2022 | 93 | 744.04 ₹ Crore | 971.18 ₹ Crore | 76.6120% (744.04 / 971.18) | tradestat_import_HS93_allcountries_2021-22_RsCrore.html |
| 2022-2023 | 93 | 53.43 US $ Million | 114.86 US $ Million | 46.5175% (53.43 / 114.86) | tradestat_import_HS93_allcountries_2022-23_USDmn.html |
| 2022-2023 | 93 | 430.18 ₹ Crore | 916.39 ₹ Crore | 46.9429% (430.18 / 916.39) | tradestat_import_HS93_allcountries_2022-23_RsCrore.html |
| 2023-2024 | 93 | 70.89 US $ Million | 111.37 US $ Million | 63.6527% (70.89 / 111.37) | tradestat_import_HS93_allcountries_2023-24_USDmn.html |
| 2023-2024 | 93 | 586.16 ₹ Crore | 921.80 ₹ Crore | 63.5886% (586.16 / 921.80) | tradestat_import_HS93_allcountries_2023-24_RsCrore.html |
| 2024-2025 | 93 | 62.45 US $ Million | 118.56 US $ Million | 52.6738% (62.45 / 118.56) | tradestat_import_HS93_allcountries_2024-25_USDmn.html |
| 2024-2025 | 93 | 524.17 ₹ Crore | 998.35 ₹ Crore | 52.5036% (524.17 / 998.35) | tradestat_import_HS93_allcountries_2024-25_RsCrore.html |
| 2025-2026 | 93 | 37.66 US $ Million | 116.79 US $ Million | 32.2459% (37.66 / 116.79) | tradestat_import_HS93_allcountries_2025-26_USDmn.html |
| 2025-2026 | 93 | 332.85 ₹ Crore | 1,030.53 ₹ Crore | 32.2989% (332.85 / 1,030.53) | tradestat_import_HS93_allcountries_2025-26_RsCrore.html |
| 2017-2018 | 8802 | 0.08 US $ Million | 6,456.39 US $ Million | 0.0012% (0.08 / 6,456.39) | tradestat_import_HS8802_allcountries_2018-19_USDmn.html |
| 2017-2018 | 8802 | 0.50 ₹ Crore | 41,606.80 ₹ Crore | 0.0012% (0.50 / 41,606.80) | tradestat_import_HS8802_allcountries_2018-19_RsCrore.html |
| 2018-2019 | 8802 | 0.24 US $ Million | 7,137.69 US $ Million | 0.0034% (0.24 / 7,137.69) | tradestat_import_HS8802_allcountries_2018-19_USDmn.html |
| 2018-2019 | 8802 | 1.73 ₹ Crore | 50,191.23 ₹ Crore | 0.0034% (1.73 / 50,191.23) | tradestat_import_HS8802_allcountries_2018-19_RsCrore.html |
| 2019-2020 | 8802 | 0.09 US $ Million | 9,100.59 US $ Million | 0.0010% (0.09 / 9,100.59) | tradestat_import_HS8802_allcountries_2019-20_USDmn.html |
| 2019-2020 | 8802 | 0.64 ₹ Crore | 64,391.43 ₹ Crore | 0.0010% (0.64 / 64,391.43) | tradestat_import_HS8802_allcountries_2019-20_RsCrore.html |
| 2020-2021 | 8802 | blank cell US $ Million | 5,475.36 US $ Million |  | tradestat_import_HS8802_allcountries_2020-21_USDmn.html |
| 2020-2021 | 8802 | blank cell ₹ Crore | 40,676.88 ₹ Crore |  | tradestat_import_HS8802_allcountries_2020-21_RsCrore.html |
| 2021-2022 | 8802 | 2.57 US $ Million | 4,658.68 US $ Million | 0.0552% (2.57 / 4,658.68) | tradestat_import_HS8802_allcountries_2021-22_USDmn.html |
| 2021-2022 | 8802 | 19.23 ₹ Crore | 34,719.23 ₹ Crore | 0.0554% (19.23 / 34,719.23) | tradestat_import_HS8802_allcountries_2021-22_RsCrore.html |
| 2022-2023 | 8802 | blank cell US $ Million | 10,743.17 US $ Million |  | tradestat_import_HS8802_allcountries_2022-23_USDmn.html |
| 2022-2023 | 8802 | blank cell ₹ Crore | 87,141.49 ₹ Crore |  | tradestat_import_HS8802_allcountries_2022-23_RsCrore.html |
| 2023-2024 | 8802 | 184.10 US $ Million | 12,092.58 US $ Million | 1.5224% (184.10 / 12,092.58) | tradestat_import_HS8802_allcountries_2023-24_USDmn.html |
| 2023-2024 | 8802 | 1,513.93 ₹ Crore | 100,172.40 ₹ Crore | 1.5113% (1,513.93 / 100,172.40) | tradestat_import_HS8802_allcountries_2023-24_RsCrore.html |
| 2024-2025 | 8802 | 6.29 US $ Million | 12,940.61 US $ Million | 0.0486% (6.29 / 12,940.61) | tradestat_import_HS8802_allcountries_2024-25_USDmn.html |
| 2024-2025 | 8802 | 52.45 ₹ Crore | 109,440.80 ₹ Crore | 0.0479% (52.45 / 109,440.80) | tradestat_import_HS8802_allcountries_2024-25_RsCrore.html |
| 2025-2026 | 8802 | blank cell US $ Million | 12,720.68 US $ Million |  | tradestat_import_HS8802_allcountries_2025-26_USDmn.html |
| 2025-2026 | 8802 | blank cell ₹ Crore | 112,660.38 ₹ Crore |  | tradestat_import_HS8802_allcountries_2025-26_RsCrore.html |
| 2022-2023 | 8806 | Israel not listed US $ Million | 0.86 US $ Million |  | tradestat_import_HS8806_allcountries_2022-23_USDmn.html |
| 2022-2023 | 8806 | Israel not listed ₹ Crore | 6.88 ₹ Crore |  | tradestat_import_HS8806_allcountries_2022-23_RsCrore.html |
| 2023-2024 | 8806 | Israel not listed US $ Million | 5.91 US $ Million |  | tradestat_import_HS8806_allcountries_2023-24_USDmn.html |
| 2023-2024 | 8806 | Israel not listed ₹ Crore | 49.08 ₹ Crore |  | tradestat_import_HS8806_allcountries_2023-24_RsCrore.html |
| 2024-2025 | 8806 | Israel not listed US $ Million | 1.10 US $ Million |  | tradestat_import_HS8806_allcountries_2024-25_USDmn.html |
| 2024-2025 | 8806 | Israel not listed ₹ Crore | 9.46 ₹ Crore |  | tradestat_import_HS8806_allcountries_2024-25_RsCrore.html |
| 2025-2026 | 8806 | 0.00 US $ Million | 8.22 US $ Million | 0.0000% (0.00 / 8.22) | tradestat_import_HS8806_allcountries_2025-26_USDmn.html |
| 2025-2026 | 8806 | 0.03 ₹ Crore | 74.00 ₹ Crore | 0.0405% (0.03 / 74.00) | tradestat_import_HS8806_allcountries_2025-26_RsCrore.html |

HS descriptions as given on the pages: 93 "ARMS AND AMMUNITION; PARTS AND ACCESSORIES THEREOF."; 8806 "UNMANNED AIRCRAFT". 8802 "OTHR AIRCRAFT EXCEPT UNMANNED AIRCRAFT OF 8806(eg HELICOPTER, AEROPLANE)SPACECRAFT (INCL SATELLITE) AND SUBORBITAL AND SPACE..." (as shown on the 2023-24 page, truncated on the page). Note that HS 8802 also includes spacecraft and satellites, so it is not purely aircraft/UAVs.

Observations (from the figures above, no estimates):
- HS 93: Israel's imports rose from US$ 0.15 mn in 2017-18 to a peak of US$ 99.94 mn in 2021-22, when it was 76.62% of the HS 93 total (derived). The figure was US$ 37.66 mn in 2025-26.
- HS 8802: Israel's largest figure is US$ 184.10 mn (₹ 1,513.93 crore) in 2023-24, which is 1.52% of the HS 8802 total (derived). The other years are small or blank.
- HS 8806: Israel appears only in 2025-26, at 0.00 US$ mn / 0.03 ₹ crore. That is a non-zero value that rounds to 0.00 in US$ million.

## 2. Not obtained (with reasons)

- **FY 2004-05 to 2016-17 (all codes): not obtained.** TradeStat's year dropdowns for every module I checked offer only 2018-2019 to 2025-2026: eidb commodity_wise_all_countries_import, meidb commoditywise_export, ftspcc import_commodity_wise. 2017-18 is reachable only as the "previous year" column of the 2018-19 query. The old EIDB at /eidb/*.asp returns 404 (tested /eidb/icomcntq.asp). The legacy host commerce-app.gov.in/eidb/ gave a proxy "CONNECT tunnel failed, response 502" from this machine. Wayback Machine has no snapshot of commerce-app.gov.in/eidb/icomcnt.asp (`archived_snapshots: {}`); old EIDB results were POST-generated in any case. So **no figures were obtained for any Manmohan Singh-era FY (2004-05 to 2013-14), or for 2014-15 to 2016-17.**
- **HS 8806 before 2022-23:** these queries (2018-19 to 2021-22) returned no data table. That is expected, because HS 8806 entered the HS in 2022. Files are saved for the record.
- **HS 8806 2022-23 to 2024-25:** a data table exists, but Israel is not in the country list.
- **Quantity columns:** for these codes the quantity columns are empty on the pages and are not recorded.
- **DGCI&S "Foreign Trade Statistics of India (Principal Commodities & Countries)":** not quickly reachable. www.dgciskol.gov.in is now a JavaScript single-page app (dgciskol_home.html is a 2 KB shell), and its bundle has no publication links I could find in a quick search. Not pursued further. TradeStat itself has an "ftspcc" (FTS-PC&C) module, but its year range is also 2018 to 2025.
- No CAPTCHA or login was encountered. Forms need only a Laravel CSRF _token from the form page plus a session cookie.

## 3. Government periods

- **Manmohan Singh (UPA) govt: FY 2004-05 to 2013-14.** No TradeStat data was obtained for these years (see above).
- **Modi govt: FY 2014-15 onward.** FY 2014-15 straddles the change: it runs April 2014 to March 2015, and the Modi government was sworn in on 26 May 2014. 2014-15 to 2016-17 were not obtained. **All figures obtained (2017-18 to 2025-26) fall in the Modi period.** A Manmohan vs Modi comparison therefore cannot be made from this source as accessed.
- Data caveats printed on the pages: "India's Imports/Exports include re-imports/re-exports also"; "Trade figures in US$ from the year 2006-07 onwards are addition of monthly US$ figures"; "2012-2013 means Apr'2012 to Mar'2013". Pages carry "Report Dated: 08 Dec 2026". The 2025-26 figures may be provisional; the page does not say so explicitly.

## Files
- Form pages: tradestat_root.html, tradestat_form_commodity_wise_all_countries_import.html, tradestat_form_ftspcc_export_commodity_wise.html, tradestat_form_ftspcc_import_commodity_wise.html, tradestat_form_meidb_commoditywise_export.html
- Results: tradestat_import_HS{93,8802,8806}_allcountries_{2018-19..2025-26}_{USDmn,RsCrore}.html (48 files)
- dgciskol_home.html
