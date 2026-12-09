# Data dictionary
Grain: country × year × recorded sex × age group.

| CSV field | Meaning |
|---|---|
| country | Reporting country |
| year | Reporting year |
| sex | Recorded sex category |
| age | Age band |
| suicides_no | Recorded deaths by suicide |
| population | Population for the demographic stratum and year |
| suicides/100k pop | Rounded crude stratum rate |
| ` gdp_for_year ($) ` | Country-year GDP; repeated across strata |
| gdp_per_capita ($) | Country-year GDP per capita; repeated across strata |
| generation | Generational cohort label |

GDP fields must not be summed across demographic rows. Trim whitespace from column names if transforming data; update references accordingly.
