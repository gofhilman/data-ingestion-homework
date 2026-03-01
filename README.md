# data-ingestion-homework

Homework solution for Data Ingestion

Problems: <https://github.com/DataTalksClub/data-engineering-zoomcamp/blob/main/cohorts/2026/workshops/dlt/dlt_homework.md>

1. The start date and end date of the dataset are 2009-06-01 to 2009-07-01.

    Run `data_ingestion_pipeline.py` and query `data_ingestion_pipeline.duckdb`:

    ```sql
    SELECT MIN(tpep_pickup_datetime), MAX(tpep_dropoff_datetime)
    FROM nyc_taxi_data.taxi_data;
    ```

2. The proportion of trips paid with credit card is 26.66%.

    Query:

    ```sql
    SELECT payment_type, count(*) 
    FROM nyc_taxi_data.taxi_data 
    GROUP BY 1
    ```

    Then, the output shows credit card payment number is 2,666 while the total trips is 10,000. So the proportion is 26.66%.

3. The total amount of money generated in tips is $6,063.41. 

    ```sql
    SELECT sum(tip_amt) 
    FROM nyc_taxi_data.taxi_data
    ```

