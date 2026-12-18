# Yemen and the Red Sea | Geopolitical risk research brief

**Assessment date:** 18 December 2026.

## Summary

- ACLED records 8,360 violent events in Yemen across 49 weekly labels from
  3 January through 5 December 2026. Weekly averages rose from 46.4
  (January–July; 30 weeks) to 366.7 (August–December; 19 weeks), or
  7.9 times as many. The ratio and 1 August cutoff are author-derived
  descriptive calculations from ACLED, not a statistical change-point test.
- Taizz accounts for 38.8% of the recorded violent events. The UN Special
  Envoy's 2 December briefing reported heavy fighting in Taizz and Lahij
  since mid-October. It corroborates the geographic pattern, not the
  precise 7.9× ratio or 1 August cutoff.
- GDELT reports a negative Goldstein share of 52.4% for Yemen,
  versus 30.1% across valid country-coded records worldwide,
  15 November–5 December 2026. This is a media-derived indicator, not
  a count of verified physical violence.
- Historical EIA estimates indicate a 54.8% reduction in oil and petroleum
  liquids flows via Bab el-Mandeb and a 46.8% rise via the Cape, comparing
  H1 2025 with 2023. These are not current 2026 flow estimates.

## Figures

**Weekly violent events (ACLED)**

![Weekly violent events in Yemen, January–December 2026](yemen-red-sea-weekly.png)

**Oil transit exposure (historical EIA series)**

![Oil and petroleum liquids flows via Bab el-Mandeb and the Cape of Good Hope](yemen-red-sea-oil_routes.png)

## Reproduction

Install pandas and matplotlib. Place the original inputs in a local directory:
- ACLED weekly governorate-level aggregated export for 2026, downloaded
  16 December 2026.
- UCDP Candidate CSV, version 26.01–26.09.
- `diagnostico_global.zip`, containing the previously generated
  `gdelt_reciente.csv` summary. The diagnostic script filtered GDELT event
  dates inclusively from 15 November to 5 December 2026, excluding missing
  country codes and Goldstein scores, and aggregated negative scores (< 0)
  and all valid records by country.

Run:

```bash
python Yemen_Red_Sea_Analysis.py ./inputs ./figures
```

The script validates the export schema, prints the descriptive checks,
and recreates four figures and two ACLED summary CSVs. The bar and oil charts
in the Word brief retain their original visual rendering; their data are
reproduced by the script. The GDELT summary is not a substitute for a raw
record-level audit. ACLED's revisions and reporting scope may affect counts.
The different coverage windows and event definitions are not directly
comparable. The centroid map uses administrative locations rather than
incident coordinates; the simplified mainland boundary omits islands (Suqutra is shown as an administrative centroid only).

## Sources

- [ACLED aggregated data](https://acleddata.com/use-access/how-use-acleds-aggregated-data)
- [ACLED data revisions](https://acleddata.com/methodology/keeping-acled-data-updated)
- [UCDP downloads](https://ucdp.uu.se/downloads/)
- [GDELT Project](https://www.gdeltproject.org/)
- [UN Special Envoy briefing, 2 December 2026](https://osesgy.unmissions.org/en/node/137732)
- [EIA, World Oil Transit Chokepoints](https://www.eia.gov/international/content/analysis/special_topics/World_Oil_Transit_Chokepoints/)
- [EIA, Red Sea shipping times and freight rates](https://www.eia.gov/todayinenergy/detail.php?id=61363)
- [UNCTAD, shipping disruptions](https://unctad.org/publication/navigating-troubled-waters-impact-global-trade-disruption-shipping-routes-red-sea-black)
- [EEAS, ASPIDES update, 22 November 2026](https://www.eeas.europa.eu/delegations/saudi-arabia/eu-and-gulf-keeping-international-navigation-secure-and-open-aspides_en)
- [Mainland outline, world.geo.json](https://github.com/johan/world.geo.json/blob/master/countries/YEM.geo.json)

Do not redistribute data without reviewing source licensing and terms.


## Version note
The supplied PDF is the final reading copy and includes expanded conclusions compared with the companion Word draft. Descriptive calculations remain unchanged. The historical comparison does not establish whether physical scarcity occurred or attribute price changes to rerouting.

For the original directory structure and reproducible scripts, download the [research package](yemen-red-sea-research-package.zip).
