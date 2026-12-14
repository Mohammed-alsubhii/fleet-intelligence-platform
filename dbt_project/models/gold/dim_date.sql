{{ config(materialized='table') }}

WITH date_spine AS (
    SELECT DISTINCT
        fuel_date AS date_day
    FROM {{ ref('stg_fuel') }}
)

SELECT
    CONVERT(INT, CONVERT(VARCHAR(8), date_day, 112)) AS date_key,
    date_day,
    YEAR(date_day) AS year,
    MONTH(date_day) AS month,
    DATENAME(MONTH, date_day) AS month_name,
    DATEPART(QUARTER, date_day) AS quarter
FROM date_spine