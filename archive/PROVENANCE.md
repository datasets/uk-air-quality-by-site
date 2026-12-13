# Provenance

Retrieved 13 December 2026 from DEFRA UK-AIR. Checksums in `SHA256SUMS`.

- `summary_annual_AURN_<year>.rds`, 2005–2025: https://uk-air.defra.gov.uk/openair/R_data/summary_annual_AURN_<year>.rds (annual means and data capture by site; the files the openair R package reads)
- `AURN_metadata.RData`: https://uk-air.defra.gov.uk/openair/R_data/AURN_metadata.RData (site type, zone, location, ratified-to dates)

At retrieval every site still measuring nitrogen dioxide was ratified to at least 30 June 2026.

Build: `python3 scripts/build.py` (needs pyreadr and pandas).
