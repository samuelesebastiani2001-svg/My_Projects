# Pivot Tables on Euro-Area Macro Data (Excel)

Practice project on **pivot tables**, using real macroeconomic data for Italy, Germany, France, Spain and the euro area (2010–2026). The data is stored as a "long" (tidy) table, one observation per row, and every analysis is done with pivot tables, pivot charts and slicers: no formulas.

## Data
- **Source:** Eurostat (GDP growth, unemployment) and the ECB Data Portal (HICP inflation, 10-year government bond yields, deposit facility rate), downloaded with a Python script (`get_macro_data.py`). The spread vs the German Bund is the 10-year yield minus the German 10-year yield, in basis points.
- **Shape:** 3,967 rows in an Excel Table (`MacroLong`) with the columns Date, Year, Quarter, Month, Country, Indicator, Value, Frequency.
- **Indicators:** inflation (% y/y), unemployment (%), 10Y yield (%), spread vs Bund (bp), ECB deposit rate (%), real GDP growth (% y/y, quarterly).

## Pivot tables built
| Sheet | Question | Pivot layout |
|---|---|---|
| Task 1 | Average inflation by year and country | Filter: Indicator · Rows: Year · Columns: Country · Values: average |
| Task 2 | Highest and lowest unemployment rate per country | Filter: Indicator · Rows: Country · Values: max and min |
| Task 3 | Average spread vs the Bund by year | Filter: Indicator · Rows: Date grouped by year · Columns: Country · Values: average |
| Task 4 | The COVID shock: GDP growth in 2020 vs 2021 | Filters: Indicator, year · Rows: Country · Columns: Year · Values: average |
| Task 5 | ECB policy cycle: average and maximum deposit rate by year | Filter: Indicator · Rows: Year · Values: average and max |
| Task 6 | Data check: number of observations per country and indicator | Rows: Country · Columns: Indicator · Values: count |
| Task 7 | Pivot chart | Chart linked to a pivot of averages by year and country |
| Task 8 | Interactive pivot | Slicers on Indicator and Country; the Indicator slicer controls two pivots at once |

## Key findings
- **Inflation:** close to zero between 2014 and 2020 (deflation in Spain in 2015, −0.6%), a peak in 2022 (Italy 8.7%, euro area 8.4%), and a return towards 2–3% since.
- **Unemployment:** Spain fell from a peak of 26.4% to 10.1%, the largest recovery in the group; Italy ranges from 13.1% to 5.5%; Germany never exceeded 7.1%.
- **Spreads:** during the 2012 debt crisis Spain averaged 435 bp and Italy 400 bp over the Bund; in 2026 Italy (83 bp) trades in line with France (83 bp).
- **COVID:** in 2020 GDP fell by 11.0% in Spain and 8.8% in Italy; in 2021 Italy had the strongest rebound (+9.4%).
- **ECB:** the deposit rate went from −0.50% (2021) to 4.00% (2023) in the fastest hiking cycle in the euro's history, then back to 2.50%.

## Excel skills used
- Creating pivot tables from an Excel Table, so new data is picked up with Refresh
- Rows, columns, filters and values areas; changing the aggregation (sum, average, max, min, count)
- Grouping dates by year and quarter inside the pivot
- Several value fields in one pivot, renaming fields, removing grand totals, number formats
- Pivot charts
- Slicers, including one slicer connected to several pivots (report connections)
- Using a count pivot as a data-quality check

## Tools
Microsoft Excel (pivot tables, pivot charts, slicers) · Python (`requests`, `pandas`) for the data download.
