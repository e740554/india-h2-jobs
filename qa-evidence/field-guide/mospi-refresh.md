# MoSPI refresh assessment

Date: 2026-09-25. Recommendation: refresh the supply baseline through a separate, versioned data change. Do not replace the current inputs during this design release.

## Current checkout

`model/plfs_supply.json` uses PLFS 2023-24, July 2023 to June 2024, Annual Report Table 25. It stores 40 two-digit NCO subdivision shares. All subdivision sample counts are null. The worker denominator is 1,450,935,791 people multiplied by the all-age usual-status worker-population ratio of 43.7%, rounded to 634,058,941 workers. The population input lacks a source citation in the current metadata.

`model/supply.py` allocates each subdivision total across occupations using H2 adjacency and transition-demand weights. These are allocated supply estimates. They are not observed occupation counts. Demand coefficients and the six occupation scores are separate inputs.

## New official evidence

The [PLFS Annual Report 2025](https://mospi.gov.in/uploads/publications_reports/publications_reports1780040415321_0624fb13-fb47-40bc-b470-7c7e9635c3ef_PLFS_2025_F_REV_29052026.pdf) covers January to December 2025. The survey design changed in January 2025. Its period and sampling differ from the current July-to-June baseline. A change in shares must not be presented as a directly comparable employment trend.

The replacement Table 25 is at printed pages A-152 to A-154, PDF pages 229 to 231. Use the rural-plus-urban, persons column, column 10. It has the same 40 subdivision keys. Published shares total 99.99% after rounding; do not silently normalize them to 100%.

The report gives an all-age worker-population ratio of 43.5%. Its published 616,368,000 worker estimate concerns ages 15 and above. It cannot directly replace an all-age denominator. Using the report's July 1, 2025 MoHFW population of 1,417,492,000 with 43.5% would imply 616,609,020 workers. That is a derived estimate, not a published worker total. It would also change the population series used by this project.

The [2025 microdata catalogue](https://microdata.gov.in/nada/index.php/catalog/284/related-materials) exists. Its [data dictionary](https://microdata.gov.in/NADA/index.php/catalog/284/data-dictionary/F2) supports a future survey-weighted occupation analysis. Catalogue availability does not prove that anonymous unit-file download works. Unit files were not downloaded or processed in this session.

## Controlled refresh

1. Choose and document a consistent age universe, employment status, geography, population source, and survey period.
2. Archive the official report and checksum. Record table, column, printed pages, PDF pages, retrieval date, and full source URL.
3. Extract all 40 subdivision shares. Compare every cell with the PDF and preserve published rounding.
4. Keep sample counts null unless the actual subdivision sample is documented. Do not use the full-survey sample as each subdivision's sample.
5. Update source metadata, downloader assumptions, and documentation together. The current scraper references the older survey period and statement numbers.
6. Verify key coverage, nonnegative shares, total rounding, allocation conservation, and unchanged demand outputs. Compare supply and gap outputs separately.
7. Publish the refresh as a new data version, with the baseline change explained. Keep the earlier version reproducible.

No MoSPI inputs or generated supply data changed in the Field Guide redesign. The unresolved denominator is a data decision, not a reason to block the visual work.
