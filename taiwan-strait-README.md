# Taiwan Strait | Decision-oriented intelligence assessment

Independent OSINT case study on indicators and warning and conditional implications for Australia. Analytical cut-off: 21 November 2026. This is not an official intelligence assessment and does not forecast blockade probability.

## Findings and scope

The matched 325-day periods show fewer reported aircraft sorties and median-line crossings alongside more combined vessel detections. These observations do not, by themselves, demonstrate a change in blockade probability or verified commercial disruption. The assessment retains a bounded judgement and identifies evidence that could justify revising it.

| Reported metric | 2025 | 2026 | Change |
|---|---:|---:|---:|
| Aircraft sorties | 4,817 | 2,482 | −48.5% |
| Median-line crossings | 3,311 | 1,401 | −57.7% |
| Combined vessel detections | 2,570 | 3,151 | +22.6% |

![Monthly daily mean aircraft sorties, 2025 and 2026](taiwan-strait-figure_2_air_sorties.png)

![Monthly daily mean combined reported vessel detections, 2025 and 2026](taiwan-strait-figure_4_vessel_detections.png)

November is partial (days 1–21) in both series. Figures use continuous zero-based axes.

[Figure 3: median-line crossings](taiwan-strait-figure_3_median_line_crossings.png) · [Figure 6: approximate spatial coverage](taiwan-strait-figure_6_spatial_coverage.png). Figure 6 is the original map embedded in the assessment; it was not regenerated.

## Files and reproduction

- [Assessment (PDF)](taiwan-strait-report.pdf)
- [Analytical tradecraft annex (Word)](taiwan-strait-Taiwan_Analytical_Tradecraft_Annex_FINAL.docx), recovered from the existing November portfolio archive.
- [Primary-source reconciliation extract](taiwan-strait-Primary_Source_Reconciliation_Log.csv), the previously packaged 12-date verification trail, not a complete series.
- [Original evidence manifest](taiwan-strait-Evidence_Manifest_SHA256.csv), preserved unchanged; fingerprints original supporting material, not the revised figures or this archive.
- [Analysis script](taiwan-strait-Taiwan_Strait_Analysis.py), newly reconstructed from the original data to reproduce the temporal component (figures 1–4).
- [Monthly aggregates](taiwan-strait-monthly_aggregate.csv), derived from the original daily file; sufficient for the annual table and monthly charts.

Download and extract the research package before running these commands:

```bash
pip install pandas matplotlib
python Taiwan_Strait_Analysis.py
```

With the original, separately held daily file, verify annual and 30-day window totals and regenerate the monthly aggregate:

```bash
python Taiwan_Strait_Analysis.py --records /path/to/records.csv
```

The original has 1,467 dated rows (16 November 2022–21 November 2026), no duplicate dates and no missing values in the three count fields. Both matched periods contain all 325 calendar dates. Monthly daily means are the sum of each field divided by the number of included dates; percentage change is (2026 / 2025 − 1) × 100. The raw file's SHA-256 matches the original evidence manifest. This confirms arithmetic and file identity, not the accuracy of every observation.

## Original `records.csv` field glossary

| Field | Meaning and use |
|---|---|
| `date` | Date as labelled in the supplied series; source audit distinguishes the 06:00–06:00 local reporting window from intraday releases. |
| `aircraft_total` | Reported daily aircraft count, interpreted as sorties, not unique airframes. Summed in figure 1 and averaged by date in figure 2. |
| `median_line_cross` | Reported daily crossing count. Do not substitute general ADIZ entries; some sample crossings were unverified. Used in figures 1 and 3. |
| `ships_total` | Combined reported vessel detections; checked examples combine PLAN and other official vessels. Not exclusively PLAN ships or unique vessels across dates; full historical category consistency remains unverified. Used in figures 1 and 4. |
| `cross_rate` | Supplied crossing percentage field; exact derivation and missing-value conventions are not fully documented. Not used in figures 1–4. |
| `aircraft_type` | Supplied aircraft category label; category definitions not fully documented. Not used. |
| `activity_start`, `activity_end` | Sparse supplied activity time fields; exact time conventions unverified. Not used. |
| `special_event` | Supplied event notes; may be blank. Not used. |

In the derived monthly CSV, `year` and `month` identify the reporting period, `days` is the number of dated observations included, and the three count columns are sums, not means. Divide by `days` for the chart points.

## Evidence register and availability

| ID | Source | Distribution and verification status |
|---|---|---|
| E1 | Original `records.csv` | Recovered and arithmetic rechecked. Original file deliberately omitted, following the existing archive's non-redistribution approach; source rights not established for public release. Derived monthly aggregates included. |
| E2 | `Taiwan_IW_Primary_Source_Log_v37.csv` | Recovered; hash matches original manifest. Original not redistributed; the previously packaged reconciliation extract and annex are included. Eleven URLs on 12 sample dates; not complete source validation. No fresh audit of all 11 pages. |
| E3 | [Taiwan MND daily report, 12 Nov 2026](https://www.mnd.gov.tw/en/news/plaact/88203) | URL and daily reporting window rechecked. Historical discrepancies noted in the annex. |
| E4 | [Taiwan MND intraday statement, 12 Nov 2026](https://www.mnd.gov.tw/en/Publication/88213) | URL rechecked; separate intraday report. Duplicate removed in Word. |
| E5 | Taiwanese maritime exercise notices and NAVWARN documents | Annex records the methodological requirements; the specific original notices and identifiers were not recovered or freshly verified. Not included. |
| E6 | Maritime-commercial evidence gap | No comprehensive merchant-interdiction dataset included; absence of corroboration is not proof of absence. |
| E7 | [DFAT merchandise trade statistical pivot tables](https://www.dfat.gov.au/trade/trade-and-investment-data-information-and-publications/trade-statistics/merchandise-trade-statistical-pivot-tables) | Source page rechecked against annex; specific historical export not included or revalidated. |
| E8 | [RBA, Data Centre Investment in Australia (Nov 2026)](https://www.rba.gov.au/publications/insights/australian-economy/2026/data-centre-investment-in-australia.html) | Source page rechecked against annex; qualitative exposure context. |
| E9 | [Median Monitor](https://medianmonitor.com/) and GIS products | Source page rechecked; original polygons/geometry and GIS project not redistributed. Existing map retained in Word and methodological description in annex; map not independently regenerated or fully reproducible from this package. |

The original raw data, unverified maritime annex evidence, historical trade export and underlying GIS material are not implied to be distributed or independently validated. The annex predates this editorial revision; retain its uncertainty and evidence-status qualifications. Publication should follow author approval and source-rights review.

For the original directory structure and reproducible scripts, download the [research package](taiwan-strait-research-package.zip).
