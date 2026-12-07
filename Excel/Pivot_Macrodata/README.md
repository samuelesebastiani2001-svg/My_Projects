# Pivot Tables on Euro-Area Macro Data (Excel)

Practice project on **pivot tables**, using real macroeconomic data for Italy, Germany, France, Spain and the euro area (2010–2026). 

## Data
- **Source:** Eurostat (GDP growth, unemployment) and the ECB Data Portal (HICP inflation, 10-year government bond yields, deposit facility rate), downloaded with a Python script (`get_macro_data.py`). The spread vs the German Bund is the 10-year yield minus the German 10-year yield, in basis points.
- **Shape:** 3,967 rows in an Excel Table (`MacroLong`) with the columns Date, Year, Quarter, Month, Country, Indicator, Value, Frequency.
- **Indicators:** inflation (% y/y), unemployment (%), 10Y yield (%), spread vs Bund (bp), ECB deposit rate (%), real GDP growth (% y/y, quarterly).

## Pivot tables built
| Sheet | Question | Pivot layout |
|---|---|---|
| Task 1 | Average inflation by year and country 
| Task 2 | Highest and lowest unemployment rate per country 
| Task 3 | Average spread vs the Bund by year 
| Task 4 | The COVID shock: GDP growth in 2020 vs 2021 
| Task 5 | ECB policy cycle: average and maximum deposit rate by year 
| Task 6 | Data check: number of observations per country and indicator 
| Task 7 | Pivot chart 
| Task 8 | Interactive pivot 


