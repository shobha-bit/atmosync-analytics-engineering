# AtmoSync — System Architecture

## 1. Overview

AtmoSync is a micro-climate and commodity analytics platform designed to combine IoT sensor readings with historical commodity price data.

The architecture integrates data ingestion, storage, transformation, analytical processing, and dashboard visualization to support environmental monitoring, commodity price comparisons, and exploratory risk assessment.

## 2. Technology Stack

| Layer | Technologies |
|---|---|
| Programming | Python |
| Data Processing | Pandas, NumPy |
| Data Visualization | Matplotlib, Plotly |
| Streaming | Apache Kafka |
| Data Warehouse | Snowflake |
| Data Transformation | dbt |
| Dashboard | Streamlit |
| Supporting BI | Apache Superset |
| Testing | Pytest, pytest-cov |
| Version Control | Git, GitHub |

## 3. High-Level Architecture

```text
                  DATA SOURCES
                       |
          +------------+------------+
          |                         |
   IoT Sensor Readings       Historical Commodity
          |                    Price Dataset
          |                         |
     Kafka Producer          Python Ingestion
          |                         |
     Kafka Topic                    |
          |                         |
     Kafka Consumer                 |
          |                         |
          v                         v
       SNOWFLAKE              PROCESSED CSV
       RAW LAYER                    |
          |                         |
          v                         |
      DBT STAGING                   |
          |                         |
          v                         |
     DBT INTERMEDIATE               |
          |                         |
          +------------+------------+
                       |
              ANALYTICAL OUTPUTS
                       |
        +--------------+--------------+
        |              |              |
   Environmental   Commodity      Arbitrage
     Analytics      Analysis       Analysis
        |              |              |
        +--------------+--------------+
                       |
                       v
               STREAMLIT DASHBOARD
                       |
                 DATA INSIGHTS
```

*The diagram represents the intended integrated architecture. Individual components have different implementation and runtime verification statuses.*

## 4. Data Ingestion Layer

### 4.1 IoT Sensor Ingestion

The sensor ingestion pipeline uses Kafka-based streaming components to handle simulated environmental readings.

Sensor attributes include:

- Sensor identifier
- Location
- Temperature
- Humidity
- Vibration
- Event timestamp

Kafka topics are used to transport sensor messages to downstream consumers.

### 4.2 Commodity Data Ingestion

Historical avocado price data is loaded from:

`spoilage-arbitrage/data/avocado.csv`

The Python ingestion module:

- Reads the raw CSV dataset.
- Removes the unnecessary index column.
- Standardizes column names.
- Converts dates and numeric fields.
- Validates required fields and values.
- Saves the cleaned dataset to `data/processed/avocado_prices_clean.csv`.

## 5. Storage Layer

### Snowflake

Snowflake acts as the configured warehouse for raw IoT sensor data.

Primary raw table:

`ATMOSYNC_DB.RAW.RAW_SENSOR_DATA`

The table stores sensor identifiers, locations, environmental measurements, event timestamps, ingestion timestamps, and streaming metadata.

### Local Data Storage

Local CSV files support historical commodity analysis and processed analytical outputs.

## 6. Transformation Layer

The dbt project is located at:

`spoilage-arbitrage/dbt`

It contains seven SQL models:

**Staging Models**
- `stg_sensor_data`
- `stg_commodity_prices`

**Intermediate Models**
- `int_sensor_environmental_metrics`
- `int_spoilage_risk`
- `int_commodity_market_analysis`
- `int_commodity_price_trends`
- `int_market_price_comparison`

The transformations standardize source records, calculate environmental indicators, derive risk classifications, and aggregate commodity market information.

The configured dbt project also includes source definitions and schema tests.

## 7. Analytics Layer

Python analytics modules perform the following tasks:

- Exploratory data analysis.
- Sensor data analysis.
- Anomaly detection using statistical techniques.
- Environmental and spoilage risk assessment.
- Historical commodity price analysis.
- Regional price spread and estimated margin calculations.

The arbitrage engine compares regional prices for matching dates and commodity types using illustrative operating-cost assumptions.

## 8. Visualization Layer

### Streamlit Dashboard

The primary interactive dashboard is implemented using Streamlit and Plotly.

It contains five analytical sections:

1. Sensor Analytics
2. Commodity Analysis
3. Anomaly Detection
4. Spoilage Risk
5. Arbitrage Opportunities

The dashboard presents key metrics, filters, charts, and analytical tables.

### Apache Superset

The repository also contains supporting Superset configuration and dashboard documentation for business intelligence visualization.

Superset runtime availability is separate from the primary Streamlit dashboard.

## 9. Quality Assurance

The project uses Pytest to validate analytical and ingestion functionality.

Testing covers:

- Input validation.
- Data cleaning.
- Arbitrage calculation edge cases.
- Environmental risk scoring.
- Visualization output generation.
- Kafka configuration.
- Streaming and Snowflake sink components.

## 10. Architecture Limitations

- IoT readings are simulated rather than sourced from a verified physical sensor network.
- Snowflake connectivity depends on valid account access and warehouse availability.
- The historical commodity dataset does not represent live market prices.
- Local CSV outputs depend on successful ingestion and analysis runs.
- Docker and Superset runtime deployment require separate environment verification.
- Environmental risk thresholds and arbitrage cost assumptions are exploratory and require real-world validation.

## 11. Implementation Status

The repository contains Python ingestion and analytics modules, Kafka streaming components, Snowflake integration code, dbt SQL models, dashboard code, documentation, and automated tests.

The Python test suite has previously completed successfully with 43 passing tests. Cloud warehouse connectivity and dashboard deployment should be independently verified before claiming a currently operational end-to-end deployment.