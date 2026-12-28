# AtmoSync — Project Workflow

## 1. Overview

This document describes the end-to-end workflow of the AtmoSync Micro-Climate Arbitrage Analytics Platform.

The workflow combines simulated IoT sensor ingestion, historical commodity price processing, data transformation, analytical calculations, testing, and dashboard visualization.

## 2. End-to-End Workflow

```text
Raw Data Sources
       |
       v
Data Ingestion
       |
       +---------------------------+
       |                           |
       v                           v
IoT Sensor Stream            Commodity CSV
       |                           |
       v                           v
Kafka Producer              Python Ingestion
       |                           |
       v                           v
Kafka Topic                 Data Cleaning
       |                           |
       v                           v
Kafka Consumer              Processed CSV
       |                           |
       v                           |
Snowflake RAW Layer                |
       |                           |
       v                           |
dbt Staging Models                 |
       |                           |
       v                           |
dbt Intermediate Models            |
       |                           |
       +-------------+-------------+
                     |
                     v
             Analytical Processing
                     |
          +----------+----------+
          |          |          |
          v          v          v
       Sensor    Environmental  Commodity
      Analytics   Risk Analysis  Analytics
          |          |          |
          +----------+----------+
                     |
                     v
              Arbitrage Analysis
                     |
                     v
              Dashboard Layer
                     |
                     v
               Data Insights
```

## 3. Step 1 — Data Source Preparation

The project works with two primary data categories.

### IoT Sensor Data

Simulated sensor readings contain:

- Sensor identifier
- Location
- Temperature
- Humidity
- Vibration
- Event timestamp

### Historical Commodity Data

The avocado CSV dataset contains historical commodity prices, product types, regional information, and sales volumes.

## 4. Step 2 — Data Ingestion

### Sensor Data Pipeline

1. Generate simulated IoT sensor readings.
2. Publish readings to the configured Kafka topic.
3. Consume messages through the Kafka consumer.
4. Process and validate incoming sensor records.
5. Persist sensor records to the configured Snowflake raw table.

### Commodity Data Pipeline

1. Read the historical avocado CSV file.
2. Remove unnecessary index columns.
3. Standardize field names.
4. Convert dates and numeric fields.
5. Validate required fields and values.
6. Save the cleaned dataset to the processed data directory.

## 5. Step 3 — Data Storage

### Snowflake

Raw IoT sensor records are stored in the configured Snowflake database and schema.

Primary source table:

`ATMOSYNC_DB.RAW.RAW_SENSOR_DATA`

### Local Processed Storage

Cleaned commodity data and analytical outputs are stored as CSV files under the project's `data/processed/` directory.

## 6. Step 4 — dbt Transformation

The dbt project transforms raw warehouse data into standardized and analytical models.

### Staging

- `stg_sensor_data`: standardizes sensor readings and derives ingestion lag.
- `stg_commodity_prices`: standardizes historical commodity price fields.

### Intermediate

- `int_sensor_environmental_metrics`: calculates dew point and environmental risk categories.
- `int_spoilage_risk`: calculates weighted quality risk scores and classifications.
- `int_commodity_market_analysis`: aggregates commodity market statistics.
- `int_commodity_price_trends`: calculates historical price trends.
- `int_market_price_comparison`: compares organic and conventional market prices.

## 7. Step 5 — Analytical Processing

Python modules perform analysis on the available datasets.

### Sensor Analytics

Examines environmental readings across sensor locations.

### Anomaly Detection

Uses statistical analysis to identify unusual sensor observations.

### Environmental Risk Analysis

Combines temperature, humidity, and vibration indicators into exploratory risk scores.

### Commodity Price Analysis

Examines regional pricing, product categories, and historical trends.

### Arbitrage Opportunity Analysis

1. Groups prices by observation date and product type.
2. Identifies the lowest-priced and highest-priced regions.
3. Calculates gross price spread.
4. Subtracts illustrative transportation, handling, and transaction costs.
5. Classifies positive estimated margins as potential opportunities.

## 8. Step 6 — Dashboard Visualization

The primary Streamlit dashboard organizes the analytical outputs into five sections:

| Dashboard Section | Purpose |
|---|---|
| Sensor Analytics | Environmental sensor monitoring |
| Commodity Analysis | Historical price and volume analysis |
| Anomaly Detection | Identification of unusual readings |
| Spoilage Risk | Exploratory environmental risk assessment |
| Arbitrage Opportunities | Regional price spread and estimated margin analysis |

The dashboard uses interactive filters, key performance indicators, charts, and data tables.

Apache Superset is included as a supporting BI component in the repository documentation and configuration.

## 9. Step 7 — Testing and Validation

Pytest is used to validate important project components.

Testing includes:

- Data cleaning and validation.
- Commodity price calculations.
- Arbitrage input validation and edge cases.
- Environmental risk scoring.
- Analytical visualization functions.
- Kafka configuration.
- Streaming and Snowflake sink functionality.

The previously completed Python test run reported 43 passed tests.

## 10. Analytical Outputs

The workflow supports the generation of:

- Cleaned commodity price data.
- Environmental sensor metrics.
- Anomaly indicators.
- Environmental risk classifications.
- Historical commodity price summaries.
- Regional price comparisons.
- Estimated arbitrage opportunity reports.
- Dashboard visualizations.

Output availability depends on successful execution of the relevant pipeline components.

## 11. Assumptions and Limitations

- Sensor readings are simulated.
- Commodity price data is historical.
- Environmental risk scores use project-defined heuristic thresholds.
- Arbitrage costs are illustrative fixed assumptions.
- Estimated margins do not represent guaranteed or verified profits.
- Snowflake execution depends on active warehouse connectivity.
- Local analytical outputs must be generated before they can be displayed by CSV-based dashboard sections.

## 12. Workflow Summary

AtmoSync follows a structured analytics workflow:

**Data Sources → Ingestion → Storage → Transformation → Analysis → Visualization → Insights**

This workflow demonstrates the integration of Python analytics, streaming components, cloud data warehousing, dbt transformations, automated testing, and interactive dashboard development.