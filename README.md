# Ibadan PM2.5 Tracker

**Exploratory analysis of PM2.5 concentrations at four monitoring locations in Ibadan, Nigeria (September to November 2026)**

🔗 **[Live dashboard]([https://ibadan-pm25-tracker-neucxbajlcrxabrqgi8pjz.streamlit.app/#39-03])**

An interactive data analysis and visualisation project exploring fine particulate matter (PM2.5) concentrations at four monitoring locations in Ibadan, using open monitoring data from OpenAQ. Python (pandas) is used for data processing and analysis, and Streamlit for the dashboard.

## Why this project

PM2.5 consists of airborne particles of 2.5 micrometres or smaller. Their small size allows them to penetrate deep into the respiratory system, which makes them an important environmental and public health concern. Monitoring data for Nigerian cities is limited, so this project explores what open data can show for Ibadan.

## Study details

| Item | Description |
|---|---|
| Study area | Ibadan, Oyo State, Nigeria |
| Study period | September to November 2026 |
| Pollutant | PM2.5 (µg/m³) |
| Data source | OpenAQ (hourly measurements) |
| Reference value | WHO 24-hour PM2.5 guideline: 15 µg/m³ |
| Project type | Exploratory data analysis and interactive visualisation |

## Monitoring locations

- Algon Comprehensive Health Centre
- Felele Health Center
- Mapo Primary Health Centre
- People's Girls Grammar School

These four were selected from the available OpenAQ locations in Ibadan because their data coverage suited the analysis.

## Objectives

1. Retrieve historical PM2.5 data from OpenAQ.
2. Clean and prepare the data for analysis.
3. Compare PM2.5 concentrations across locations.
4. Examine monthly and daily patterns, and compare daily averages with the WHO guideline.
5. Present the results in an interactive dashboard.

## Key findings

- **Mapo Primary Health Centre** had the highest overall mean concentration (about **39.03 µg/m³**).
- **Algon Comprehensive Health Centre** had the lowest (about **26.60 µg/m³**).
- Monthly mean concentrations **rose from September to November** at all four locations.
- **People's Girls Grammar School** recorded one unusually high observation (**369.3 µg/m³**), which needs further validation before it is interpreted.

These results describe the data available for this period only. They do not identify pollution sources, measure individual exposure, or represent long-term air quality.

## Dashboard features

- **Overview:** number of locations, study period, and the highest and lowest site means
- **Location comparison:** bar chart of average PM2.5 by location
- **Monthly trends:** line chart of monthly mean PM2.5
- **Daily trends:** select a location and explore its daily concentrations

## Tools

| Tool | Purpose |
|---|---|
| Python, pandas | Data retrieval, cleaning, and analysis |
| Matplotlib | Visualisation |
| Streamlit | Interactive dashboard |
| Excel / WPS Spreadsheet | Summary tables and analysis workbook |
| GitHub, Streamlit Community Cloud | Version control and deployment |

## Repository structure

```text
ibadan-pm25-tracker/
├── app.py                      # Streamlit dashboard
├── Ibadan_PM25_Analysis.xlsx   # Prepared analysis workbook
├── requirements.txt            # Python dependencies
└── README.md                   # Project documentation
```

## Run it locally

```bash
git clone https://github.com/Owopetu-Toluwani/ibadan-pm25-tracker.git
cd ibadan-pm25-tracker
pip install -r requirements.txt
streamlit run app.py
```

The dashboard opens in your default browser.

## Limitations

- Covers three months (September to November 2026) and four locations, so it does not represent all of Ibadan or a full year.
- Results depend on the coverage and quality of the OpenAQ data, and coverage differs between locations.
- Unusual observations were not independently validated.
- Historical data only; this is not a real-time air quality tool or a health warning system.
- The analysis is exploratory and does not establish causes of the patterns.

## Future development

- Add more monitoring locations and a longer time period
- Explore additional environmental variables
- Build a real-time version when suitable data sources are available

## Author

**Owopetu Toluwani Grace**
B.Sc. Biochemistry | Environmental Data Analysis | Python

Developed as a practical exploration of environmental monitoring data, Python, and interactive visualisation.

## Data source

Data: AirGradient, via OpenAQ, licensed under CC BY 4.0. Cleaned and aggregated for this analysis. Retrieved December 2026.
