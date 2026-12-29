# AtmoSync – Micro-Climate Arbitrage Analytics Platform

**Turning Environmental and Commodity Data into Actionable Analytical Insights**

AtmoSync is a data analytics and engineering project that combines environmental sensor readings, commodity market information, and analytical models to explore micro-climate conditions, spoilage risk indicators, commodity price trends, and potential regional arbitrage opportunities.

The platform integrates Python-based analytics, Kafka-based sensor data streaming components, Snowflake data storage, dbt transformations, and interactive dashboards.

---

## 1. Project Overview

Environmental conditions and commodity price variations can influence storage quality, product availability, and market opportunities.

AtmoSync explores these relationships through an integrated analytics workflow.

The project focuses on:

- Monitoring environmental sensor readings.
- Identifying unusual temperature, humidity, and vibration patterns.
- Evaluating environmental spoilage risk indicators.
- Analyzing historical commodity price movements.
- Comparing regional commodity prices.
- Estimating potential arbitrage margins using configurable cost assumptions.

The platform combines analytical processing, data transformation, validation, and visualization into a modular project architecture.

## 2. Project Objectives

- Develop analytical workflows for environmental and commodity datasets.
- Process and validate structured sensor and market data.
- Analyze historical price variations across regions.
- Calculate environmental risk indicators using configurable thresholds.
- Identify potential commodity price spreads and estimated margins.
- Build interactive dashboards for analytical exploration.
- Implement automated tests and data quality checks.

## 3. Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn, Plotly |
| Dashboard | Streamlit |
| Streaming | Apache Kafka |
| Data Warehouse | Snowflake |
| Data Transformation | dbt |
| Query Language | SQL |
| Testing | Pytest |
| Containerization | Docker configuration |
| Version Control | Git, GitHub |

## 4. System Architecture

The project contains the following major processing layers:

```text
Environmental Sensors / Simulated Data
                 |
                 v
          Apache Kafka
                 |
                 v
       Data Ingestion & Validation
                 |
                 v
             Snowflake
                 |
                 v
          dbt Transformations
                 |
                 v
       Analytical Data Models
                 |
                 v
       Python Analytics Modules
                 |
                 v
       Streamlit + Plotly Dashboard
```

Commodity market data and historical datasets are also processed through dedicated ingestion and analytical workflows.

**Architecture note:** The repository contains Kafka streaming components, Snowflake integration code, and dbt models. Full live end-to-end execution depends on the availability and configuration of the external services.

## 5. Key Analytical Modules

### 5.1 Environmental Sensor Analytics

- Processes temperature, humidity, and vibration readings.
- Performs data cleaning and exploratory analysis.
- Examines sensor patterns across storage locations.
- Generates environmental trend visualizations.

### 5.2 Anomaly Detection

- Uses statistical techniques to identify unusual sensor readings.
- Examines temperature, humidity, and vibration variations.
- Supports exploratory investigation of abnormal environmental conditions.

### 5.3 Spoilage Risk Analysis

- Evaluates environmental conditions using configurable thresholds.
- Combines temperature, humidity, and vibration indicators.
- Produces risk scores and risk classifications.
- Supports location-based risk comparisons.

*Risk scores are heuristic analytical indicators, not scientifically validated predictions of actual commodity spoilage.*

### 5.4 Commodity Price Analysis

- Processes historical commodity price datasets.
- Analyzes regional average, minimum, and maximum prices.
- Examines price and volume trends.
- Compares commodity prices across regions and product categories.

### 5.5 Arbitrage Opportunity Analysis

- Calculates regional commodity price spreads.
- Estimates potential net margins using configurable cost assumptions.
- Identifies potentially attractive regional price differences.
- Includes input validation and edge-case handling.

*Estimated margins are analytical estimates, not guaranteed profits. Actual outcomes depend on logistics, storage, availability, market conditions, and other costs.*

## 6. Data Engineering and Transformation

### Data Ingestion

