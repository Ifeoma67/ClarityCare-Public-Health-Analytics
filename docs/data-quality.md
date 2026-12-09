# Data quality and validation

Independent CSV checks: 27,820 rows, 10 columns, 101 countries, 1985–2016; zero missing cells, exact duplicates or duplicate country-year-sex-age keys. Minimum population 278; minimum death count zero. Recorded rates reconcile to calculated rates within 0.0051 per 100,000 (rounding).

Country-year coverage: 2,305 combinations have 12 rows and 16 have 10 rows. Investigate missing strata rather than imputing zero. Coverage varies across years. Completeness of reporting and upstream source accuracy are unverified.

Dashboard audit: the 7M card rounds 6,748,420 excessively; use 6.75M or exact count. The age chart is based on Filter_Male, explaining why its totals match male rather than all-sex data. Replace with main-table fields. Key Influencers uses raw counts, not rates; avoid causal language. Add a date-range label. Original PBIX execution and DAX validation remain outstanding.
