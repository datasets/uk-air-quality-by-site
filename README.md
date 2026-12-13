Nitrogen dioxide on London's Marylebone Road, the site with the highest annual average in the UK's national network in 2018, has fallen by almost two-thirds since then and is now below the legal limit. Annual average nitrogen dioxide, fine particles (PM2.5), PM10 and ozone at every site in the national monitoring network (the Automatic Urban and Rural Network, AURN), 2005–2025, from DEFRA.

This is a frozen snapshot of DEFRA's annual summaries as retrieved on 13 December 2026. All 2025 nitrogen dioxide data are ratified.

## What stands out

Annual nitrogen dioxide at Marylebone Road was 85 µg/m³ in 2018. In 2019, the year London's Ultra Low Emission Zone started in the centre of the city (on 8 April; Marylebone Road is on its northern boundary, just outside), it fell to 63, the biggest one-year drop since 2005, and by 2025 it was 31. It went below the legal limit of 40 in 2024, for the first time since at least 2005.

Much of the fall is national, not just London's. At the 49 roadside sites outside London with at least 75% data capture in both 2018 and 2025, nitrogen dioxide fell by a median of 34%. At London's four such roadside sites it fell by between 37% (Haringey) and 64% (Marylebone Road). These comparisons do not isolate the zone's effect: cleaner cars nationally, weather and the pandemic also moved the numbers.

## Data

### data/site-annual-means.csv

One row per site and year in which the site measured at least one of the four pollutants (3,174 rows; 272 sites, 203 of them in 2025).

- `year`, `site_code`, `site_name`.
- `location_type`: DEFRA's classification of the site: Urban Traffic (roadside or kerbside), Urban Background, Suburban Background, Rural Background, Urban Industrial or Suburban Industrial. Taken from current site metadata.
- `zone`: the air quality reporting zone; London's sites are in "Greater London".
- `no2_mean`, `pm25_mean`, `pm10_mean`, `o3_mean`: annual mean concentration of nitrogen dioxide, fine particulate matter (PM2.5), PM10 and ozone, in micrograms per cubic metre (µg/m³), rounded to one decimal place.
- `no2_capture`, `pm25_capture`, `pm10_capture`, `o3_capture`: the share of the year's hours with valid measurements, in percent, rounded to one decimal place. DEFRA uses a 75% threshold for its indicator statistics; this dataset keeps the means DEFRA publishes below that. Compliance assessment has separate requirements.
- A mean is empty where DEFRA gives none: the site did not measure that pollutant, or had no valid measurements (a few cells record 0% capture).

### data/sites.csv

One row per site (272): `site_code`, `site_name`, `location_type`, `zone`, `agglomeration`, `local_authority`, `latitude`, `longitude`, and `first_year` and `last_year` with data in this dataset.

## How to read it

- **Compare sites, not averages of whichever sites existed.** The network changes: London had 9 roadside sites with good nitrogen dioxide records in 2005 and 4 or 5 in most years since, and sites elsewhere were added in large numbers after 2015. An average over all sites each year mixes that change with the change in pollution; follow the same sites over time, as in "What stands out".
- **The national network is only part of London's monitoring.** This dataset covers AURN sites only. Some of them are also part of London's own network (LAQN, run by Imperial College), but the wider LAQN, more than 100 sites, is not covered.
- **Legal limit.** The UK annual mean limit for nitrogen dioxide is 40 µg/m³. These are annual means at single sites, not formal compliance assessments.
- **Ozone from 2025.** DEFRA applied a revised measurement constant to all ozone data from 1 January 2025, which raises values by about 1.24%; earlier years are not adjusted.
- 2026 is left out because the year is not complete.

## Source and licence

DEFRA UK-AIR, Automatic Urban and Rural Network (AURN): annual summary statistics for each year (`summary_annual_AURN_<year>.rds`) and site metadata (`AURN_metadata.RData`), from https://uk-air.defra.gov.uk/openair/R_data/. The network runs for DEFRA and the devolved administrations through several organisations: Bureau Veritas manages it, Ricardo and NPL provide quality assurance, and local operators run the sites.

© Crown 2026 copyright Defra via uk-air.defra.gov.uk, licenced under the Open Government Licence (OGL) v3.0: https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/. Licensing terms: https://uk-air.defra.gov.uk/data/. The original files, their checksums and the build script are in the repository (`archive/`, `scripts/build.py`).

## Upkeep

Frozen snapshot, retrieved 13 December 2026. DEFRA updates the annual summaries as data are ratified, usually within six months of the year end. To refresh, download the files listed in `archive/PROVENANCE.md` and run `python3 scripts/build.py` (needs pyreadr and pandas).