The repository includes components for:

- Simulated IoT sensor data generation.
- Kafka producer and consumer workflows.
- Sensor data validation.
- Weather and commodity price ingestion.
- Snowflake loading and integration.

### Snowflake Data Layers

The project uses raw and transformed data structures.

| Layer | Purpose |
|---|---|
| RAW | Stores ingested sensor and commodity data. |
| STAGING | Cleans and standardizes source data. |
| INTERMEDIATE | Performs analytical transformations. |
| MARTS | Intended for downstream analytical consumption. |

### dbt Transformation Models

The dbt project contains seven SQL models:

**Staging**
- `stg_sensor_data`
- `stg_commodity_prices`

**Intermediate**
- `int_sensor_environmental_metrics`
- `int_spoilage_risk`
- `int_commodity_market_analysis`
- `int_commodity_price_trends`
- `int_market_price_comparison`

The project also includes source definitions and schema-level data quality tests.

**Configured dbt data tests:** 27.

## 7. Interactive Dashboard

The primary interactive dashboard is developed using Streamlit and Plotly.

It contains five analytical sections:

1. **Sensor Analytics:** Environmental readings, location comparisons, and sensor trends.
2. **Commodity Analysis:** Historical prices, regional comparisons, and commodity trends.
3. **Anomaly Detection:** Exploratory identification of unusual sensor readings.
4. **Spoilage Risk:** Environmental risk indicators and location-based comparisons.
5. **Arbitrage Opportunities:** Regional price spreads and estimated net margins.

The repository also contains Apache Superset configuration and dashboard documentation as supporting components.

## 8. Repository Structure

```text
AtmoSync-Micro-Climate-Arbitrage-Analytics/
│
├── analytics/
│   ├── anomaly_detection/
│   ├── arbitrage_engine/
│   ├── exploratory_analysis/
│   ├── historical_trends/
│   ├── price_analysis/
│   └── spoilage_analysis/
│
├── config/
│
├── dashboards/
│   ├── exports/
│   ├── streamlit_app.py
│   └── streamlit_app_backup.py
│
├── data/
│
├── docs/
│
├── ingestion/
│   ├── commodity/
│   ├── weather/
│   └── pipeline/
│
├── scripts/
│
├── snowflake/
│   ├── loaders/
│   └── tables/
│
├── streaming/
│   ├── config/
│   ├── consumers/
│   ├── producers/
│   └── simulators/
│
├── tests/
│
├── spoilage-arbitrage/
│   ├── analytics/
│   ├── dbt/
│   ├── docker/
│   ├── docs/
│   ├── simulator/
│   └── tests/
│
├── .env.example
├── pytest.ini
├── requirements.txt
└── README.md
```

## 9. Testing and Validation

Automated Python tests cover analytical modules, ingestion, Snowflake sink components, and streaming configuration.

**Latest verified Python test results:**

| Metric | Result |
|---|---:|
| Total tests passed | 43 |
| Tests failed | 0 |
| Code coverage | 66% |
| Statements measured | 745 |

Run the test suite:

```bash
python -m pytest tests/ -v
```

Run tests with coverage:

```bash
python -m pytest --cov --cov-report=term-missing
```

The dbt project contains 27 configured data tests. Their live execution against Snowflake requires an available Snowflake connection.

## 10. Setup and Execution

### Prerequisites

- Python
- Git
- Required Python packages
- Optional Kafka and Snowflake services for their respective integrations

### Clone the Repository

```bash
git clone https://github.com/shobha-bit/atmosync-analytics-engineering.git

cd atmosync-analytics-engineering
```

### Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### Install Dependencies

Install the project dependencies:

```bash
pip install -r requirements.txt
```

Install testing dependencies:

```bash
pip install pytest pytest-cov
```

### Configure Environment Variables

Use `.env.example` as the configuration reference and provide the required environment variables for the integrations you intend to run.

Do not commit passwords, API keys, private connection details, or other credentials.


