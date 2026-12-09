# Clarity Care | Suicide Prevention & Population Health Intelligence

**Author:** Ifeoma Edeh | Power BI · DAX · AI-assisted exploratory analytics

## Executive summary
A public health portfolio case study examining historical suicide mortality patterns across 101 countries, using 27,820 aggregate demographic records from 1985–2016. The objective is to support evidence-informed prevention planning, not predict individual risk.

## Analytical approach
The supplied Power BI report contains a DAX calculation page and an exploratory dashboard with KPI cards, demographic charts, a sex slicer, Decomposition Tree and Key Influencers. Independent CSV validation complements the report.

## Verified findings
- 6,748,420 recorded deaths across the included records; not a complete worldwide total.
- Male records account for 76.9% of recorded deaths. The pooled crude rates are 20.71 and 5.94 per 100,000 population-years for male and female records respectively (not age-standardised).
- Country coverage varies substantially: 89 countries in 2009 versus 16 in 2016. Unadjusted trends may reflect coverage changes.
- The age chart uses a male-only table even when the slicer displays All. It must not be interpreted as an all-sex distribution.

## Dashboard
![Original Power BI dashboard](images/dashboard-original.png)

*Original report screenshot retained as an audit baseline. The age chart and count-based Key Influencers require the corrections documented below before operational interpretation.*

## Recommendations
Use population-adjusted measures, consistent country coverage and age-standardised rates where suitable reference weights are available. Treat AI-generated associations as hypotheses, not causes. Combine quantitative evidence with local surveillance and prevention expertise.

## Documentation
- [Case study](docs/case-study.md)
- [Technical implementation and DAX](docs/technical-implementation.md)
- [Data dictionary](docs/data-dictionary.md)
- [Data quality](docs/data-quality.md)
- [Governance and ethics](docs/governance.md)
- [Reproducible validation script](scripts/validate.py)

## Provenance
Portfolio analysis based on supplied ClarityCare case-study materials (10Alytics, parts 1 and 2) and SuicidalDataset.csv. Original upstream provenance and redistribution rights are not confirmed. Raw data, source briefs and PBIX are excluded from this public package. No commissioned engagement or live clinical deployment is claimed.
