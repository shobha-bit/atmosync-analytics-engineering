# AtmoSync — Data Dictionary

## 1. Overview

This document describes the primary datasets, source fields, derived analytical metrics, and output columns used in the AtmoSync Micro-Climate Arbitrage Analytics Platform.

The project combines historical commodity price data with IoT environmental sensor readings to support regional price analysis, environmental monitoring, anomaly detection, and exploratory risk assessment.

## 2. Commodity Price Dataset

**Source:** `spoilage-arbitrage/data/avocado.csv`

**Processed output:** `data/processed/avocado_prices_clean.csv`

The historical avocado dataset contains regional price and sales-volume observations for conventional and organic avocado products.

| Column | Description |
|---|---|
| `date` | Date of the commodity price observation |
| `average_price` | Average avocado price |
| `total_volume` | Total volume sold |
| `4046` | Volume associated with PLU 4046 |
| `4225` | Volume associated with PLU 4225 |
| `4770` | Volume associated with PLU 4770 |
| `total_bags` | Total number of bags sold |
| `small_bags` | Number of small bags |
| `large_bags` | Number of large bags |
| `xlarge_bags` | Number of extra-large bags |
| `type` | Product type: conventional or organic |
| `year` | Observation year |
| `region` | Geographic market region |

### Data Preparation

The ingestion module:

- Removes the unnecessary unnamed CSV index column.
- Standardizes column names to lowercase with underscores.
- Converts date and numeric fields to appropriate data types.
- Removes records with missing required values.
- Excludes non-positive prices and negative sales volumes.
- Standardizes product type and region text.
- Sorts records by date and region.

## 3. IoT Sensor Dataset

**Source:** Snowflake
**Table:** `ATMOSYNC_DB.RAW.RAW_SENSOR_DATA`

Sensor readings are extracted through the Python Snowflake connection module.

| Column | Description |
|---|---|
| `sensor_id` | Unique identifier assigned to a sensor |
| `location` | Sensor deployment location |
| `temperature` | Recorded environmental temperature |
| `humidity` | Recorded humidity |
| `vibration` | Recorded sensor vibration |
| `event_timestamp` | Timestamp when the sensor event occurred |
| `ingested_at` | Timestamp when the record was ingested |

### Staging and Standardization

The dbt staging model standardizes the sensor fields:

| Staging Column | Description |
|---|---|
| `sensor_id` | Standardized sensor identifier |
| `location` | Standardized location |
| `temperature_celsius` | Temperature in Celsius |
| `humidity_pct` | Relative humidity percentage |
| `vibration_mm_s` | Vibration measurement in mm/s |
| `event_timestamp` | Sensor event timestamp |
| `ingested_at` | Data ingestion timestamp |
| `ingestion_lag_seconds` | Time difference between event and ingestion timestamps |

## 4. Environmental Analytics Dataset

**dbt model:** `int_sensor_environmental_metrics`

This model derives environmental indicators from standardized sensor readings.

| Column | Description |
|---|---|
| `dew_point_celsius` | Calculated dew-point temperature |
| `temperature_risk` | Temperature risk category |
| `humidity_risk` | Humidity risk category |
| `vibration_risk` | Vibration risk category |
| `environmental_risk` | Combined environmental risk category |

### Environmental Risk Thresholds

| Indicator | LOW | MEDIUM | HIGH |
|---|---|---|---|
| Temperature | Below 30°C | 30°C to below 35°C | 35°C or above |
| Humidity | Below 70% | 70% to below 80% | 80% or above |
| Vibration | Below 5 mm/s | 5 to below 8 mm/s | 8 mm/s or above |

Combined environmental risk is classified as:

- HIGH if any individual indicator is HIGH.
- MEDIUM if no indicator is HIGH but at least one is MEDIUM.
- LOW if all indicators are LOW.

## 5. Spoilage Risk Analytics Dataset

**dbt model:** `int_spoilage_risk`

This model calculates a heuristic quality risk score using temperature, humidity, and vibration risk categories.

| Column | Description |
|---|---|
| `quality_risk_score` | Combined weighted environmental risk score, from 0 to 100 |
| `spoilage_risk_level` | Final risk classification: LOW, MEDIUM, HIGH, or CRITICAL |

### Risk Score Weights

| Indicator | HIGH Points | MEDIUM Points | LOW Points |
|---|---:|---:|---:|
| Temperature | 40 | 20 | 0 |
| Humidity | 30 | 15 | 0 |
| Vibration | 30 | 15 | 0 |

### Risk Classification

| Score | Risk Level |
|---|---|
| 0–19 | LOW |
| 20–39 | MEDIUM |
| 40–59 | HIGH |
| 60–100 | CRITICAL |

The score is an exploratory, rule-based indicator. It is not a scientifically validated food-spoilage prediction model.

## 6. Arbitrage Analysis Dataset

**Source:** Processed historical commodity price data
**Output:** `data/processed/arbitrage_opportunities.csv`

The arbitrage detection engine compares the lowest and highest regional prices for each observation date and product type.

| Column | Description |
|---|---|
| `date` | Commodity price comparison date |
| `type` | Product type |
| `source_region` | Region with the lowest observed price |
| `source_price` | Lowest observed regional price |
| `destination_region` | Region with the highest observed price |
| `destination_price` | Highest observed regional price |
| `gross_spread` | Difference between destination and source prices |
| `estimated_cost` | Combined illustrative cost per unit |
| `estimated_net_margin` | Gross spread less estimated cost |
| `opportunity` | Estimated opportunity classification |

### Calculation Logic

**Gross Spread**

`gross_spread = destination_price - source_price`

**Illustrative Cost Assumptions**

| Cost Component | Assumed Cost per Unit |
|---|---:|
| Transportation | $0.20 |
| Handling | $0.05 |
| Transaction | $0.03 |
| Total | $0.28 |

**Estimated Net Margin**

`estimated_net_margin = gross_spread - estimated_cost`

A positive estimated net margin is classified as `Potential Opportunity`. A zero or negative estimated net margin is classified as `Not Profitable Under Assumptions`.

These estimates do not represent verified trading profits. Actual logistics, storage, taxes, market availability, and other operating costs are not included.

## 7. Data Sources and Storage

| Dataset | Source | Storage / Model |
|---|---|---|
| Historical commodity prices | Avocado CSV dataset | Local CSV |
| IoT sensor readings | Kafka sensor ingestion / Snowflake raw table | Snowflake |
| Standardized commodity data | Commodity ingestion module | Processed CSV |
| Environmental metrics | dbt transformation | dbt intermediate model |
| Spoilage risk indicators | dbt transformation | dbt intermediate model |
| Arbitrage opportunities | Python arbitrage engine | Processed CSV |

## 8. Data Quality Considerations

The project applies data-quality checks including:

- Required-column validation.
- Missing-value checks.
- Numeric type conversion and validation.
- Positive price and non-negative volume checks.
- Standardized text values.
- Chronological sorting.
- dbt schema tests for selected staging and intermediate models.

## 9. Limitations

- Historical commodity prices do not guarantee current market conditions.
- Arbitrage costs are illustrative fixed assumptions.
- Environmental thresholds are project-defined heuristics.
- The risk score should not be interpreted as a validated shelf-life or spoilage prediction.
- Data availability depends on the configured local datasets and Snowflake environment.
- Derived results depend on the quality and completeness of source records.