### Run the Dashboard

```bash
streamlit run dashboards/streamlit_app.py
```

### Run Python Tests

```bash
python -m pytest tests/ -v
```

Some dashboard features and external integrations require their corresponding datasets and services to be configured.

## 11. Analytical Assumptions and Limitations

- Environmental risk classifications use configurable heuristic thresholds.
- Arbitrage calculations use illustrative cost assumptions.
- Historical commodity data may not represent current market prices.
- Anomaly detection results depend on dataset characteristics and sample size.
- Actual spoilage and profitability require real-world validation.
- Live Snowflake and Kafka execution depends on external service availability.

For detailed methodology and assumptions, refer to:

- `docs/ANALYTICAL_ASSUMPTIONS.md`
- `docs/analytics_methodology.md`
- `docs/data_dictionary.md`
- `docs/architecture.md`
- `docs/project_workflow.md`
- `spoilage-arbitrage/docs/`

## 12. Project Implementation Status

The repository includes:

- Python analytical modules for environmental and commodity datasets.
- Sensor data ingestion and streaming components.
- Arbitrage detection and input validation.
- Environmental spoilage risk calculations.
- Seven dbt transformation models.
- A Streamlit analytical dashboard with five sections.
- Automated Python test coverage.
- Project methodology and integration documentation.
- Supporting Docker and Superset configuration.

**Verification status:** Python tests have been executed successfully. dbt model discovery has been verified, but live dbt execution and the complete external-service workflow have not been revalidated because the Snowflake trial is no longer active.

## Visual Analytics Gallery

The following figures are generated by the project's analytical workflows.

### 1. Commodity Price Analysis

![Historical Avocado Price Trends](./reports/figures/avocado_price_trends.png)

![Regional Commodity Price Comparison](./reports/figures/regional_price_comparison.png)

### 2. Arbitrage Opportunities

![Estimated Regional Arbitrage Opportunities](./reports/figures/arbitrage_opportunities.png)

### 3. Spoilage Risk Analysis

![Spoilage Risk by Location](./reports/figures/spoilage_risk_by_location.png)

![Spoilage Risk and Weather Conditions](./reports/figures/spoilage_weather_conditions.png)

### 4. Environmental Sensor Analytics

![Humidity by Location](./reports/figures/humidity_by_location.png)

![Historical Humidity Trend](./reports/figures/humidity_historical_trend.png)

![Temperature by Location](./reports/figures/temperature_by_location.png)

![Historical Temperature Trend](./reports/figures/temperature_historical_trend.png)

![Vibration by Location](./reports/figures/vibration_by_location.png)

![Historical Vibration Trend](./reports/figures/vibration_historical_trend.png)

![Sensor Correlation Heatmap](./reports/figures/sensor_correlation_heatmap.png)

> **Note:** These are analytical figures generated from the available project datasets. They are not screenshots of a continuously running production dashboard.

---
## 13. Team Credits and Contributions

**Project:** AtmoSync – Micro-Climate Arbitrage Analytics<br>
**Organization:** Infotact Solutions<br>
**Project Domain:** Data Analytics and Engineering

### Team Project Attribution

**Deepa Saxena**<br>
Data Associate L1 Intern<br>
Data Analytics | Infotact Solutions

### Individual Contributions

**Shobha Saxena**

Contributions documented in the project repository include:

- Implemented input validation improvements in the arbitrage analysis module.
- Added analytical edge-case tests for arbitrage calculations.
- Expanded automated testing for spoilage analysis and sensor visualizations.
- Improved Kafka configuration to support environment-based topic settings.
- Documented analytical assumptions, methodology, and integration workflows.
- Updated dashboard documentation and troubleshooting guidance.
- Resolved SQL merge-conflict markers in the sensor table definition.

---

**Repository:** [AtmoSync Analytics Engineering](https://github.com/shobha-bit/atmosync-analytics-engineering)

*Developed and maintained as part of the Infotact Solutions internship project.*